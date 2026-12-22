# Build brief · P10 · Fitting by Gradient Descent

Date: 17 December 2026. Branch `ff2027`. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` (the design)
and `docs/style-guide.md`. P10 is built first, as the reference deck.
Revised on 17 December 2026 after the critic's review (22 issues); where
the brief departs from a proposed fix, section 8 says why. Revised again
on 17 December 2026 for the eleven cross-course coherence fixes (division
and the fraction bar, % and thousands, a and b, shared data cards, the
merged notation, hand-ons, the seminar's fixed blocks, one timing
convention, links in words, the words for variation, Python on a slide);
section 8, "Coherence fixes", lists what changed here.

Marks on numbers: **(c)** = computed on 17 Dec 2026 from the file at its
public address, by scripts kept outside the repository (the week's data
script must print each again); *verify* = from a published page or from
memory; *to compute* = not worked out yet.

## 1. Header

### 1.1 Identity

| | |
|--|--|
| Week, title | P10 · Fitting by Gradient Descent |
| Slug | `10-fitting-by-gradient-descent` |
| Source file | `lectures/content/slides/10_Fitting_by_Gradient_Descent.md` (until the 2026 decks move to their archive prefix, two files start with `10_`; the manifest names the file, so nothing clashes; check the `NN` key of `gen-glossary.mjs` before adding a glossary source) |
| Manifest keys | `"style": 2027`, `"timing": "notes"`, `"draft": true`; `seminar` unset (its own number) |
| Lecture page | `lectures/workbook/docs/lectures/lecture_10.md` |
| Seminar page | `lectures/workbook/docs/seminars/seminar_10.md`, `# Seminar 10 · SciPy` |
| Data script | `figures/src/p10_data.py` → `public/data/p10_yearly_means.json`, `public/data/p10_planets.json` |
| Aims on the cover | `aims: [tool-agnosticism, reproducibility]` (proposed: the idea before the tool; a number with its ± and how it was made) |

### 1.2 Data sets (entries for `datasets.json`)

**A. Daily mean temperatures of Vilnius** (`datasets.json` entry
`ghcn-vilnius`, written once in the shared datasets brief; `DataCard`
prints its common rows the same in every deck, and this deck adds its
per-deck fields)

| Row of the data card | Kind | Content |
|--|--|--|
| What | per deck | one row per day, Vilnius station, 1 January 1881 to 24 August 2025; here the daily mean |
| Maker | common | NOAA NCEI, Global Historical Climatology Network Daily, station `LH000026730` (version 3.35 by its readme; Menne et al. 2012, doi:10.7289/V5D21VHZ) |
| Address | common | `https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv` |
| Licence | common | as P7 quotes NOAA's record (`gov.noaa.ncdc:C00861`, read 17 Dec 2026): "Use Constraints", cite as Menne et al. (2012), doi:10.7289/V5D21VHZ, with the access date; "Fees", "In most cases, electronic downloads of the data are free."; and, as P1 has it, "a US government work: no licence named; not CC0". No sentence on WMO Resolution 40: NOAA's record has none |
| Size | common | 16 columns, 51 041 rows, 6.1 MB (6 119 696 bytes; the 5.8 of the first draft was MiB) **(c)** |
| Mark | common | an empty field for a value not measured |
| `columns_used` | per deck | `DATE`, `TAVG` (tenths of °C), `TAVG_ATTRIBUTES`. In this column: `TAVG` on 50 814 of 51 041 rows **(c)**; no quality flag on any `TAVG` **(c)**; the third attribute names the source: `r` to 31 December 1993, `S` from 1 January 1994 (and on 92 days of 1992) **(c)** |
| `row_verbatim` | per deck | `"LH000026730","2024-07-01","54.6331","25.1","156.0","VILNIUS, LH",,,,,,,,,"  226","H,,S"` (22.6 °C) **(c)** |

File checked: sha256 `961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071`.
The script records the download date and this checksum, and derives only
years up to 2024.

Yearly mean: the mean of a year's `TAVG` values ÷ 10; a year counts with at
least 350 days. **(c)**: 142 years have values, 134 count (1881–2024); 9
years have fewer than 360 days (1883: 59, 1884: 294, 1890: 335, 1892: 335,
1915: 212, 1920: 213, 1941: 212, 2024: 355, 2025: 236); 1916, 1917 and 1944
have none. 1961–2024 is complete: 64 years. 2024 lacks 11 days (28–31
March, 1 May, 12 August, 18–21 November, 1 December).

Readme, version 3.35 **(c)**: "TAVG from source 'S' corresponds to an
average of hourly readings for the period ending at 2400 UTC"; other
sources compute it "in a variety of ways including traditional fixed hours
of the day". `r` = All-Russian Research Institute of Hydrometeorological
Information; `S` = Global Summary of the Day; `H` (first attribute, 11 635
rows) = the average of hourly values. The way the daily mean is made
changes on 1 January 1994, inside the windows from 1961 and from 1991.
`TMAX` and `TMIN` change their source on the same day (`r` to `E`) **(c)**.

**B. The eight planets**

| Row of the data card | Content |
|--|--|
| What | semimajor axis of the orbit (the mean distance from the Sun) and sidereal orbit period of the eight planets |
| Who made it | NASA planetary fact sheets, one page per planet; author and curator Dr. David R. Williams, NSSDCA, NASA Goddard Space Flight Center (as printed on the pages on 17 Dec 2026 **(c)**) |
| Address, licence | `https://nssdc.gsfc.nasa.gov/planetary/factsheet/<planet>fact.html` (eight pages, each opened on 17 Dec 2026, HTTP 200 **(c)**); US government work (*verify the pages' terms*) |
| Columns, size | 8 rows × 2 values used, from the block "Orbital parameters" of each page: "Semimajor axis (10⁶ km)", "Sidereal orbit period (days)" |
| How it marks what it does not know | no mark and no uncertainty; each page gives a sidereal and a tropical period, and the summary table of `…/factsheet/` prints one "Orbital Period" without saying which |

| Planet | Semimajor axis (10⁶ km) | Sidereal orbit period (days) | Page last updated |
|--|--|--|--|
| Mercury | 57.909 | 87.969 | 11 January 2024 |
| Venus | 108.210 | 224.701 | 11 January 2024 |
| Earth | 149.598 | 365.256 | 15 November 2024 |
| Mars | 227.956 | 686.980 | 19 May 2025 |
| Jupiter | 778.479 | 4 332.589 | 2 October 2024 |
| Saturn | 1432.041 | 10 755.699 | 18 March 2025 |
| Uranus | 2867.043 | 30 685.400 | 2 October 2024 |
| Neptune | 4514.953 | 60 189.018 | 3 October 2024 |

All eight rows **(c)** from the pages. `p10_data.py` records each page's
address and "Last Updated" line in `p10_planets.json`. The period column
mixes four- and five-digit numbers, so every number in it takes the thin
space (4 332.589), on this table and on slide 52; in running text
Jupiter's period stays closed (4332.589).

**Why not the summary table** (the first draft's source). Its "Orbital
Period" row (88.0, 224.7, 365.2, 687.0, 4331, 10 747, 30 589, 59 800 days,
page "Last Updated: 13 November 2026") holds the tropical periods of the
four outer planets: the per-planet pages give tropical 4330.595,
10 746.940, 30 588.740 and 59 799.900 days **(c)**. Kepler's third law is
about sidereal periods. The summary table gives a slope of 1.49781 ±
0.00074, 3.0 standard errors below 1.5; the per-planet sidereal values give
1.49902 ± 0.00060, 1.6 standard errors below **(c)**. The summary table's
fit becomes a slide of For the Curious and a line of the lecture notes.

### 1.3 The numbers of the deck, all (c)

The data script prints every line below; slides and demos take them from
its JSON, never from this text. **The JSON holds each yearly mean rounded
to three decimals, the digits printed on slide 23, and nothing finer**
(decision 2): every number of Parts 2 and 3 is computed from those printed
values.

**Yearly means, 2015–2024, three decimals:** 8.213, 7.273, 7.228, 7.922,
8.613, 8.698, 7.048, 7.547, 8.461, 9.323 °C. Sum 80.326, mean 8.033. 2024:
355 values, sum 33 095 tenths, 33 095 ÷ 355 = 93.23 tenths = 9.323 °C.

**Four values (Part 1), the last four at two decimals:** 7.05, 7.55, 8.46,
9.32; sum 32.38; mean 8.095.

| μ | misses d_i | Σ d_i | squares | S | dS/dμ |
|--|--|--|--|--|--|
| 8 | −0.95, −0.45, +0.46, +1.32 | +0.38 | 0.9025, 0.2025, 0.2116, 1.7424 | 3.059 | −0.76 |
| 8.5 | −1.45, −0.95, −0.04, +0.82 | −1.62 | 2.1025, 0.9025, 0.0016, 0.6724 | 3.679 | +3.24 |
| 8.095 | −1.045, −0.545, +0.365, +1.225 | 0 | – | 3.0229 | 0 |
| 9 | – | −3.62 | – | 6.299 | +7.24 |

S(μ) = 3.0229 + 4 (μ − 8.095)². Nudges at μ = 8: h = 1: S = 6.299, rate
+3.24; h = 0.1: 3.023, −0.36; h = 0.01: 3.0518, −0.72; h = 0.001: 3.058244,
−0.756; the tangent −0.76 (rate − tangent = 4h). One term, y = 9.32, μ = 8,
d = 1.32: (1.31² − 1.32²) ÷ 0.01 = −2.63 = −2.64 + 0.01. The four terms
−2 d_i at μ = 8: +1.90, +0.90, −0.92, −2.64; their sum −0.76. At the
minimum: −2 (32.38 − 4 μ̂) = 0, μ̂ = 8.095.

Descent from μ = 5 (first slope −24.76; each step multiplies the gap to
8.095 by 1 − 8η): η = 0.1: 7.476, 7.971, 8.070, 8.090, 8.094 (slopes −24.76,
−4.95, −0.99); η = 0.125: 5 + 0.125 × 24.76 = 8.095 in one step; η = 0.2:
9.952, 6.981, 8.764, 7.694, 8.336; η = 0.25: 11.19, 5, 11.19, 5; η = 0.3:
12.428, 2.029, 16.588, −3.795; η = 0.01: 5.248, 5.475, 5.685, 5.878, 6.055.
The steps settle for η below 2 ÷ 8 = 0.25.

**Ten years (Parts 2 and 3), x = year − 2015:** Σx = 45, Σx² = 285,
Σ(x − 4.5)² = 82.5, Σxy = 370.149.

- Best line: â = 0.1052 °C per year = 1.05 °C per decade, b̂ = 7.559 °C
  (the line in 2015), S = 4.189. It passes through (4.5, 8.033): 7.559 +
  0.1052 × 4.5 = 8.03. Flat line at the mean: S = 5.103.
- First five years' mean 7.850, last five 8.215: (8.215 − 7.850) ÷ 5 =
  0.073 °C per year. 2020 → 2021: −1.65 °C; 2021 → 2024: +0.76 °C per year.
- Trial line A (a = 0, b = 8): S = 5.113; misses +0.213, −0.727, −0.772,
  −0.078, +0.613, +0.698, −0.952, −0.453, +0.461, +1.323; Σd = 0.326;
  Σd·x = 10.149; ∂S/∂a = −20.30, ∂S/∂b = −0.65 (−0.652). One year: 2024,
  x = 9, d = 1.323: −2 × 1.323 × 9 = −23.81; by a nudge of a by 0.01:
  (1.233² − 1.323²) ÷ 0.01 = −23.00 = −23.81 + 0.81. Trial line B (a = 0.2,
  b = 7.5): S = 6.28, ∂S/∂a = +48.70; it misses 2021 by −1.652 °C (2.73 of
  its 6.28). Trial (0.1, 7.5): f(9) = 8.4, 2024 missed by +0.923, S = 4.26.
- Nudging a at (0, 8): h = 0.1: S = 5.934, rate +8.20; 0.01: 4.939, −17.45;
  0.001: 5.0933, −20.01 (rate − partial = 285 h). Nudging b by 0.001:
  −0.642 = −0.652 + 0.010 (rate − partial = 10 h).
- S along a with b held at 8: S(a, 8) = 5.113 − 20.30 a + 285 a²; lowest at
  a = 0.0356 °C per year, S = 4.752.
- One step, η = 0.003, from (0, 8): a = 0.0609, b = 8.0020, S = 4.944; step
  2: 0.0171, 7.9874; step 3: 0.0521, 7.9854; step 10: 0.0432, 7.935; step
  100: 0.0923, 7.640, S = 4.208; step 500: 0.1052, 7.5591, S = 4.1890. 291
  steps until a is within 0.0005 and b within 0.005 of the best line.
- How fast the gradient changes across and along the valley: 584.35 and
  5.647 (unchanged from 2026: x is again 0 … 9). Largest step size that
  settles: 2 ÷ 584.35 = 0.00342; 0.25 ÷ 0.00342 = 73. η = 0.0035: S passes
  1000 at step 90; η = 0.004: S − S_min passes 100 at step 10. The ratio
  584.35 ÷ 5.647 = 103 holds for a in °C per year only (per decade it is
  another number), so it stays off the slides.
- Other starts, η = 0.003, a in °C per year: (0.3, 7.5): S = 14.00, partial
  derivatives +105.70 and +16.35, step 1 (−0.017, 7.451), step 2 (0.221,
  7.491), step 3 (0.041, 7.463); (−0.1, 8.5): S = 7.67, −32.30 and +0.35,
  step 1 (−0.003, 8.499); on the valley floor (−0.05, 8.55): S = 7.03,
  +0.70 and +5.85, steps (−0.052, 8.533), (−0.046, 8.517), (−0.046, 8.500):
  no zigzag.
- One year per step, η = 0.001, from (0, 8), years in order: step 500
  (0.0653, 7.888, S = 4.543); step 5000 (0.1152, 7.553, S = 4.212); S swings
  between 4.190 and 4.270 within a pass.

**The ±.** Every ± below has two significant digits (registry).

- About the mean: s = √(5.103 ÷ 9) = 0.753 °C; s ÷ √10 = 0.238: 8.03 ±
  0.24 °C. For the flat model σ_i = s = 0.753 °C. 6 of 10 bars of ± 0.753
  reach 8.03 (not 2016, 2017, 2021, 2024). z of the ten against 8.03:
  +0.24, −1.01, −1.07, −0.15, +0.77, +0.88, −1.31, −0.64, +0.57, +1.71;
  squares 0.06, 1.02, 1.14, 0.02, 0.59, 0.78, 1.71, 0.42, 0.32, 2.94; sum
  9.00 = 5.103 ÷ 0.567. χ² at 0, 1 and 2 standard errors from 8.033: 9.00;
  10.00 (at 7.794 and 8.271); 13.00 (at 7.556 and 8.509).
- About the line: σ_i = √(S ÷ (N − 2)) = √(4.189 ÷ 8) = 0.724 °C; σ_a =
  0.724 ÷ √82.5 = 0.0797 °C per year = 0.80 per decade (0.72 ÷ √82.5 gives
  0.079: print 0.724 where it is pushed through). Pulls of the line: +0.90,
  −0.54, −0.75, +0.07, +0.87, +0.85, −1.58, −1.03, +0.08, +1.13; 7 of 10
  inside ± 1; χ² = 4.189 ÷ 0.524 = 8.00. χ² = 9.00 at â = +0.26 and +1.85
  per decade with b following (11.45 if b is held). The flat line with the
  line's σ_i: χ² = 5.103 ÷ 0.524 = 9.74 (it was 9.00 with σ_i = 0.753);
  9.74 − 8.00 = 1.74 = 1.32². Student's t, 8 degrees of freedom: 65%
  within one standard error, +0.26 to +1.85; 95% within 2.306: −0.78 to
  +2.89.
- 1000 simulated decades (toys): ten values drawn about the line 7.559 +
  0.1052 x with a Gaussian scatter of 0.724 °C, fitted each time, NumPy
  `default_rng(2027)`: the 1000 slopes have mean +1.04 and scatter 0.81 °C
  per decade; 629 of 1000 lie within one of their own ± of 1.05, 950
  within 2.306.
- Differences between neighbouring years ÷ √2: 0.60 to 0.63 °C on the ten
  years (root mean square, standard deviation); 0.55 on 1991–2024.
- Start years, to 2024 (N; â ± σ_a per decade; σ_i; z):

  | Start | N | â ± σ_a (°C per decade) | σ_i (°C) | z |
  |--|--|--|--|--|
  | 1961 | 64 | +0.393 ± 0.057 | 0.85 | 6.9 |
  | 1971 | 54 | +0.456 ± 0.072 | 0.82 | 6.4 |
  | 1981 | 44 | +0.484 ± 0.090 | 0.76 | 5.4 |
  | 1991 | 34 | +0.55 ± 0.11 | 0.64 | 4.9 |
  | 2001 | 24 | +0.79 ± 0.18 | 0.60 | 4.5 |
  | 2010 | 15 | +1.30 ± 0.37 | 0.62 | 3.5 |
  | 2013 | 12 | +1.00 ± 0.55 | 0.65 | 1.8 |
  | 2015 | 10 | +1.05 ± 0.80 | 0.72 | 1.3 |

  Every start year from 1961 to 2015 gives a positive slope; the largest is
  from 2010; from 2013 on z is below 2. Ten-year windows since 1991 run
  from −0.23 ± 0.63 (1997–2006) to +1.74 ± 0.54 (2010–2019).
- One year left out of the ten: without 2024 +0.37 ± 0.87; without 2015
  +1.60 ± 0.92; without 2021 +1.29 ± 0.69.
- All 134 years, 1881–2024: +0.054 ± 0.020 °C per decade, σ_i = 0.97; all
  ten years 2015–2024 lie above that line. With the incomplete years
  counted (142 "years"; 1883 = −5.63 °C from 59 days, 2025 = 8.99 °C to 24
  August): +0.084 ± 0.028.
- Polynomials through the ten years, σ_i = 0.724 (degree: S, χ², value in
  2025): 0: 5.10, 9.74, 8.03 · 1: 4.19, 8.00, 8.61 · 2: 3.73, 7.13, 9.26 ·
  3: 3.50, 6.68, 10.01 · 4: 1.54, 2.94, 13.75 · 5: 1.09, 2.08, 10.31 ·
  6: 0.40, 0.76, 1.04 · 7: 0.39, 0.75, 3.30 · 8: 0.15, 0.29, 47.65 ·
  9: 0.00, 0.00, 211.11 °C. On 34 years the slope lowers χ² by 24.
- One value typed wrong (2016 as 2.273): slope +3.2 ± 2.0 per decade.

**What the ± does not cover, measured (c):**

- The change of source on 1 January 1994. `TAVG` minus (`TMAX` + `TMIN`) ÷
  2, mean per year over the days that have all three: −0.21 °C in
  1984–1993 (ten yearly values between −0.15 and −0.28), +0.03 °C in
  1994–1997: a step of 0.25 °C (0.246) on the day the source changes. With
  0.246 °C taken off every year from 1994: from 1991 +0.55 → +0.51 (a
  shift of −0.035, a third of the ± 0.11); from 1961 +0.393 → +0.336
  (−0.058, as large as the ± 0.057). Limits of this test: `TMAX` and
  `TMIN` change their source on the same day, so the step may lie in
  either side of the difference; after 1997 the difference drifts (−0.13
  in 1998, +0.97 in 1999, −0.25 to −0.54 in 2000–2009) and from 2010
  `TMAX` and `TMIN` exist on under a third of the days. The 0.25 °C is the
  size of the effect, not a correction.
- The 11 missing days of 2024. Their 1991–2020 daily means average 4.0 °C
  against 7.1 °C for the whole year: cold-season days are missing. Filled
  with those daily means, 2024 goes from 9.32 to 9.16 °C; the ten-year
  slope from +1.05 ± 0.80 to +0.97 ± 0.77; the slope from 1991 by −0.008,
  from 1961 by −0.002.

**Planets** (the per-planet values of 1.2 B): log₁₀ period against log₁₀
distance: slope 1.49902 ± 0.00060; Kepler's third law gives 1.5, 1.6 of
the fit's standard errors away. The ± comes from the planets'
misses from the line (the rounding of the values is far smaller): 0.0011 in the logs (0.26%); largest misses
Uranus +0.45%, Saturn −0.33%, Neptune −0.25%. The design's 1.4997 is
not reproduced. Jupiter
against Earth: 778.479 ÷ 149.598 = 5.204; log₁₀ 5.204 = 0.7163; × 1.5 =
1.0745; 10^1.0745 = 11.87; periods 4332.589 ÷ 365.256 = 11.86. 10^1.5 =
31.6; (× 10)³ = 1000 = (× 31.6)². A line on linear axes: 13.1 days per
10⁶ km, intercept −3203 days, misses up to 4825 days, Mercury at −2443
days. S on the logs with the line through the mean point: slope 1: 0.857;
1.4: 0.034; 1.5: 0.00001; 1.6: 0.035; 2: 0.864. Descent on the slope from
1 (the line turning about the mean point; Σ of the squared distances of
the eight log-distances from their mean = 3.442; first dS/d(slope) =
−3.44): η = 0.1: 1.344, 1.451, 1.484, 1.494, 1.498, 1.499; η = 0.15:
1.515, 1.4985; the steps settle for η below 0.29.

### 1.4 Opening, question, answer

- **Opening object (slide 4):** the 64 yearly means with three fitted lines
  and their slopes: 2015–2024 +1.05 ± 0.80, 1991–2024 +0.55 ± 0.11,
  1961–2024 +0.393 ± 0.057 °C per decade. The points carry no error bars
  there; the error bar enters on slide 40.
- **Question, in the note of slide 4 (`**Ask:**`):** is Vilnius warming, by
  how much, and how sure is the number?
- **Answer slide (55):** the same three slopes, each with its distance from
  zero in standard errors (1.3, 4.9, 6.9); the machine's slope of slide 36
  with the ± of its own start year; and what the ± does not cover, with
  sizes (the start year: +0.393 to +1.30; the change of source in 1994:
  −0.035 from 1991, −0.058 from 1961; 2024's missing days: −0.09 on the ten
  years). Exit object: a valley of χ² over the slope with the fitted number
  and its ± marked.

### 1.5 Handover

- **Receives, re-derived on this deck's data:** a rate as difference ÷ time
  (recall line on slide 25; the recall slide 24 is cut); the mean, s and
  s ÷ √N (recall slide 39); an error bar read (recall slide 40). Recall
  lines: Σ (slide 10), N − 1 (slide 45), the 68% and 95% areas (slide 47),
  the logarithmic axis (slide 53). Independent uncertainties adding in
  squares (σ² = σ₁² + σ₂², the form of Uncertainty of a Measurement) is
  recalled in For the Curious only.
- **Hands on:** the valley and the step (P11, P14); pull and χ² (P11); a
  fit tried where the answer is known, which here comes out 1.6 standard
  errors from 1.5 and, on the summary table's periods, 3.0 away with the
  cause found (P11, P12).
- **Bridge slide:** 15, "The Minimum of S Is the **Mean**".
- **`**Say:**` in the note of the data slide (3):** "a station's record is
  one row per day, and its days drawn over the years show the seasons;
  today each year becomes one number."
- **`**Say:**` in the note of the Answer slide (55):** "the same valley and
  the same step fit a peak on a background, where the error bars come from
  counting, and train a classifier."
- No other note names another lecture, and no note names a week number or
  says "last week" or "next week" (design 3.1, rule 4). What a symbol
  meant in another lecture goes on the lecture page's "Uses" line.
- **Lecture page.** Lecture titles as links, the notion in brackets (titles
  survive a reorder and a Business School fold; week numbers do not).
  Uses: [Information and Data](lecture_1.md) (a station record, one row
  per day), [Python and Environments](lecture_4.md) (a rate),
  [Data Visualisation](lecture_7.md) (an error bar, a logarithmic axis),
  [Describing Data and Probability](lecture_8.md) (Σ, mean, s),
  [Uncertainty of a Measurement](lecture_9.md) (standard error, z; μ, the
  centre of a model: a Gaussian's centre there, the one number of a
  constant model here). Used later in:
  [A Signal on a Background](lecture_11.md) (the valley, pulls, χ²),
  [Reproducible Workflows and Tests](lecture_12.md) (a known answer),
  [Machine Learning](lecture_14.md) (the downhill step). h is not on the
  line: its first main-path week is this one (slide 11).
- **Lecture notes** (`lecture_10.md`, section "Lecture notes", keyed to
  slide ranges; the words the slides no longer carry, rule 17):

  | Slides | The notes give |
  |--|--|
  | 7–10 | why squares: the misses cancel, a large miss counts more, and the smallest sum of squares is at the mean (the smallest sum of sizes of misses is at the median) |
  | 11–15 | the nudge table and why its rate differs from the tangent by 4h; (d − h)² − d² = −2dh + h² in full; the slope of a sum is the sum of the slopes; from −2 Σ (y_i − μ̂) = 0 to the mean, every line; S(μ) = 3.0229 + 4 (μ − 8.095)² |
  | 17–21 | the rope round by round; why each step multiplies the gap by 1 − 8η, and the six cases (η = 0.01, 0.1, 0.125, 0.2, 0.25, 0.3) |
  | 25–28 | (d − h x)² − d² = −2 d h x + h² x², checked on 2024; why the rate differs from the partial derivative by 285 h for a and by 10 h for b; the sign: data minus model |
  | 29–34 | reading the map; why the valley is narrow (x runs from 0 to 9: 584 against 5.6); 2 ÷ 584.35 = 0.0034 and the 291 steps; with x counted from the middle year the two numbers are 2 × 82.5 = 165 and 2 × 10 = 20 |
  | 35–37 | what Minuit does with 32 values of S; both prompts in full, the machine's code and answer, the five slopes of the five runs |
  | 39–40 | what σ_i is here: the scatter of one year about the model (weather from year to year), far larger than the thermometer's own uncertainty, and why it is the right ± for a trend; N − 1 and N − 2 |
  | 41–46 | χ²(μ) = 9 + ((μ − 8.033) ÷ 0.238)²: one standard error away adds 1, k away adds k²; for the slope, with b following, χ²(a) = 8 + ((a − â) ÷ σ_a)²; why holding b gives 11.45; why χ² at its lowest equals N minus the parameters here and so cannot test the model in this deck; why the flat line has 9.00 with σ_i = 0.753 and 9.74 with σ_i = 0.724 |
  | 47–50 | σ_a = σ_i ÷ √Σ(x_i − 4.5)² and the 1000 simulated decades; Student's t for 8 degrees of freedom; statistical against systematic; how the two shifts of slide 49 were computed and the limits of the 1994 test; overfitting |
  | 52–54 | tenfold steps; why the fit is made on the logs; Kepler's law; sidereal against tropical periods and the summary table's 1.49781 ± 0.00074 |

- **Parts that stand alone:** Parts 1 and 2 together (gradient descent,
  with the machine check, whose check line does not use χ²); Part 3 with
  slides 39–40 (the ±); Part 4 (physics-specific). A Business School block
  takes Parts 1–2, then slides 38–40, 45 (σ_i about the line; its χ² card
  is not read out), 47 (the ± read from its check card: 0.724 ÷ √82.5, and
  the 1000 simulated decades), 48, 49 and 50 (`PolyDegree` read by S and by
  the value in 2025, both in its readout). It leaves out 41–44 and 46 (χ²)
  and Part 4. No slide of that block needs a χ² value to be read.

### 1.6 Decisions taken in this brief

1. **σ_i, the ± of one yearly mean, is the scatter of one year about the
   fitted model**: √(S ÷ (N − number of fitted parameters)): 0.753 about
   the mean, 0.724 about the line (ten years), 0.64 (34 years), 0.85 (64
   years). In words on slide 40: "σ_i: the scatter of one year about the
   model, used as each year's ±; the thermometer's own uncertainty is far
   smaller." It is always written σ_i (bare σ is the width of a Gaussian, s
   the spread about the mean, with N − 1), and it is never called "the uncertainty
   of the yearly mean": a year's mean of 355 daily values is known far
   better than 0.7 °C; what scatters is the weather from year to year.
   This reproduces the design's three opening numbers and what SciPy's
   `linregress` prints in the seminar. One σ_i of 0.64 for all windows
   would give ± 0.71 for the ten years and ± 0.043 for the 64. Consequence:
   χ² at its lowest point equals N minus the parameters by construction
   (9.00, 8.00), so in this deck χ² gives the ± and does not test the
   model; slide 42 says so in one line. A second consequence: the flat line
   has χ² = 9.00 with its own σ_i and 9.74 with the line's; slide 45 shows
   both divisions, and both modes of `SlopeChi2` print the σ_i in use. The
   test of a model by χ² is P11's, where σ_i = √n_i comes from counting.
2. **Every number can be redone from the slide.** Part 1 uses the four
   values at two decimals. Parts 2 and 3 use the ten means at three
   decimals, as printed in the table of slide 23, and the JSON holds
   nothing finer. The file's unrounded means give the same results at the
   printed digits (â = 0.1052 and σ_a = 0.0797 °C per year, b̂ = 7.559),
   which is what SciPy prints in the seminar; they differ in the fourth
   digit of the sums (Σd·x = 10.144 against 10.149). Two-decimal values would give
   S = 4.17 and ± 0.79.
3. **Units of the slope:** °C per year on every slide and in every demo up
   to slide 33 (the algebra, the map, `DescentValley`, `LineDescent`);
   slide 33 converts once (0.105 °C per year = 1.05 °C per decade); °C per
   decade from slide 34 to the end. The opening table (slide 4) is per
   decade, with the unit written.
4. **Δχ² = 1 is shown first on the mean of the ten years** (flat model),
   not on the four values: the same points then carry the slope.
5. **The rate recall uses the two five-year means of the ten years**, so
   no value from outside the ten is needed. It is a recall line on slide
   25, not a slide of its own (the former slide 24 is cut: coherence fix
   8).
6. **The machine check closes Part 2**, two slides as design 6.1 row 10
   asks: the machine's answer beside the hand slope of slide 33 on slide
   36 (minutes 70.5–74, inside the window of 50–80), and the check
   (`part="check"`) on slide 37 (minutes 74–76.5, 41 min before the end,
   at least the 15 the design asks). It checks the slope and the start year against the hand fit;
   the ± the machine leaves out is what Part 3 builds, and the Answer
   slide gives the machine's slope its ±.
7. **"Slope" means a, or the exponent on logarithmic axes.** In Part 1,
   before a line exists, dS/dμ is "the slope of S". From slide 27 on, a
   derivative of S is "how fast S changes as a moves", "the partial
   derivative" or "the gradient", never "the slope".
8. **Off the main path:** the D⁰ peak (P11), the closed form's derivation,
   the normal equations, the likelihood, one year per step, the scatter of
   one year estimated three ways, χ² with and without the slope, the
   summary table's periods, the 3Blue1Brown clip, `FitLine`, `Chi2Valley`.

## 2. Main path: 55 slides, about 117.5 min

Every slide: prose ≤ 25 words; `card card-primary` with a padding class;
one caption as `note-text`; U+2212; a note ending `(~N min)`. "L09" is
`09_Parameter_Estimation_and_Fitting.md`; "parked" is
`lectures/content/parked/09_for_the_curious.md`. Every formula enters
through `<FormulaSteps>`, one new symbol per click, each read aloud in the
note. `FormulaSteps` takes the one subset of style guide section 5 for
all decks (`\div`, `\frac`, `\times`, `\approx`, `\leftarrow`, `|`,
`e^{}`, `%`); this deck uses `\frac`, `\times`, `\leftarrow` and
superscripts, besides the symbols it introduces or recalls (Σ, √, ∂, χ²,
the hat; section 8 asks whether the subset lists them).

**Division** (style guide section 5): a stacked fraction in every
`FormulaSteps` step that defines a quantity (the yearly mean on 5, μ̂ on
15, s on 39, z on 41, χ² on 42, σ_i on 45, the derivatives on 14, 19,
28 and 30); ÷ in running arithmetic in captions,
cards, tables, quick checks and notes; "/" on a slide only inside code and
file paths. A derivative in a caption, table head or quick check is
written stacked too (inline `\frac{dS}{d\mu}`, read "d S by d mu"), never
dS/dμ. **Numbers:** no space before % (68%); a thin space from five
digits upward (33 095), four-digit numbers closed (4332.589), except in a
table column that mixes four- and five-digit numbers, where every number
takes it (slide 52).

**Minutes**, by the course's one timing convention: a demo slide 3 min
plus 1 per predicted press beyond three; a `FormulaSteps` slide 2 to 3;
the room 5 to 8, stated (here 5); clips counted (none on the main path).
Aim 110 to 118.

**Python on a slide** (style guide, section "Mathematics"): a number goes
through `FormulaSteps`; this deck shows Python only on the machine-check
slides (36–37). No runner block, no recall block.

**Words for variation** (design 6.2, `terms.json`): spread (how far data
lie from their mean, measured by s), width (σ of a curve), scatter (the
spread of repeats about what is expected: a year about the model, the
1000 simulated slopes), uncertainty (the ± of a result). "Error" on a
slide only in "error bar", "standard error", "systematic error" and
"error message".

Wording rules of this deck (decisions 1 and 7): σ_i, never bare σ, for the
scatter of one year about the model; fitted values wear a hat from slide
15 on (μ̂, â, b̂); "slope" is a or the exponent on logarithmic axes, and from slide 27 on a
derivative of S is "how fast S changes", "the partial derivative" or "the
gradient".

### Front (7.5 min)

**1. (cover)** · `layout: cover` · 0.5 min
- `title: Fitting by Gradient Descent`; aims from frontmatter.
- Source: NEW (form of 6.1).

**2. All models are wrong but some are **useful**.** · `layout: quote` · 0.5 min
- George E. P. Box, 1979 (*verify the wording and the source*).
- Source: L09 quote slide.
- Note: a model is a formula with numbers left open; the data choose them.

**3. The Data: Daily Mean Temperatures of Vilnius Since **1881**** · default, `<DataCard>` · 2.5 min
- The five-row card of 1.2 A and the verbatim row of 1 July 2024 (`  226`
  = 22.6 °C).
- Source: NEW.
- Note: tenths of a degree; a blank is a day not measured; `S` names the
  source. The card's size and licence rows are the common rows of
  `ghcn-vilnius`, worded as in every deck that shows the file. The
  `**Say:**` line of 1.5. **If asked:** the source letter
  changes on 1 January 1994.

**4. Slopes of the Vilnius Yearly Means from Three Start **Years**** · `class: fill` · 2 min
- Figure `viz_p10_opening.svg`: 64 yearly means 1961–2024, without error
  bars, and three fitted lines; beside it a table: 2015–2024, 10 years,
  +1.05 ± 0.80; 1991–2024, 34, +0.55 ± 0.11; 1961–2024, 64, +0.393 ± 0.057
  °C per decade.
- Source: NEW (replaces L09 "Yearly Means, 2016–2025").
- Note: **Ask:** the question of 1.4.

**5. A Yearly Mean from the Daily **Values**** · default · 2 min
- `FormulaSteps`: 2024: 355 values, sum 33 095 tenths · `\text{mean} =
  \frac{\text{sum}}{\text{days}}` · `= \frac{33\,095}{355} = 93.23` tenths ·
  `= 9.32 °C`. A small table: 1941, 212 days, left out; 2024, 355
  days, counted; 2025, 236 days (to 24 August), left out.
- Caption: a year counts with at least 350 days.
- Source: NEW.
- Note: **Say:** nine years of the record have fewer than 360 days.

### Part 1 · One Number (35.5 min)

**6. One **Number**** · `layout: section` · 0.5 min
- Line: "One number fitted to four yearly means."
- Source: L09 section "Part 2 · Fitting", reworded.

**7. Four Yearly Means, 2021–**2024**** · default · 1.5 min
- Table: 2021 7.05 · 2022 7.55 · 2023 8.46 · 2024 9.32 °C. Card: "A guess
  by eye: 8 °C or 8.5 °C." Caption: "Model: one number for all four, μ,
  its centre. μ is the model's parameter."
- Source: L09 "One Parameter, Four Values", on real means.
- Note: **Ask:** hands for 8, hands for 8.5. Terms defined here: model,
  parameter. μ as `notation.json` gives it: the centre of a model, here
  the one number of a constant model.

**8. The Miss of Each **Value**** · `class: fill` · 2.5 min
- Figure `viz_p10_misses.svg` (explainer "miss and pull", its upper half):
  the four values, the guess 8 as a line, each miss as a stick with its
  number: −0.95, −0.45, +0.46, +1.32. Beside it `FormulaSteps`:
  `d_i = y_i − μ` · `d_4 = 9.32 − 8` · `= +1.32 °C`.
- Caption: "y_i: the i-th measured value. d_i: its miss, value − guess.
  The four add to +0.38 °C."
- Source: L09 "The Miss of Each Value" (the figure) and NEW (the symbol
  rung of the ladder); one slide in place of the first draft's 8 and 9.
- Note: read "d i equals y i minus mu". **Ask:** which year does 8 °C miss
  most?

**9. Misses, Squares and S as the Guess **Moves**** · `class: demo` · 3 min
- `<MissSquares :stage="$clicks" :mu="8" :tangent="false">`: one slide,
  three stages on clicks (the first draft's slides 8, 10 and 12): (1) the
  misses; (2) their squares and the sum S; (3) S against μ.
- Caption: "S: the sum of the squared misses. The misses cancel (+0.38);
  their squares do not. Lowest at 8.095 °C: S = 3.02."
- Numbers: squares at 8: 0.90, 0.20, 0.21, 1.74, S ≈ 3.06; at 8.5: 3.68;
  at 8.095: 3.02.
- Source: L09 "The Miss of Each Value", "The Sum of Squared Misses", "S as
  a Function of μ".
- Note: **Do:** stage 1: press "8.5": only 2024 stays above; back to "8".
  Click: the squares; drag the slider. Click: the curve; "8": 3.06; "8.5":
  3.68; "the mean": 3.02, the misses add to 0. **Say:** a miss of 1.32
  counts eight times a miss of 0.46. No tangent is drawn here: it enters
  on slide 12. Term defined: minimum.

**10. The Sum S, Written with **Σ**** · default · 2 min
- `FormulaSteps`: `S = d_1^2 + d_2^2 + d_3^2 + d_4^2` · `= \sum d_i^2` ·
  `= 0.9025 + 0.2025 + 0.2116 + 1.7424` · `= 3.059 °C²`.
- Recall line: "Σ adds over the four years."
- Source: NEW.
- Note: S is in °C²; the best guess makes it smallest.

**11. The Slope of S from a **Nudge**** · `class: fill` · 2 min
- Table at μ = 8, S = 3.059: h = 1 → 6.299, +3.24 · h = 0.1 → 3.023, −0.36 ·
  h = 0.01 → 3.0518, −0.72. Columns: h; S(8 + h); change of S ÷ h. Beside
  it figure `viz_p10_nudge.svg` (explainer "the derivative as a slope"): S
  against μ, the point at 8, the points at 8 + 1 and 8 + 0.1, the straight
  line through each pair.
- Symbol card: "h: a small nudge of μ." (h's first main-path week: this
  one; it counts in this deck's budget.)
- Caption: "The smaller the nudge, the closer the rate to −0.76 °C² per
  °C."
- Source: NEW (the design's nudge table; numbers of L09 "The Derivative").
- Note: **Say:** h = 1 gives the wrong sign: the far point lies past the
  bottom.

**12. From the Secant to the **Tangent**** · `class: demo` · 3 min
- `<SecantTangent :mu="8" :h="1">`.
- Caption: "Secant: the line through two points of the curve. Tangent: the
  line that touches it at one point. The tangent's slope: the derivative."
- Source: L09 "The Derivative".
- Note: **Do:** h = 1: +3.24; 0.1, 0.01, 0.001: −0.36, −0.72, −0.756; then
  drag the point: right of 8.095 the slope is positive, at 8.095 it is 0.
  **Say:** as h shrinks the secant turns onto the tangent. Terms defined:
  secant, tangent, derivative.

**13. The Derivative of One Squared **Miss**** · default · 2.5 min
- `FormulaSteps` (three lines): `(d − h)^2 − d^2 = −2 d h + h^2` · divided
  by h: `−2 d + h` · h shrinks: `−2 d`.
- Card "Checked on 2024": d = 1.32: (1.31² − 1.32²) ÷ 0.01 = −2.63 = −2.64
  + 0.01.
- Source: L09 "The Derivative of a Square", left card.
- Note: raising μ by h shrinks every miss by h.

**14. The Derivative of **S**** · default · 2 min
- `FormulaSteps`: `\frac{dS}{d\mu} = −2 d_1 − 2 d_2 − 2 d_3 − 2 d_4` ·
  `= 1.90 + 0.90 − 0.92 − 2.64` · `= −0.76` · `= −2 \sum d_i`. Beside it
  the last rows of the nudge table: −0.72 (h = 0.01), −0.756 (h = 0.001).
- Caption: "$\frac{dS}{d\mu}$: the slope of S at μ. The slope of a sum is
  the sum of the slopes of its terms."
- Source: L09 "The Derivative of a Square", right card; the line of four
  terms is NEW.
- Note: read "d S by d mu". **Say:** negative: S falls as μ grows.

**15. The Minimum of S Is the **Mean**** · default · 2.5 min (bridge slide)
- `FormulaSteps`: `−2 \sum (y_i − \hat\mu) = 0` · `\sum (y_i − \hat\mu) =
  \sum y_i − N \hat\mu` · `32.38 − 4 \hat\mu = 0` · `\hat\mu =
  \frac{32.38}{4} = 8.095 °C`. Card: "For any N: μ̂ = Σ y_i ÷ N, the mean. Ten years: 80.326
  ÷ 10 = 8.03 °C."
- Caption: "μ̂, 'mu hat': the value the data choose."
- Source: L09 "The Minimum of S Is the Mean"; the two middle lines are NEW.
- Note: at the lowest point the slope is 0. The mean is the number with
  the smallest sum of squared misses, for any data.

**16. The Smallest S of Three **Values**** · `<QuickCheck>` · 1 min
- Task: values 1, 2 and 6: the μ with the smallest S, and S there. Answer:
  3, the mean: 4 + 1 + 9 = 14 (at 2: 1 + 0 + 16 = 17).
- Source: L09 Quick Check (slide 29 of the titles list); placed after the
  slide that derives the rule it uses.

**17. The Lowest Point of a Rope, Found **Blindfolded**** · `class: room` · 5 min
- Three-step diagram: (1) feel which way the rope goes down; (2) step that
  way, a long step where it is steep, a short one where it is flat;
  (3) repeat on each call. Expected: about 5 calls. Demo 3.1.
- Source: NEW.
- Note: **Do:** round 1 with steps of one fixed pace, stopped after four
  calls; round 2 with steps by steepness. **Ask:** before round 2: will it
  settle?

**18. One Step Downhill, in **Numbers**** · default · 2 min
- Table from μ = 5, columns μ; slope $\frac{dS}{d\mu}$; 0.1 × slope; the new μ:
  5, −24.76, −2.476, `μ ← 5 + 2.476 = 7.476` · 7.476, −4.95, −0.495, 7.971 ·
  7.971, −0.99, −0.099, 8.070.
- Caption: "←, 'becomes': the new value replaces the old. Negative slope:
  μ moves up. The steps shorten as the slope flattens."
- Source: parked "Three Steps by Hand" (numbers recomputed).
- Note: the slope at 5 is −2 × (32.38 − 4 × 5). The one new symbol here is
  ←; η waits for the next slide.

**19. The Update **Rule**** · default · 2 min
- `FormulaSteps`: `μ \leftarrow μ − 0.1 × slope` · `μ \leftarrow μ − 0.1
  \frac{dS}{dμ}` · `μ \leftarrow μ − η \frac{dS}{dμ}` · `5 − 0.1 × (−24.76)
  = 7.476`.
- Caption: "η, 'eta': the step size, chosen by hand. The gradient is the
  slope of S; stepping against it until it is 0: gradient descent."
- Source: L09 "The Update Rule", without θ and without the three cards.
- Note: **If asked:** machine learning calls η the learning rate and S the
  loss. Terms defined: step size, gradient, gradient descent.

**20. The Step Size **η**** · `class: demo` · 3 min
- `<DescentSteps :eta="0.1" :start="5">`.
- Caption: "η = 0.1 settles; 0.25 swings between 5 and 11.19; 0.3 flies
  off. The steps settle for η below 0.25."
- Source: L09 "The Step Size η".
- Note: **Do:** η = 0.1, five steps: 7.476, 7.971, 8.070, 8.090, 8.094;
  then 0.2 (zigzags, settles: 9.95, 6.98, 8.76), 0.25 (swings between 5
  and 11.19), 0.3 (flies off), 0.01 (creeps). **Ask:** before 0.25 and
  before 0.3 only: settle, swing or fly off? **If asked:** each step
  multiplies the gap by 1 − 8η.

**21. One Step with a Step Size of **0.125**** · `<QuickCheck>` · 1 min
- Task: from μ = 5, slope −24.76, with η = 0.125: where the first step
  lands. Answer: 5 + 0.125 × 24.76 = 8.095: on the lowest point, in one
  step.
- Source: NEW (the demo before it does not run this value).
- Note: **If asked:** 1 − 8 × 0.125 = 0.

### Part 2 · A Line (33.5 min)

**22. A **Line**** · `layout: section` · 0.5 min
- Line: "Two parameters: S becomes a surface."

**23. Ten Yearly Means, 2015–**2024**** · `class: fill` · 1.5 min
- Figure `viz_p10_ten_years.svg` (no error bars) beside the table of the
  ten values with x = 0 … 9, three decimals: 8.213, 7.273, 7.228, 7.922,
  8.613, 8.698, 7.048, 7.547, 8.461, 9.323.
- Caption: "x: years since 2015. Mean of the ten: 80.326 ÷ 10 = 8.03 °C."
- Source: L09 "Yearly Means, 2016–2025" (figure form).
- Note: every number of the fit comes from these ten values as printed.

**24. (cut)** · 0 min
- The recall slide "A Rate Is a Difference Divided by a Time", the first
  item of the old skip list, is cut for good (coherence fix 8). Its
  number becomes the recall line of slide 25; the figure
  `viz_p10_rate.svg` is not made. Slide numbers 25–56 are kept in this
  brief so that the other briefs' and the design's references hold; the
  deck renumbers them 24–55 at build, and the lecture page's plan is
  recounted.

**25. The Line f(x) = a x + b with a = 0.1, b = **7.5**** · `class: fill` · 3 min
- Figure `viz_p10_line_parts.svg`: the line with b marked at x = 0 and a
  as the rise over one year. `FormulaSteps`: `f(x) = a x + b` · `f(9) = 0.1
  × 9 + 7.5` · `= 8.4 °C`.
- Caption: "a: the slope, °C per year. b: the line's value in 2015, °C."
- Recall line: "Rate: difference ÷ time. Five-year means: (8.215 − 7.850)
  ÷ 5 = 0.073 °C per year." (With the caption, under 25 words.)
- Source: L09 "Two Models: Constant and Linear"; the recall line takes the
  number of the cut slide 24.
- Note: two picked years give any answer (2020 → 2021: −1.65 °C in one
  year); a line uses all ten. 2024 was measured at 9.323: this trial line
  misses it by +0.923. From here "slope" means a. a and b are the line's
  letters in every deck (`notation.json`).

**26. The Misses of Two Trial **Lines**** · `class: fill` · 2 min
- Figure `viz_p10_trial_lines.svg`: line A (a = 0, b = 8), S = 5.11; line B
  (a = 0.2, b = 7.5), S = 6.28; the misses as sticks.
- Caption: "d_i = y_i − f(x_i): data minus model, also called the
  residual."
- Source: L09 "S for Two Trial Lines".
- Note: B misses 2021 by −1.65 °C: 2.73 of its 6.28. "Residual" is named
  here and nowhere else.

**27. S Nudged Along a, with b Held at **8**** · `class: fill` · 2.5 min
- Table at a = 0, b = 8 (S = 5.113): h = 0.1 → 5.934, +8.20 · 0.01 → 4.939,
  −17.45 · 0.001 → 5.0933, −20.01. Columns: h; S(0 + h, 8); change of S ÷ h.
  Beside it figure `viz_p10_cut_along_a.svg`, drawn as the figure of slide
  11: S against a with b = 8 (lowest at a = 0.036, S = 4.75), the point at
  a = 0, the points at 0.1 and 0.01, the straight line through each pair.
- Caption: "Only a moves. The rate approaches −20.30: how fast S changes
  as a moves."
- Source: NEW (the nudge and its picture before the formula).
- Note: again the largest nudge has the wrong sign: 0.1 lies past the
  lowest point of this cut. The rate differs from −20.30 by 285 h.

**28. The Partial Derivatives of **S**** · default · 3 min
- `FormulaSteps`: one year first, `2024: x = 9, d = 1.323: −2 × 1.323 × 9 =
  −23.81` · `\frac{\partial S}{\partial a} = −2 \sum d_i x_i` · `= −2 ×
  10.149 = −20.30` · `\frac{\partial S}{\partial b} = −2 \sum d_i` · `= −2 ×
  0.326 = −0.65`.
- Caption: "∂, 'partial': how fast S changes as one parameter moves, the
  other held. The two together: the gradient of S."
- Source: L09 "Gradient Descent for Two Parameters" (data minus model: the
  sign of the registry, not L09's ŷ − y); the one-year line is NEW.
- Note: raising a by h lifts the line in 2024 by 9h, so that miss shrinks
  by 9h and its square changes at −2 d × 9 (slide 13 with 9h in place of
  h); every year carries its own x_i. Checks: the nudge of slide 27 gave
  −20.01 at h = 0.001; b nudged by 0.001 gives −0.642 = −0.652 + 10 ×
  0.001. Term defined: partial derivative; gradient restated for two
  parameters.

**29. The Map of S over a and **b**** · `class: fill` · 2.5 min
- Figure `viz_p10_map_of_s.svg` (explainer "a surface over two
  parameters"): contours of S over a (°C per year) and b (°C); the start
  (0, 8), S = 5.11, with an arrow pointing downhill; the lowest point
  (0.105, 7.56), S = 4.19.
- Caption: "Each contour joins the (a, b) whose lines have the same S.
  Where contours lie close, S changes fast."
- Source: NEW (the design: the map before the 3D valley; here also before
  the first step).
- Note: **Ask:** from the start, which way is downhill? The arrow has
  20.30 along a and 0.65 along b. Term defined: contour.

**30. The First Step of the Line, in **Numbers**** · default · 2 min
- `FormulaSteps`: `a \leftarrow a − η \frac{\partial S}{\partial a}` ·
  `= 0 − 0.003 × (−20.30) = 0.0609` · `b \leftarrow b − η \frac{\partial S}
  {\partial b}` · `= 8 − 0.003 × (−0.65) = 8.0020`. Beside it the map of
  slide 29, small, with this step drawn.
- Caption: "η = 0.003. a in °C per year. S: 5.11 → 4.94."
- Source: L09 "Gradient Descent for Two Parameters", second card.

**31. The Descent Path on the Surface of **S**** · `class: demo` · 3 min
- `<DescentValley :eta="0.003" :steps="0">`, axis and readout of a in °C
  per year, as on slides 27–30.
- Caption: "S as the height over the map: 5.11 at the start, 4.19 at the
  bottom. The steps settle for η below 0.0034, set by the steep
  direction."
- Source: L09 "The Descent Path on the Surface of S(a, b)".
- Note: **Do:** 0, 1, 2, 3: a goes 0.061, 0.017, 0.052 °C per year, back
  and forth across the valley; play: the zigzag, then the creep to (0.105,
  7.56); η = 0.0035: wider each step; 0.004: flies off by step 10; the
  start on the valley floor (−0.05, 8.55): no zigzag. **Say:** the steep
  direction sets how large η may be, the flat one how many steps it takes.

**32. The Descent Drawn as the Fitted **Line**** · `class: demo` · 3 min
- `<LineDescent :steps="0" :bars="false" s-axis="linear">`: left the ten
  points without error bars and the line of the current step; right S
  against the step number on a linear axis, from 5.11 down to 4.19.
- Caption: "Each point of the path is one line through the ten years. 291
  steps until a is within 0.0005 °C per year of its final value."
- Source: L09 "The Same Descent on the Data" (mode "one year" stays in the
  component, used in For the Curious).
- Note: **Do:** 0, 1, 2, 3: the line tilts up, back, up; play: it settles
  on the dashed line; η = 0.004, 10 steps: it swings wider.

**33. The Least-Squares **Line**** · `class: fill` · 1.5 min
- Figure `viz_p10_best_line.svg` (no error bars). Cards: "â = 0.105 °C per
  year = 1.05 °C per decade; b̂ = 7.56 °C." "S = 4.19, the smallest; the
  trial lines: 5.11 and 6.28."
- Caption: "Through the middle of the years and the mean: 7.56 + 0.105 ×
  4.5 = 8.03 °C."
- Source: L09 "The Least-Squares Line".
- Note: â and b̂ wear the hat of slide 15: chosen by the data. The slope is
  given in °C per decade on every later slide. Term defined: least
  squares.

**34. The Largest Step Size, on Four Values and on the **Line**** · `<QuickCheck>` · 1 min
- Task: the steps settle for η below 0.25 on the four values and below
  0.0034 on the ten years' line: the ratio, and the direction of the map
  that sets it. Answer: 0.25 ÷ 0.0034 = 73 times smaller; the steep
  direction, across the valley.
- Source: NEW (the first draft asked for η = 0.006, which the demo before
  it had already shown with 0.004).

**35. Minuit, a Minimiser Written at **CERN**** · default, corner tag "CERN" · 2 min
- Table, one row per method, columns "steps or calls" and "sums over the
  ten years": plain gradient descent, η = 0.003: 291 steps, each two sums
  (the two partial derivatives): 582 · Minuit from the same start (0, 8):
  32 calls of S: 32 **(c)** (iminuit 2.33.0, MIGRAD without a supplied
  gradient; recomputed at build).
- One line: "From values of S alone it estimates how fast S changes and
  how that rate itself changes."
- Caption (`note-text`): the addresses of section 4.
- Source: NEW.

**36. A Machine's Fit of the Yearly **Means**** · `<MachineCheck>` · 3.5 min
- The two-row table of section 4, from the real run.
- Source: NEW.

**37. The Check: the Slope, Its Start Year, Its **±**** · `<MachineCheck part="check">` · 2.5 min
- Table: the machine's slope beside the slopes by hand: 2015–2024 +1.05 ±
  0.80; 1991–2024 +0.55 ± 0.11; 1961–2024 +0.393 ± 0.057; all 134 years
  +0.054 ± 0.020 °C per decade. The check line and the CERN line of
  section 4.
- Source: NEW.
- Note: the ± the machine left out, or gave without saying how, is built
  next. Term defined: toy (a simulated sample).

### Part 3 · The Uncertainty of the Slope (30 min)

**38. The Uncertainty of the **Slope**** · `layout: section` · 0.5 min
- Line: "From how fast S rises around its lowest point."
- Source: L09 section of the same name.

**39. The Ten Yearly Means: Mean, Spread, Standard **Error**** · default · 2.5 min (recall)
- `FormulaSteps`: `s = \sqrt{\frac{\sum (y_i − 8.033)^2}{N − 1}}` ·
  `= \sqrt{\frac{5.103}{9}} = 0.753 °C` · `\frac{s}{\sqrt{N}} =
  \frac{0.753}{\sqrt{10}} = 0.238` · mean: 8.03 ± 0.24 °C.
- Source: L09 "The Scatter of the Yearly Means: σ", extended by the
  standard error.
- Note: s, the spread: how far the years lie from their mean; the mean
  of ten is √10 times better known. **If asked:** neighbouring years are treated as
  independent.

**40. An Error Bar Is the Point ± **σ_i**** · `class: fill` · 2 min (recall)
- Figure `viz_p10_error_bars.svg` (explainer "error bar"): the ten points
  with bars of ± 0.75 °C and the flat line at 8.03. Card: "2015: 8.21 ±
  0.75, from 7.46 to 8.96 °C." "6 of 10 bars reach 8.03."
- Caption: "σ_i: the scatter of one year about the model, used as each
  year's ±. Here σ_i = s = 0.753 °C; the thermometer's own uncertainty
  is far smaller."
- Source: L09 "Error Bars".
- Note: about two bars in three reach the right value; 2016, 2017, 2021
  and 2024 do not. **Say:** the bar is weather from year to year, not a
  doubt about the thermometer.

**41. A Miss Counted in Error Bars: the **Pull**** · `class: fill` · 2 min
- The figure of slide 40 with the miss of 2024 marked and measured in
  bars (explainer "miss and pull"). `FormulaSteps`: `z_i =
  \frac{d_i}{\sigma_i}` · `z_{2024} = \frac{9.323 − 8.033}{0.753}` ·
  `= 1.71`.
- Caption: "z: a distance counted in uncertainties. For a point against a
  model it is called the pull."
- Source: L09 "The Pull and χ²", first rows.

**42. χ²: the Squared Pulls, **Added**** · default · 2.5 min
- Table of the ten z_i²: 0.06, 1.02, 1.14, 0.02, 0.59, 0.78, 1.71, 0.42,
  0.32, 2.94. `FormulaSteps`: `\chi^2 = \sum z_i^2` · `= 9.00` ·
  `= \frac{S}{\sigma_i^2} = \frac{5.103}{0.567}`.
- Caption: "The same valley as S, counted in error bars. 9.00 = N − 1,
  because σ_i came from these ten values."
- Source: L09 "The Pull and χ²".
- Note: one error bar away adds 1, two add 4. Term defined: χ², read "chi
  squared".

**43. One Standard Error of the Mean Raises χ² by **1**** · `class: demo` · 3 min
- `<SlopeChi2 param="mean">`: left the ten points and the flat line μ,
  right χ² against μ; the readout prints "σ_i = 0.753 °C" and a three-row
  table that the buttons fill: standard errors from the best 0, 1, 2; μ
  8.03, 8.27 (7.79), 8.51 (7.56); χ² 9.00, 10.00, 13.00.
- Caption: "0, 1, 2 standard errors (0.24 °C each) from 8.03 °C: χ² =
  9.00, 10.00, 13.00. Δ, 'delta': change in. Δχ² = 1, then 4."
- Source: NEW mode of `SlopeChi2` (the design: Δχ² = 1 where the answer is
  known).
- Note: **Do:** "best": 9.00; "±1": 7.79 and 8.27, χ² = 10.00 both times;
  "±2": 13.00. **Say:** the ± of slide 39 is where χ² has risen by 1; two
  of them raise it by 2² = 4.

**44. χ² One and Two Standard Errors **Away**** · `<QuickCheck>` · 1 min
- Task: the lowest χ² is 20.0: its value one standard error away, and two.
  Answer: 21.0; 20.0 + 2² = 24.0.
- Source: L09 Quick Check (slide 55 of the titles list).

**45. The Scatter of the Ten Years About the **Line**** · `class: fill` · 2.5 min
- Figure `viz_p10_pulls.svg` (explainer "miss and pull"): the points, the
  line, under them the ten pulls with a band of ± 1. `FormulaSteps`:
  `\sigma_i = \sqrt{\frac{S}{N − 2}}` · `= \sqrt{\frac{4.189}{8}}` ·
  `= 0.724 °C`. Card: "With σ_i = 0.724: the line, χ² = 4.189 ÷ 0.524 =
  8.00; the flat line, 5.103 ÷ 0.524 = 9.74."
- Recall line: "N − 2: two numbers, a and b, were taken from the data."
- Source: L09 "The Residuals of the Line", with the pulls.
- Note: the largest pull: 2021, −1.58; 7 of 10 inside ± 1. The flat line
  had χ² = 9.00 when its own σ_i, 0.753, was used; with the line's 0.724
  it has 9.74. Term defined: degrees of freedom (8).

**46. χ² Around the Best **Slope**** · `class: demo` · 3 min
- `<SlopeChi2>` (slope mode); the readout prints "σ_i = 0.724 °C".
- Caption: "One standard error of the slope, σ_a, raises χ² by 1: from
  8.00 to 9.00. â = +1.05 ± 0.80 °C per decade."
- Source: L09 "χ² Around Its Minimum".
- Note: **Do:** "best": +1.05, χ² = 8.00; drag to each side: the line
  tilts around the mean point; "−1σ_a", "+1σ_a": +0.26 and +1.85, χ² =
  9.00; "no trend": 9.74, 1.3 standard errors from the best. **Say:** the
  intercept follows the slope; χ² rises by 1 one standard error away, as
  it did for the mean on slide 43. **If asked:** Minuit reports a
  parameter's ± the same way (4.2).

**47. The Slope of Ten Years and Its **±**** · `class: fill` · 2.5 min
- Figure `viz_p10_slope_interval.svg` (explainer "the Gaussian and its
  areas"). Cards: "â = +1.05 ± 0.80 °C per decade; z = 1.05 ÷ 0.80 = 1.3
  from zero" · "65%: +0.26 to +1.85; 95%: −0.78 to +2.89: zero inside" (Student's t) ·
  "The ± checked: 0.724 ÷ √82.5 = 0.0797 °C per year; 1000 simulated
  decades: the slopes scatter by 0.81 °C per decade."
- Recall line: "68% of a Gaussian lies within one standard error, 95%
  within two."
- Source: L09 "Intervals of the Slope"; the check card is NEW (the check
  rung of σ_a on the main path).
- Note: ten years cannot tell this trend from zero. 82.5 is Σ(x_i − 4.5)²:
  how far the ten years lie from their middle, squared and added. **If asked:** with 8
  degrees of freedom the ranges are a little wider (Student's t).

**48. The Slope and Its ± for Every Start **Year**** · `class: demo` · 3 min
- `<StartYear>` (NEW, 3.3). Caption: "From 1961: +0.393 ± 0.057. From
  1991: +0.55 ± 0.11. From 2015: +1.05 ± 0.80 °C per decade."
- Source: NEW; replaces L09 "Leaving One Year Out" and "The Trend of the
  Ten Years".
- Note: **Ask:** before the drag: will the ± grow or shrink with more
  years? **Do:** "2015", then drag back: 2010 +1.30 ± 0.37, 1991, 1961; z
  grows from 1.3 to 6.9. (The "one year out" presses are cut for good,
  coherence fix 8; their numbers stay in the component and in the lecture
  notes.) **Say:** the start year is a choice of the
  analyst and belongs beside the number.

**49. What the ± Does Not **Cover**** · default · 2.5 min
- Table, three rows, each with its size:
  the start year: +0.393 from 1961, +1.30 from 2010 ·
  how the daily mean is made, source `r` to 1993, `S` from 1 January 1994:
  a step of 0.25 °C against (max + min) ÷ 2; taken out, +0.55 → +0.51 from
  1991 and +0.393 → +0.336 from 1961 ·
  missing days, 2024 has 355 of 366: filled with the days' 1991–2020
  means, 9.32 → 9.16 °C and +1.05 → +0.97 on the ten years.
- Source: L09 "Reporting a Fit", last row; measured cases in place of "a
  new sensor".
- Note: the ± comes from the scatter alone: statistical. A change in how
  the value is made shifts every later year: systematic. From 1961 the
  shift, 0.058, is as large as the ±, 0.057. **If asked:** the daily
  maximum and minimum change their source on the same day, so 0.25 °C is
  the size of the effect, not a correction.

**50. **Overfitting**: a Polynomial Through Every Point** · `class: demo` · 3 min
- `<PolyDegree :degree="1">`; the readout prints the degree, S, χ² (with
  "σ_i = 0.724 °C") and the value in 2025.
- Caption: "A polynomial of degree 2 adds c x² to the line, degree 3 adds
  a term in x³. Degree 9: ten parameters for ten points."
- Source: L09 "Overfitting".
- Note: **Do:** degree 1: χ² = 8.00, 2025: 8.61 °C; then degree 9 at once:
  χ² = 0, 2025: 211 °C (the presses through degrees 2 to 8 are cut for
  good, coherence fix 8; the readout's table keeps them). **Say:** ten
  parameters for ten points leave nothing to test. Terms defined:
  polynomial, degree, overfitting.

### Part 4 · A Known Answer (11 min with the answer and the recap)

**51. A Known **Answer**** · `layout: section` · 0.5 min
- Line: "The same fit on data whose slope is known: 1.5."

**52. The Data: Eight Planets, Distance and **Period**** · default, `<DataCard>` · 2 min
- The card of 1.2 B beside the eight rows, with the pages' digits; the
  period column takes the thin space in every row (4 332.589 beside
  10 755.699).
- Source: NEW.
- Note: the whole data set is on the slide. Distance is the semimajor
  axis; the period is the sidereal one, a full turn against the stars.

**53. Period Against Distance on Linear and Logarithmic **Axes**** · `class: demo` · 3 min
- `<LogAxes>` (NEW, 3.4). Recall line: "On a logarithmic axis each mark is
  ten times the one below." (The same words in every deck that recalls
  it.)
- Source: NEW.
- Note: **Do:** linear: four planets in the corner; "best line": Mercury
  at −2443 days; switch both axes to log: the points line up; "slope 1":
  S = 0.857; "descend", η = 0.1, six presses: 1.34, 1.45, 1.48, 1.494,
  1.498, 1.499. **Say:** the update rule of slide 19 with the slope of
  this line in μ's place. **Ask:** before the descent: is the slope above
  or below 1?

**54. A Straight Line on Logarithmic Axes Is a Power **Law**** · default · 2.5 min
- `FormulaSteps`: slope 1.5: `distance × 10 → period × 10^{1.5} = × 31.6` ·
  Jupiter: `distance × 5.204 = × 10^{0.7163}` · `period × 10^{0.7163 ×
  1.5} = × 10^{1.0745}` · `= × 11.87`. Card: "Measured: 4332.589 ÷ 365.256
  = 11.86." Card: "Kepler's third law: period squared grows as distance
  cubed: (× 10)³ = 1000 = (× 31.6)²."
- Caption: "Fitted: 1.49902 ± 0.00060." The note: the ± comes from the
  planets' misses, up to 0.45% (Uranus).
- Source: NEW.
- Note: log₁₀ 5.204 = 0.7163: Jupiter is 0.7163 tenfold steps farther
  than Earth; the slope turns them into 1.0745 tenfold steps of period.
  1.5 lies 1.6 standard errors from the fit. Term defined: power law.

**55. The Trend of Vilnius, with Its ± and Its Start **Year**** · `class: fill` · 2 min (Answer)
- Table: 2015–2024: +1.05 ± 0.80, z = 1.3 · 1991–2024: +0.55 ± 0.11,
  z = 4.9 · 1961–2024: +0.393 ± 0.057, z = 6.9 · the machine's slope of
  slide 36 with the ± of its own start year. One line: "Not in the ±: the
  start year (+0.393 to +1.30); the 1994 change of source (−0.035 from
  1991, −0.058 from 1961); 2024's missing days (−0.09 on ten years)."
  Figure `viz_p10_answer.svg`: χ² over the slope for 1991–2024, the fitted
  number and its ± marked.
- Source: NEW (in place of L09 "Reporting a Fit").
- Note: the `**Say:**` line of 1.5.

**56. **Recap**** · default · 1 min

| Part | You can now |
|--|--|
| Number | write the sum of squared misses of a guess and step downhill to its lowest point |
| Line | fit a line with two parameters by gradient descent and say what limits the step size |
| Slope | give a fitted slope its ± from Δχ² = 1, with its start year and what the ± leaves out |
| Answer | test a fit where the answer is known: a power law as a line on logarithmic axes |

### The ladders, by slide

| Notion | Picture | Words | Symbols | Number | Check |
|--|--|--|--|--|--|
| Miss d_i | 8 (figure) | 8 (caption) | 8 | 8: 9.32 − 8 = +1.32 | 9, stage 1; the four add to +0.38 |
| S | 9 (the squares) | 9 (caption) | 10 | 10: 3.059 | 9: the demo's readout, 3.06 |
| h, the nudge | 11 (figure) | 11 (symbol card) | 11 | 11: h = 1, 0.1, 0.01 | 12: 0.001 |
| Derivative | 11 (figure), 12 | 12 (caption) | 14 | 11: +3.24, −0.36, −0.72 | 13, 14: −0.76 by algebra and from the four terms |
| The minimum is the mean | 9 (the curve) | 15 | 15 (hat) | 15: 32.38 ÷ 4 = 8.095 | 16 |
| The step and ← | 17 (room) | 18 (caption) | 18 | 18: 5 → 7.476 | 20 |
| η | 17 (the length of a step) | 19 (caption) | 19 | 19: 0.1 × 24.76 = 2.476 | 20, 21 |
| f(x) = a x + b | 25 | 25 (caption; the rate as a recall line) | 25 | 25: f(9) = 8.4 | 26: S of two lines |
| ∂S/∂a | 27 (the cut of S along a) | 27 (caption) | 28 | 27: +8.20, −17.45, −20.01; 28: −23.81 for 2024 | 28: −20.30; b by a nudge, −0.642 + 0.010 |
| Descent in two parameters | 29 (the map) | 29 | 30 | 30: 0.0609, 8.0020 | 31, 32, 33: S = 4.19 |
| σ_i and the error bar | 40 | 39, 40 | 40 | 40: 8.21 ± 0.75 | 40: 6 of 10 bars |
| z_i, the pull | 41 (figure) | 41 | 41 | 41: 1.71 | 42: the squares add to 9.00 |
| χ² | 42 (the table), 43 | 42 | 42 | 42: 9.00 = 5.103 ÷ 0.567 | 43 |
| Δχ² = 1 | 43 | 43 | 43 (Δ) | 43: 9.00, 10.00, 13.00 | 39: 0.753 ÷ √10 = 0.238; 44 |
| σ_a | 46 | 46 | 46 | 46: ± 0.80 | 47: 0.724 ÷ √82.5 = 0.0797; 1000 simulated decades: 0.81 |
| Power law on logarithmic axes | 53 | 53 | 54 | 54: × 10 → × 31.6 | 54: Jupiter 11.87 against 11.86 |

One new symbol per slide: d_i (8), S (9 in the demo's words, 10 in
symbols), h (11, its symbol card; its first main-path week is this one
since P9 moved it to For the Curious), dS/dμ (14, written stacked), the
hat (15), ← (18), η (19), f(x) = a x + b (25), ∂ (28), χ² (42), Δ (43).
Eleven new symbols on the main path: this deck's budget in the merged
`notation.json`. Used from other lectures, each restated at first use:
y_i, Σ, N, s, √, μ (`notation.json`: "the centre of a model: the one
number of a constant model (P10), a Gaussian's centre (P9, P11)"), σ
with a subscript (σ_i on 40, σ_a on 46), z, ±, log₁₀. The letters a and
b are the line's, as in every deck; σ₁, σ₂ (two independent
uncertainties, P9) appear only in For the Curious 7. No "<" or "≤" on a
slide: "below" in words. Not used: bare σ, θ, ŷ, r_i, ∇, ∝, x̄ and ȳ on
the main path (the mean is written in words or as μ̂); π and k not on a
slide (k only in the lecture notes, "k standard errors away adds k²", and
as the exponent in the seminar's code).

### Skip list, in this order

The old first three items (slide 24, the "one year out" presses of 48,
the degrees 2 to 8 of 50) are cut for good (coherence fix 8). What is
left: the η = 0.01 run of 20 and the linear "best line" press of 53
(about 1 min together, inside the 3 min of each demo) · slide 32,
`LineDescent` (3 min; the descent stays on 31): about 113.5 min. The CERN
slide (35) and the machine check (36–37) stay. For a Business School
block: 41–44, 46 and Part 4 (1.5).

## 3. Demos

Nine components on ten `class: demo` slides of the main path (`SlopeChi2`
twice, in its two modes), 3 min each by the course's timing convention
(no slide has more than three predicted presses): 30 min; one activity
with the room, 5 min, stated. Design 6.1, row 7, is to say whether its
"P10: 9" counts components or slides; until it does, see 7.3, item 12,
for the fallback if it counts slides. All on the
kit of design 6.4 (`DemoFrame`, `useDemoSync`, `fmt.js`, `useAxis`, a `src`
prop, labels from `notation.json`); every component's header lists the
numbers of 1.3 it was checked against. `check-demos.mjs` runs every slider
at its ends and middle, every button once.

What a demo may draw, by its place in the deck: no error bars before slide
40 (`MissSquares`, `DescentValley`, `LineDescent` and the figures of
slides 4, 23 and 33 draw none); no logarithmic axis before slide 53; no
tangent before slide 12; a in °C per year up to slide 33 and in °C per
decade after it. Readouts print σ_i (never bare σ) with its value, and
fitted values with their hats, as `notation.json` gives them; every ± has
two significant digits; numbers as `fmt.js` prints them (no space before
%, a thin space from five digits up, four-digit numbers closed, U+2212);
a derivative in a label is stacked, never written with "/".

### 3.1 With the room: the lowest point of a rope (slide 17)

- **Props** (lecture page, "For the lecturer"): a rope of about 5 m, a
  scarf, tape. Two students hold the rope's ends at shoulder height so that
  it sags to knee height; the tape marks the floor under the lowest point.
- **Round 1:** the blindfolded volunteer keeps one hand on the rope near
  an end. On each call "step" they say which way it goes down and take one
  fixed pace. Expected: they end stepping back and forth across the tape;
  stopped after four calls.
- **Round 2:** a long step where the rope is steep, a short one where it
  is nearly flat. Expected: within a hand's width of the tape in about 5
  calls (2 m, 1 m, 0.5 m, 0.25 m, 0.12 m if each step halves the gap).
- The diagram on the slide: feel the slope, step against it by its
  steepness, repeat.

### 3.2 Existing components

| Component | Slides | Props and data | Opening state and numbers | Changes |
|--|--|--|--|--|
| `MissSquares` | 9 | `:stage="$clicks"` (0 misses, 1 squares, 2 curve), `:mu="8"`, `:tangent="false"`, `src="data/p10_yearly_means.json"` (key `four`) | values 7.05, 7.55, 8.46, 9.32; μ from 7 to 9.5 in steps of 0.005; buttons "8", "8.5", "the mean" (8.095); S(8) = 3.059, S(8.5) = 3.679, S_min = 3.0229 | data from `src`, not constants; the stage follows the slide's clicks; the tangent and its slope are drawn only with `tangent` set; axis and buttons recomputed; squares to two decimals with "≈" where rounded |
| `SecantTangent` | 12 | `:mu="8"`, `:h="1"`, `src` | h buttons 1, 0.1, 0.01, 0.001: +3.24, −0.36, −0.72, −0.756; tangent −0.76; curve drawn for μ from 6 to 10.5 | data from `src`; ranges; the labels "secant" and "tangent" on the two lines |
| `DescentSteps` | 20 | `:eta="0.1"`, `:start="5"`, `src` | the paths of 1.3; plot from μ = 0 to 17; start between 2 and 14 | data from `src`; ranges |
| `DescentValley` | 31 | `:eta="0.003"`, `:steps="0"`, `:start="0"`, `src`, `unit="per-year"` | a in °C per year on the axis and in the readout. Starts (a, b): (0, 8.0) S = 5.11; (0.3, 7.5) S = 14.00; on the valley floor (−0.05, 8.55) S = 7.03; lowest point (0.105, 7.56), S = 4.19; the track turns `--warn` beyond η = 0.00342; box about −0.15 to 0.40 °C per year and 6.3 to 8.8 °C, set so that the three starts and their first ten steps lie inside | `MEANS` from `src`; box, starts and readout recomputed; x0 = 2015; the per-decade readout of 2026 leaves |
| `LineDescent` | 32 | `:steps="0"`, `:bars="false"`, `s-axis="linear"`, `src` | start (0, 8); the steps of 1.3; no error bars; right panel S against the step, linear, 4.0 to 5.2 °C²; mode "one year" (For the Curious): η = 0.001, the numbers of 1.3, there with `s-axis="log"` (S − S_min from 10⁻⁶ to 10²) and its recall line | data from `src`; x0 = 2015; NEW props `bars` and `s-axis` |
| `SlopeChi2` | 43, 46 | mean mode: `param="mean"`, `:sigma-i="0.7530"`; slope mode: `src`, `:sigma-i="0.7236"`, `:x0="2015"` | mean mode: the flat line μ from 7.2 to 8.9 °C; χ² = 9.00 at 8.03; buttons "best", "±1" (7.79, 8.27: 10.00), "±2" (7.56, 8.51: 13.00) that fill a three-row table in the readout. Slope mode: range −1.5 to 3.5 per decade; best +1.05, b̂ = 7.56, χ² = 8.00; ± 1σ_a at +0.26 and +1.85; "no trend" 9.74. Both modes print "σ_i = … °C" in the readout | NEW prop `param` (`'slope'` or `'mean'`); the prop `sigma` is renamed `sigma-i` and read from the JSON when unset; the "±2" button and the table; ranges |
| `PolyDegree` | 50 | `:degree="1"`, `src`, `:sigma-i="0.7236"` | the table of 1.3: S, χ² and the value in 2025 for each degree; the forecast year is 2025 | x0 = 2015, forecast year and σ_i as props; S in the readout beside χ² |
| `FormulaSteps` | 5, 8, 10, 13–15, 19, 25, 28, 30, 39, 41, 42, 45, 54 | `steps` | – | the one subset of style guide section 5 for all decks: `\div`, `\frac`, `\times`, `\approx`, `\leftarrow`, `\|`, `e^{}`, `%` (`\leftarrow` is the token this deck needed added) |

For the Curious only: `Chi2Valley` (χ² over a and b, σ_i = 0.724),
`FitLine` (`slope-first`, `:x0="2015"`, `:sigma-i="0.7236"`; "best fit"
snaps to 0.105, 7.56), `LineDescent mode="one"`. `LeaveOneOut` and
`MoreYears` are not used.

### 3.3 NEW · `StartYear` (slide 48)

- **Draws.** Left: the yearly means 1961–2024 with error bars of ± σ_i;
  the years before the chosen start faint; the fitted line over the years
  used; a handle on the year axis at the start year. Right: â with its
  ± σ_a for every start year 1961–2015 as a point with a bar, the chosen
  one in the accent colour, a dashed line at zero.
- **Controls.** Drag the handle or use the slider (1961–2015, one year a
  step); buttons "1961", "1991", "2015"; click a point to leave it out
  (drawn hollow), click again to return it; "reset" last.
- **Readout.** Years used; â ± σ_a in °C per decade, the ± with two
  significant digits (+0.393 ± 0.057, +0.55 ± 0.11); "σ_i, the scatter of
  one year about the line", in °C; z = â ÷ σ_a.
- **Numbers.** The table of start years in 1.3; with start 2015: without
  2024 +0.37 ± 0.87, without 2015 +1.60 ± 0.92, without 2021 +1.29 ± 0.69.
- **Rules.** σ_i is the scatter of the years used about their line, with
  N − 2; at least five years stay in.
- **Instruction line:** "Drag the first year. Click a point to leave it
  out."
- **Data.** `data/p10_yearly_means.json`: `years`, `days`, `means` (three
  decimals), 1961–2024.

### 3.4 NEW · `LogAxes` (slide 53; the same component serves P2)

- **Draws.** One scatter of labelled points. A switch per axis, "linear"
  or "log"; the points glide to their new places in 0.4 s. On a
  logarithmic axis the major marks are powers of ten and the minor marks 2
  to 9.
- **Props.** `src`, `x`, `y`, `labels`, `x-label`, `y-label`, `:line="true"`
  (P10: a draggable line), `:fit="true"` (a "best line" button on linear
  axes), `:descend="true"` with `:eta="0.1"` (P10: the "descend" button on
  log–log axes).
- **Controls in P10.** The two switches; drag the line or its two ends;
  "best line" (linear axes); on log–log axes "slope 1" and "descend": one
  press is one step of the update of slide 19, slope ← slope − η times
  how fast S changes as the slope moves (the label stacked), on the logs, the line turning about the mean point of the logs, as the line of
  `SlopeChi2` turns about its mean point; "reset" last.
- **Readout.** On log–log axes: the slope of the line (tenfold steps of
  period per tenfold step of distance), S of the logs, η and the number of
  steps taken; on linear axes: the slope in days per 10⁶ km and the line's
  value for Mercury. After the descent has settled: 1.49902 ± 0.00060.
- **Numbers.** Opening state: linear axes, no line. Linear best line: 13.1
  days per 10⁶ km, Mercury at −2443 days. Log–log: slope 1: S = 0.857; 1.4:
  0.034; 1.6: 0.035; 2: 0.864; descent from 1 with η = 0.1: 1.344, 1.451,
  1.484, 1.494, 1.498, 1.499; lowest S = 0.00001 at 1.49902.
- **Instruction line:** "Switch the axes. Press descend."
- **Data.** `data/p10_planets.json`: `names`, `semimajor_axis_1e6km`,
  `sidereal_period_days`, `source` (one address per planet), `updated`
  (one date per planet).

### 3.5 Static figures

New names, so the 2026 figures stay for the 2026 decks: `viz_p10_opening`
(4), `viz_p10_misses` (8), `viz_p10_nudge` (11), `viz_p10_ten_years` (23),
`viz_p10_line_parts` (25), `viz_p10_trial_lines` (26),
`viz_p10_cut_along_a` (27), `viz_p10_map_of_s` (29, and small on 30),
`viz_p10_best_line` (33), `viz_p10_error_bars` (40, and with one miss
marked on 41), `viz_p10_pulls` (45), `viz_p10_slope_interval` (47),
`viz_p10_answer` (55). The explainers of `figures/src/explainers.py`, each
with this deck's numbers and each on a named slide: "miss and pull" (8 its
upper half, 41, 45), "the derivative as a slope" (11, and the same drawing
for S along a on 27), "a surface over two parameters" (29), "error bar"
(40), "the Gaussian and its areas" (47). No title inside a plot;
regenerated with the canonical `figures` environment.

## 4. The machine check and the CERN link

### 4.1 Machine check (slides 36–37, minutes 70.5–76.5)

- **As a student writes it:** "Is Vilnius getting warmer? Fit the yearly
  means." with `LH000026730.csv` attached or named.
- **As a specification:** "The file is NOAA GHCN-Daily for Vilnius. `TAVG`
  is the daily mean in tenths of °C; a blank is a day not measured. Take
  the yearly mean of `TAVG` for every year with at least 350 values. Fit a
  straight line by least squares to 1991–2024. Give the slope in °C per
  decade with its standard error, the number of years, the first and last
  year and the scatter about the line. Show the code. Repeat from 1961 and
  from 2015."
- **Run it** on the chat tools the room uses, at least one that runs code
  and one that only reads text; five new chats each; record tool, tier,
  date, whether code ran, and how the 6.1 MB file was given. The slide
  shows that run, with its date.
- **Expected, an expectation and not a transcript:** a slope without its
  ±; or a start year chosen without saying, most likely every year of the
  file. By hand: all 134 complete years give +0.054 ± 0.020 °C per decade;
  with the incomplete years counted (1883 has 59 days and a "mean" of
  −5.63 °C; 2025 ends on 24 August) +0.084 ± 0.028.
- **The check, one line on slide 37:** "The same years by hand: the same
  slope? Its start year: named? Its ±: given, and from what?" The table
  above it carries the hand values: +1.05 ± 0.80 (2015), +0.55 ± 0.11
  (1991), +0.393 ± 0.057 (1961), +0.054 ± 0.020 (all 134 years). No χ² on
  this slide: it is defined five slides later.
- **The CERN line on slide 37** (the practice the plan names for P10,
  section 5.2: pulls and toy studies): "At CERN: before a fit's number is
  trusted, the same fit is run on 1000 simulated samples with a known
  slope (toys)." Its number for this deck is on slide 47: the slopes of
  1000 simulated decades scatter by 0.81 °C per decade, against the fit's
  ± 0.80.
- **Carried to the Answer slide (55):** the machine's slope with the ± of
  its own start year, from the table of 1.3 or from `StartYear`.
- **If the machine is right**, the slide shows that, and the same check
  confirms it.
- **Lecture page:** both prompts in full, the machine's code and answer,
  the five slopes of the five runs.
- **Seminar:** both prompts are run live in showcase example 3.

### 4.2 CERN link (slide 35)

- Minuit, a program for finding the lowest point of a function and the
  uncertainties of its parameters, written at CERN by F. James and M. Roos
  (Comput. Phys. Commun. 10 (1975) 343; *verify the reference*). Used
  today as Minuit2 inside ROOT and from Python as iminuit.
- Addresses, both opened on 17 Dec 2026 (HTTP 200); open again on the day:
  `https://root.cern/doc/master/Minuit2Page.html`,
  `https://scikit-hep.org/iminuit/`.
- On the slide, like against like, counted in sums over the ten years:
  plain gradient descent takes 291 steps, each with two sums (the two
  partial derivatives; no value of S is needed): 582 sums. Minuit's MIGRAD
  from the same start (0, 8) takes 32 calls of S, each one sum: 32 **(c)**
  (iminuit 2.33.0, no gradient supplied, so the 32 include the calls from
  which it estimates the derivatives; HESSE adds 10; the count depends on
  the version and is printed again at build). SciPy's `minimize` in the
  seminar: 3 iterations, 15 calls of S.
- In the note of slide 46: Minuit reports a parameter's ± where the
  function has risen by 1 (*verify the wording against the iminuit
  documentation: `errordef`, MINOS*). Checked on 17 Dec **(c)**: iminuit on
  χ² with σ_i = 0.7237 returns 0.1052 with a ± of 0.0797 for a and
  7.559 with 0.425 for b, the numbers of 1.3.

## 5. Recap, For the Curious, Check Yourself, Glossary

**Recap:** the table of slide 56; its rows equal the section keywords
(Number, Line, Slope, Answer).

**For the Curious** (`layout: section`, 0 min), from the parked file and
from the main path's first draft, renumbered on the real means:

1. "χ² of a Trial **Line**" (`FitLine`; shown in the seminar's example 4).
2. "χ² over Slope and Intercept: One Lowest **Point**" (`Chi2Valley`).
3. "Slope and Intercept from the **Sums**": â = Σ(x_i − 4.5)(y_i − 8.033) ÷
   Σ(x_i − 4.5)² = 8.682 ÷ 82.5 = 0.1052.
4. "The Normal **Equations**".
5. "σ_a in Closed **Form**": 0.724 ÷ √82.5 = 0.0797 °C per year, derived.
6. "1000 Simulated **Decades**": the toy study of 1.3 as a histogram of
   the 1000 slopes: mean +1.04, scatter 0.81 °C per decade; 629 of 1000
   within one of their own ± of 1.05.
7. "The Scatter of One Year, Estimated Three **Ways**" (the first draft's
   slide 52): ten years about their line 0.72 °C · 34 years about their
   line 0.64 °C · 34 years, differences of neighbours ÷ √2: 0.55 °C.
   Recall line, in P9's letters: "Independent uncertainties add in
   squares, σ² = σ₁² + σ₂²: a difference of two years scatters by
   √2 σ_i."
8. "χ² With and Without the **Slope**" (the first draft's Quick Check 54,
   as a slide with its numbers): ten years 9.74 → 8.00, a fall of 1.74 =
   1.32²; 34 years a fall of 24.
9. "Each Step Multiplies the Gap by **1 − 8η**".
10. "One Year per **Step**" (`LineDescent mode="one"`: stochastic gradient
    descent; 5000 steps end at (0.115, 7.55), S = 4.21). The right panel
    is logarithmic here, with the recall line of slide 53.
11. "The Likelihood of Ten **Years**" and "Maximum Likelihood Is Minimum
    **χ²**".
12. "Propagation with the **Derivative**": the nudge of an input, written
    with the stacked derivative (*numbers to compute*).
13. "One Value Typed **Wrong**": 2016 as 2.273 gives +3.2 ± 2.0 per
    decade.
14. "The Same Fit on the Summary Table's **Periods**": 1.49781 ± 0.00074,
    3.0 standard errors below 1.5; the table's periods of the four outer
    planets are tropical (4331 against 4332.589 days for Jupiter, 59 800
    against 60 189.018 for Neptune). A known answer found a fault in the
    data.
15. The 3Blue1Brown excerpt, with `credit` (*verify its terms*).

**Check Yourself** (`<MCQ>`, questions of at most three lines):

1. Values 2, 4 and 9: the μ with the smallest S. (5, the mean; S = 26.)
2. At a guess μ the derivative of S is +3.24: where the next step goes.
   (To a smaller μ.) (`<MCQ>` takes code spans only, so no dS/dμ.)
3. A step size above the limit: what the steps do. (Each overshoots
   further: they grow.)
4. A point 1.5 °C above the line with `σ_i` = 0.75 °C: what it adds to χ².
   (Pull 2: it adds 4.)
5. χ² is 8.0 at a slope of 1.05 and 9.0 at 0.25 and 1.85: the slope's ±.
   (0.80.)
6. A straight line of slope 2 on logarithmic axes: x × 10 gives. (y × 100.)

**Glossary** (`terms.json`, first defined in this week; "First on" is the
slide title):

| Term | First on |
|--|--|
| model, parameter | Four Yearly Means, 2021–2024 |
| miss (residual) | The Miss of Each Value; "residual" on The Misses of Two Trial Lines |
| minimum | Misses, Squares and S as the Guess Moves |
| secant, tangent, derivative | From the Secant to the Tangent |
| step size, gradient, gradient descent | The Update Rule |
| partial derivative | The Partial Derivatives of S |
| contour | The Map of S over a and b |
| least squares | The Least-Squares Line |
| toy (simulated sample) | The Check: the Slope, Its Start Year, Its ± |
| pull | A Miss Counted in Error Bars: the Pull |
| χ² | χ²: the Squared Pulls, Added |
| degrees of freedom | The Scatter of the Ten Years About the Line |
| polynomial, degree, overfitting | Overfitting: a Polynomial Through Every Point |
| power law | A Straight Line on Logarithmic Axes Is a Power Law |

`terms.json` gains secant, tangent, gradient (one parameter: the slope of
S; two: the partial derivatives together), contour, toy, polynomial and
degree. Defined again here in the list's words: mean, standard deviation,
standard error, error bar, z, rate, logarithmic axis, statistical and
systematic uncertainty, and the four words for variation of design 6.2
(spread: how far data lie from their mean, measured by s; width: σ of a
curve; scatter: the spread of repeats about what is expected, a count, a
point about a model; uncertainty: the ± of a result). "Error" stands only
in "error bar", "standard error", "systematic error" and "error message".
"h: a small nudge" enters `terms.json` and `notation.json` with this week
as its first main-path week.

## 6. The seminar: Seminar 10 · SciPy

New page `seminar_10.md`, `<!-- ~120 min -->`, shaped by
`docs/seminar-page-recipe.md` (model: `seminar_07.md`). Material to start
from: the parked `seminar_09_numpy.md`, sections 5–7, 9 and 11. One new
library: SciPy; NumPy, pandas and Matplotlib are already in `analysis`.
Nothing is handed out. Goal line: how fast Vilnius has warmed, with what
±, and whether the tool changes the answer. Minutes: 12 + 55 + 35 + 8 + 10
= 120.

### Part 1 · Set up (12 min)

1. A new, empty folder `fit-seminar`. The environment: the fixed Part 1
   block of `docs/seminar-page-recipe.md`, copied as it stands there, with
   SciPy as the week's library. The recipe is to settle one tested form
   (P7's single replacing `conda create … --yes` line, or the two-branch
   form), tested on Windows and macOS first; this brief does not choose.
   In either form the block holds: `-c conda-forge`, `python=3.14`, the
   week's library (`scipy`, with `numpy pandas matplotlib` where
   `analysis` is made), `conda activate analysis`, and `conda env export
   --from-history > environment.yml`. Then `python -c "import scipy;
   print(scipy.__version__)"`.

### Part 2 · Showcase (55 min)

Each example: complete code on the page, its real output, **Notice:**,
**Ask the room:**. Outputs marked **(c)** were computed on 17 Dec with
SciPy 1.18.1; all are recomputed when the page is built. Every ± is
printed with two significant digits.

2. **The yearly means of Vilnius and a line with `linregress`** (12 min).
   Idea: the lecture's number from the library. Outline: `pandas.read_csv`
   on NOAA's address; `TAVG` ÷ 10; days and mean per year; keep 350 days
   or more; `r = scipy.stats.linregress(x, y)` on 2015–2024, printing
   `r.slope`, `r.stderr` and `r.intercept` only; then a loop over the
   start years 1961, 1991, 2015. Output **(c)**: 134 years; slope 0.1052 °C
   per year, stderr 0.0797, intercept 7.559; +0.393 ± 0.057, +0.55 ± 0.11,
   +1.05 ± 0.80 °C per decade. Notice: 1883 has 59 days and a mean of
   −5.63 °C. The p-value that `linregress` also returns is not printed:
   the term is first defined in the week after.
3. **The two prompts, run live, against example 2** (10 min). Idea: the
   lecture's machine check, done by the room's own tools. Outline: the
   student's prompt of 4.1 in a new chat, its slope written on the board
   beside the output of example 2; then the specification; for each, the
   check log's three lines, "the prediction, the check, its number", as
   the room keeps them in `AI_USE.md`. Ask the room: which
   of the two answers do you trust, and what would you check first?
4. **A fit with error bars: `curve_fit`, the pulls, Δχ² = 1** (15 min).
   Idea: the ± of a parameter and what is left over. Before the code, the
   deck's slide "χ² of a Trial Line" (`FitLine`) is on the projector and
   the room proposes two lines; their χ² is set against the fit's 8.00.
   Outline: `def line(x, a, b)`; `scipy.optimize.curve_fit(line, x, y,
   sigma=..., absolute_sigma=True)`; the square roots of the diagonal of
   the returned table; two panels: points with the line, the pulls under
   them; then a loop that holds a at its best value plus one ±, refits b
   and prints χ². Output **(c)**: a = 0.105 ± 0.080, b = 7.56 ± 0.43;
   largest pull −1.58 (2021); χ² 8.00 → 9.00; with b held at 7.559: 11.45.
   Notice: slope and intercept move together (correlation −0.84).
5. **Gradient descent in eight lines against `minimize`** (8 min). Idea:
   the lecture's walk, then the library's. Outline: the two partial
   derivatives and the update in a loop from (0, 8) with η = 0.003;
   `scipy.optimize.minimize` on the same S. Output **(c)**: 291 steps
   until a is within 0.0005 and b within 0.005; `minimize`: 3 iterations,
   15 calls of S (depends on the SciPy version). Ask the room: what does
   the library use that the loop does not?
6. **Eight planets: a power law fitted directly and as a line on the
   logs** (10 min). Idea: which misses a fit counts: days, or ratios.
   Outline: the eight rows typed from the page (the per-planet values of
   1.2 B, their addresses named); `curve_fit` of `c * d**k` with `p0`; a
   line on `log10` with `linregress`; one figure on log–log axes. Output
   **(c)**: on the logs k = 1.49902 ± 0.00060; directly k = 1.4926 ±
   0.0034 (c = 0.211), the same from six starts between `p0 = (1e-6, 1)`
   and `(1000, 0.1)`; the direct fit's misses run from −2.4 days (Mercury)
   to +108 days (Uranus): it follows the outer planets. Notice: the
   summary table's periods give 1.49781 ± 0.00074 on the logs, three
   standard errors from 1.5; its outer periods are tropical. Ask the room:
   Kepler's law says 1.5; which of the two fits do you report, and why do
   they differ?
7. **Library card:** `scipy.stats.linregress` (slope, intercept, stderr);
   `scipy.optimize.curve_fit` (`sigma`, `absolute_sigma`, `p0`; the
   returned table and its diagonal); `scipy.optimize.minimize`.

### Part 3 · The problem (35 min: predict 5, solve 15, check 10, hand in 5)

8. **Do the periods of exoplanets grow as their distance to the power
   1.5?** Data fetched by the code: NASA Exoplanet Archive, table
   `pscomppars`, `https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=
   select+pl_name,hostname,pl_orbper,pl_orbsmax,st_mass,discoverymethod+
   from+pscomppars&format=csv` (478 kB; 6477 planets on 17 Dec 2026 **(c)**;
   *verify the terms and the table's DOI*). Period in days, distance in
   au, host mass in solar masses; a blank where a value is not known:
   period on 358 rows, distance on 499 **(c)**.
   - **Predict**, on paper: the slope on logarithmic axes; how many rows have both
     values; whether the ± will be larger or smaller than for eight
     planets.
   - **Solve**, in pairs, LLMs expected: a line on the logs with the ± of
     its slope; one figure with the pulls under it.
   - **Check the machine's work:** the rows used (5627 of 6477 **(c)**);
     one planet by hand; the slope against 1.5 in standard errors (1.4655
     ± 0.0021: 16 **(c)**); the same fit for hosts above 0.9 and below 1.1
     solar masses (1899 planets, 1.4942 ± 0.0028 **(c)**); the largest
     pull looked up at its source and not deleted (on 17 Dec: Gaia-14 AB
     b, 1344 days at 0.0336 au **(c)**); the result set against the
     prediction.
   - **Hand in** (the recipe's fixed block): the script (it fits both
     slopes and draws the figure with the pulls), `environment.yml`, one
     result line (both slopes with their ±), and the check log of three
     lines, "the prediction, the check, its number", kept in `AI_USE.md`
     as from Seminar 1 on.
   - Folded hints: the blanks; logs; the host's mass. Folded solution:
     with the distance divided by the cube root of the host's mass the
     slope is 1.4970 ± 0.0011 **(c)**.

### Part 4 · Show and discuss (8 min)

9. Three questions about the pairs' fits: which pairs got 1.47 and which
   1.49, and what differed; whether the smallest ± is the best answer;
   what an LLM's version left out.

### Part 4b · Your project (10 min)

10. One fit on the student's own data, begun in class and committed: the
    model, σ_i and where it comes from, the parameter with its ± (two
    significant digits), a figure with the misses, and the selection (the
    start year, the rows left out) written in the README. A student
    without data for a fit yet writes the same five lines for the fit they
    plan.

### Optional

11. **CO₂ at Mauna Loa: a line against a curve.** NOAA GML
    `https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv`, its
    terms as the `co2-mlo` entry of `datasets.json` words them (P4's
    quotation of the file's header) (40 comment lines; 67 full years 1959–2025 **(c)**). A line: 1.67 ppm per
    year, scatter 4.62 ppm, the misses above the line for 13 years, below
    for 40 of the next 41, above for the last 13 **(c)**: a pattern. A
    parabola: scatter 0.76 ppm **(c)**.
12. **1000 simulated decades** (the CERN practice of slide 37): draw ten
    values about the fitted line with a scatter of 0.724 °C, fit, repeat
    1000 times with a seeded generator; the scatter of the 1000 slopes
    against `linregress`'s stderr (0.81 against 0.80 °C per decade with
    `default_rng(2027)` **(c)**).

## 7. Timing, gates, facts to verify

### 7.1 Timing by the notes

| Block | Slides | Minutes |
|--|--|--|
| Front | 1–5 | 7.5 |
| One Number | 6–21 | 35.5 |
| A Line, CERN, machine check | 22–37 (24 cut) | 33.5 |
| The Uncertainty of the Slope | 38–50 | 30 |
| A Known Answer, answer, recap | 51–56 | 11 |
| **Main path** | **55** | **117.5** |

Timed by the course's one convention (shared brief): a demo slide 3 min
plus 1 per predicted press beyond three (none here has more than three);
a `FormulaSteps` slide 2 to 3; the room 5 to 8, stated (the rope: 5);
clips counted (none). Inside it: 10 demo slides of 9 components (30 min),
the room 5, the machine check 6 (slide 36 at minutes 70.5–74, the check
slide 37 at 74–76.5, 41 min before the end), CERN 2, 4 quick checks 4, 2
recall slides 4.5 and recall lines, no clip, no live slide. 55 slides,
inside the design's 50 to 62. The band for `"timing": "notes"` is
105–145; the course aims at 110 to 118. With the skip list: about 113.5.
Part 3 starts at minute 76.5 and has 13 slides (the first draft: 17
slides from minute 70, with the machine check, the three estimates of σ_i
and the parameter test inside it). The last new idea of Part 3
(overfitting) ends at minute 106.5; Part 4 is one data slide, one demo,
one formula slide, the answer and the recap.

What changed from the 122.5 of the version before: slide 24 cut (−2, its
number a recall line on 25, +0.5); the demos at 3 min each (9, 20, 31,
46, 48, 53 down; 32 and 50 up: −3.5 in all); slide 5 to 2 (+0.5); slide
28, a `FormulaSteps` slide, to 3 (−0.5). The first draft's 118 min
assumed 3 min for every demo, 5 min for the two rounds of the rope and 3
min for the partial derivatives; the review put a real run of it at
125–130 min. The convention now asks the same of every deck; the presses
it does not count (the η = 0.01 run, the linear "best line") are the skip
list.

### 7.2 Gates

`pnpm qa --only 10-fitting-by-gradient-descent` (overflow, fidelity, the
style checker failing, including its checks of style guide section 5:
the fraction bar in defining steps, ÷ in running arithmetic, no "/"
outside code and paths, no space before %, the thin space from five
digits); `pnpm timing:check`; `node scripts/slide-words.mjs
10-fitting-by-gradient-descent --max 25`; `check-demos.mjs`; `mkdocs build
--strict` without `-q`; the seminar's code run in the `seminars`
environment; screenshots read as contact sheets; every demo slide looked
at in each state of its `**Do:**` line; heavy renders under `flock
/tmp/slidev-stage-shots.lock`.

Read by hand before the deck is handed back, because no gate checks them:
the word "slope" in every title, caption and note from slide 27 on
(decision 7); bare σ anywhere (decision 1); a fitted value without its hat
from slide 33 on; a ± with one significant digit; a note that names
another lecture outside slides 3 and 55, or any week number, "last week"
or "next week"; "error" outside "error bar", "standard error",
"systematic error" and "error message"; "spread", "width", "scatter" and
"uncertainty" in the senses of design 6.2; every `# ` title against the
test of the skill `writing-lecture-slides`.

House rules restated: no library call on a slide, and Python only on the
machine-check slides 36–37 (style guide, "Mathematics"; CLAUDE.md's
Lectures paragraph amended in the same commit); no question-first slide; no slogan; no other
lecture named in visible text; U+2212; every figure vector; a deck never
sends the room to a file; the lecture page's slide numbers recounted when
a slide is added.

### 7.3 Facts to verify or compute at build

1. NOAA's record `gov.noaa.ncdc:C00861` on the day, for the common
   licence row of `ghcn-vilnius`: that "Use Constraints" and "Fees" still
   read as quoted in 1.2 A and that it still has no WMO Resolution 40
   sentence; the size (6 119 696 bytes on 17 Dec; the file grows).
2. The station file at build: its checksum against the one above; every
   number of 1.3 printed again by `p10_data.py` from the three-decimal
   means, each ± with two significant digits.
3. The planets: the eight per-planet pages on the day (addresses, "Last
   Updated" lines, the sixteen values of 1.2 B, the pages' terms); the
   slope 1.49902 ± 0.00060. Saturn's page gives a sidereal period of
   10 755.699 days; other tables give 10 759.22 (*from memory; verify*):
   the deck prints the page's value, and with 10 759.22 the slope is
   1.49904 ± 0.00058 **(c)**. The summary table's periods of the outer
   planets against the pages' tropical periods, for For the Curious 14.
4. Box's sentence and its source (1979).
5. Minuit: the reference (James and Roos, 1975), "written at CERN", both
   addresses on the day, the Δ = 1 wording, MIGRAD's 32 calls on the
   installed iminuit.
6. The machine check: a real run on the day; the expectation of 4.1 is not
   shown as a transcript; the fourth row of the Answer slide filled from
   that run.
7. `DescentValley` in °C per year: the box and the three starts of 1.3;
   `LineDescent`'s numbers reprinted by the component.
8. SciPy's call counts on the installed version; the direct power-law fit
   of seminar example 6 (1.4926 ± 0.0034 with SciPy 1.18.1).
9. The Exoplanet Archive: counts on the day (the table grows), its terms
   and DOI; whether Gaia-14 AB b is still the largest pull.
10. Mauna Loa: the numbers on the day (the file grows by a row a month).
11. The 3Blue1Brown excerpt's terms, if it stays in For the Curious.
12. For the build design, before `check-style.mjs` is extended: (a)
    whether "P10: 9" in 6.1, row 7, counts components (this brief: 9) or
    `class: demo` slides (this brief: 10); if slides, `LineDescent` (32)
    becomes a second view inside the frame of slide 31 and the count is 9
    (31 then about 4 min with the second view; the deck 115.5 min);
    (b) the design's and the plan's opening numbers "+0.39 ± 0.06" and the
    planets' "1.4997" follow this brief's +0.393 ± 0.057 and 1.49902 ±
    0.00060; (c) the design's "0.64 °C … 0.55 °C, checked" of Part 3 is in
    For the Curious here; (d) the `NN` key of the glossary source.
13. The propagation slide of For the Curious: its numbers.
14. The two shifts of slide 49: `p10_data.py` prints the yearly `TAVG` −
    (`TMAX` + `TMIN`) ÷ 2 for 1984–1997 and the step, and 2024 filled with
    the 1991–2020 daily means; the 1994 test's limits (1.3) stay in the
    note and the lecture notes.
15. The toy study: the seed and the three numbers of 1.3 (+1.04, 0.81,
    629) printed again; they change with the generator.
16. The time of the rope with a real room: 5 min holds only if round 1 is
    stopped after four calls.

## 8. Critic notes

The review of 17 December raised 22 issues. All are taken into sections
1–7. Where the brief does something other than the proposed fix:

- **Issue 1 (planets).** The per-planet pages were opened: the summary
  table's outer periods are tropical, as the review said. Saturn's
  sidereal period on its page is 10 755.699 days, not the 10 759.2
  recalled in the review; the fit still gives 1.49902 ± 0.00060. The data
  set is now the eight per-planet pages (semimajor axis and sidereal
  period), and the summary table's miss of 3.0 standard errors is kept as a slide of For the
  Curious, with its cause.
- **Issue 5 (machine check).** Option (a) is taken. At minute 73 the ± is
  not built yet, so the CERN line reads "before a fit's number is
  trusted" in place of "to check its ±"; the toy study's number sits on
  slide 47, where the ± exists.
- **Issue 6 (slide 15).** With the two added lines the bridge slide has
  four `FormulaSteps` lines, one over the design's three. Two of the four
  are this deck's numbers (32.38 − 4 μ̂ = 0; 32.38 ÷ 4), the rung the
  ladder asks for, so the slide stays on the main path.
- **Issue 10 (decimals).** Printing three decimals alone does not close
  the gap: from the three printed decimals Σd·x is 10.149, from six
  10.144. The deck therefore computes from the printed values, and the
  JSON holds nothing finer (decision 2). The reported results do not
  change at their printed digits.
- **Issue 14 (timing).** Quick Check 36 is not dropped: without it the
  deck has three quick checks, under the checker's 4–6, and Part 2 has
  none. It stays as slide 34 with the new question of issue 15. Slides 52
  and 54 leave the main path, and 8, 9, 10 and 12 become one figure slide
  and one `MissSquares` slide. The honest total was 122.5 min, not 118;
  with the skip list 117. (Superseded by coherence fix 8: 117.5 min.) Whether "nine" counts components or slides
  cannot be settled in this file (7.3, item 12).
- **Issue 16 (descent on the planets).** The descent runs on the slope
  alone, the line turning about the mean point of the logs: one parameter,
  as in Part 1, so no second step size has to be explained in the last
  ten minutes.
- **Issue 18 (the 1994 change).** The proposed test was run and shows a
  step of 0.25 °C on the day. It cannot say which side moved: `TMAX` and
  `TMIN` change their source on the same day. Slide 49 gives the step and
  the slopes with it taken out as the size of the effect; the limits are
  in the note and the lecture notes.
- **Issue 20 (Business School block).** The first option is taken: the
  block reads the ± from slide 47's check card and `PolyDegree` by S and
  the forecast; 41–44 and 46 are left out.
- **Issue 21 (p-value).** The p-value is not printed, rather than
  explained in a Notice line: its ladder is in the week after.

### Coherence fixes (17 December 2026)

The eleven cross-course fixes, as applied to this brief:

1. **Division.** Defining steps stacked: the yearly mean (5) and μ̂ (15)
   now take the fraction bar, as s, z, χ², σ_i and the derivatives
   already did; ÷ stays in captions, cards, tables, quick checks and
   notes; "/" is gone from every slide text (the caption of 14, the
   table head of 18, Check Yourself 2, the `LogAxes` update) and from
   1.3's one running line. `FormulaSteps` takes the course's one subset
   (section 2, 3.2). Open: the stated subset (`\div`, `\frac`,
   `\times`, `\approx`, `\leftarrow`, `|`, `e^{}`, `%`) names operators
   only; this deck's steps also need `\sum`, `\sqrt`, `\partial`,
   `\hat`, `\chi`, `\text` and sub- and superscripts. Whether the subset
   is of operators alone, with symbols coming from `notation.json`, is for
   the style guide to say.
2. **% and thousands.** "68%", "0.26%" and the rest closed up; four-digit
   numbers closed; the planets' period column takes the thin space in
   every row (4 332.589), on 1.2 B and slide 52.
3. **a and b.** They were already the line's here; nothing changes on a
   slide. For the Curious 7 recalls adding in squares in P9's letters,
   σ² = σ₁² + σ₂².
4. **Data cards.** 1.2 A is the `ghcn-vilnius` entry: common rows (maker,
   address, licence, size, mark) and this deck's `columns_used` and
   `row_verbatim`. Size 6.1 MB (the 5.8 was MiB); licence as P7 quotes
   NOAA's record plus P1's "no licence named; not CC0"; the WMO
   Resolution 40 line removed (1.2 A, 7.3 item 1). The optional CO₂
   example of the seminar takes the `co2-mlo` entry's terms.
5. **Notation.** h is this deck's: a symbol card on slide 11, counted in
   the budget (eleven), dropped from the "Uses" line and from the list of
   symbols used from other lectures. μ: slide 7's caption says "centre";
   the Uses line gives the merged wording. No "<" or "≤" on a slide. i,
   π, k, f: no change needed (k off the slides; f is the line).
6. **Hand-ons.** Nothing of P10's hand-ons changed: each has a receiver
   (P11, P12, P14).
7. **Seminar.** Part 1 copies the recipe's fixed block (`python=3.14`,
   SciPy, `conda activate analysis`, the export), the form left to the
   recipe's test; the hand-in is the fixed block, the check log of three
   lines in `AI_USE.md`; example 3 uses the same wording. The "two
   sentences" of the old hand-in are dropped.
8. **Timing.** Re-timed on the one convention: 117.5 min, 55 slides
   (7.1). Slide 24 cut for good, its number a recall line on 25; the
   "one year out" presses of 48 and the degrees 2 to 8 of 50 cut for
   good. Slide numbers 25–56 kept in this brief, renumbered at build.
   The machine check: slide 36 at minutes 70.5–74, the check (`part=
   "check"`) on 37 at 74–76.5. Open: slide 37's table carries the
   start-year slopes with their ± (+0.55 ± 0.11, +0.393 ± 0.057), which
   Part 3 builds only at slides 46–48; "the check where the checking
   numbers exist" would put slide 37 after 48 (minutes 98–100.5, 17 min
   before the end). Left for the design to rule, since the fix does not
   name P10.
9. **Links in words.** The lecture page's lines name lectures by title as
   links with the notion in brackets; the `**Say:**` line of slide 3 no
   longer says "the first week" or "the visualisation week"; 1.5 and 7.2
   forbid week numbers and "last week" / "next week" in notes.
10. **Words for variation.** Slide 39 says "Spread" for s; "the
    thermometer's error" is now "the thermometer's own uncertainty"
    (slide 40, decision 1, lecture notes); iminuit's "error" is "±" in
    4.2; the recall line of 53 reads "each mark is ten times the one
    below"; "log axes" is "logarithmic axes" in the ladder table. The
    four words are in section 2 and the glossary section.
11. **Python on a slide.** Only on the machine-check slides; stated in
    section 2 and 7.2 with a pointer to the style guide's "Mathematics".

### Content review (22 December 2026)

The deck has 82 slides, 62 on the main path with the Recap, 132 min, still
10 demos. Slide numbers in sections 2 to 7 are those of the first build;
the deck and `lecture_10.md` carry the present ones. Every new number is in
`p10.json`.

| Slide now | What changed |
|--|--|
| 9 | `MissSquares` compares the sum of the sizes (3.18 for every μ from 7.55 to 8.46) with S |
| 16 (new) | S(μ) = S(μ̂) + N (μ − μ̂)², checked at three guesses; its algebra on 68, in place of "σ_a in Closed Form" |
| 28 (new), 29 | one squared miss when a moves, by a nudge; then the ten products and both partial derivatives |
| 38 | fourth check: the misses, scattered or in runs (longest run 3, 5, 7, 12 years) |
| 44 (new), 48 (new) | χ²(μ) and χ²(a) from S: one standard error away adds 1, derived |
| 50 | 65% and 95% from Student's t; ten years do not establish the trend |
| 51 | `StartYear` from 1881, with the pulls and the longest run |
| 52 (new) | the misses of the 1881–2024 line, in order |
| 53 (new) | the fall of χ² when a slope or c x² is added: more than 3.84 to keep a term; replaces "χ² With and Without the Slope". By this rule the bend stays from 1961 (5.21) and from 1881 (23.2), not from 1991 (3.29) |
| 54 | neighbouring years alike: ± from 1961 up to 1.3 times larger |
| 55 | `PolyDegree` compares with 2014, a measured year outside the fit, and with each year left out |
| 59, 60 | the planets' misses in % under the settled fit |
| 61 | z of 1881–2024 is 2.6 (0.0536 ÷ 0.0205), not 2.7; the windows from 1961 and from 1881 are marked: a bend stays |
