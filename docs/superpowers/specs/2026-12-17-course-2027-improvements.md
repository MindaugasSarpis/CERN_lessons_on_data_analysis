# Course 2027: proposed improvements

Date: 17 December 2026. Branch `ff2027`. Proposals only: no deck, page,
component or script is changed by this file.

The owner, 17 December 2026: "Suggest possible improvements to content,
visuals, style, some wow-factor elements as well."

Inputs: the curriculum plan (`2026-12-13-curriculum-2027-design.md`,
version 4, "the plan"), the build design of the same day
(`2026-12-17-course-2027-build-design.md`, "the build design"),
`docs/style-guide.md`, `docs/delivery-log.md`, the 2026 decks and the 31
components. About 80 ideas were written through five lenses (content,
visuals, style, wow, CERN), scored by critics, and their sources opened on
17 December 2026. This file keeps the ideas that survived, merges the
duplicates and changes or drops what a source check contradicted
(section 9).

How to read it:

- An id names an idea: **C** content, **V** interactive visual, **S**
  style, **W** wow moment, **K** CERN showpiece. Section 7 places the ids
  on the weeks.
- "vs build" says what the idea is against the build design: **new**,
  **extends** `Name` (the build design has that component or slide; only
  the difference is proposed), or **changes** (it reverses a decision
  there).
- Marks on numbers: **(recomputed)** = worked out again in this session on
  17 Dec 2026; **(source)** = read on the cited page on 17 Dec 2026;
  *verify* = not confirmed, to be read or computed when the deck is built.
- Effort: hours, a day, days (about three), a week+.

Every idea keeps the course's rules: figures vector, the site static, each
deck self-contained, at most 25 words of prose on a slide, about 115 min a
lecture, nothing a student downloads.

## 1. The ten best ideas

1. Put each deck's hardest derivation between minute 35 and 75 and close on
   a real case with its numbers, checked by a warning of the timing report
   (C1).
2. Give each thing one colour in every figure, demo, 3D scene and formula:
   data, model, background, signal, uncertainty; a failure in red, not
   amber (S1, S2).
3. Link a term of a formula to its mark in the figure: a click lights
   *σ* in χ² and the error bars together (S3).
4. Give every phone its own spectrum with no signal in it: about 64 % of
   the room finds an excess above 2σ, then the 750 GeV numbers of 2015
   follow from 1 − (1 − p)^N (V1, C4).
5. Keep the D⁰ peak under a cover until the room has fixed the background
   and the window; then open it (V2).
6. Let P3's pipe end on an event: the busiest day of the NASA log, 13 July
   1995 with 134 203 requests, is the day STS-70 was launched, at 09:41:55
   (C2).
7. Follow one value through every layer of the machine in P2 and one
   collision from 30 MHz to a CSV row in P13, under the same strip (C5,
   C6).
8. Put a real case where each expression appears: the Patriot clock (0.34 s
   after 100 h), the O-ring flights, 2.0 × 10⁹ comparisons in a loading
   screen, Jupiter weighed at 1.90 × 10²⁷ kg, the tides in LEP's beam
   energy, the neutron lifetime 4.0 standard deviations apart (C3, C7–C9,
   C12, K1).
9. Let the room make the data: a die each for a decay curve, 48 students
   as the bytes of "Ačiū", cards sorted with the comparisons counted, a
   timed sum placed on Amdahl's curve (W4, W5, W8, W10).
10. Draw Minuit's path on the same valley as gradient descent, with the
    two counts of function calls side by side (K2).

## 2. Content improvements (ranked)

| # | Week | Idea | On the slides | vs build | Effort |
|--|--|--|--|--|--|
| C1 | all | **The steepest step in the middle third, a real case in the last fifteen minutes** | A rule for style-guide section 2: by the notes' `(~N min)`, the slide group marked `hard: true` lies between minute 35 and 75; no new formula after minute 95; the last part before the answer is a real case with its numbers. `scripts/timing-report.mjs` prints the start and end minute of the hard block and the minute of the last slide whose note introduces a formula; a warning, not a gate. The closing case of each week is in section 7. Reason: the delivery log of 13 Oct, 1 Dec and 8 Dec 2026 (the end of each lecture was the hardest and was skipped) | extends 6.1 ("the last part is the lightest") with a marker, a printed check and a named case per week | hours |
| C2 | P3 | **The busiest hour of the log is a shuttle launch** | The pipe grown one stage per click, each with its last lines of output: by day, 13 July 1995 has 134 203 requests (next: 6 July, 100 960); by hour, 13 July 09:00–09:59 (offset −0400) has 14 926 against a median hour of 2 434; in that hour `/shuttle/countdown/liftoff.html` was fetched 1 040 times (all counted by the idea's author on 17 Dec 2026; the P3 data script recounts). Next slide: Discovery, STS-70, lifted off at 09:41:55 EDT that day (source). One vector figure: requests per hour, July 1995, 13 July marked. The malformed line (a "day" called `alyssa`) and the −0400 offset are the machine check's handles, on the same output. No hosts on a slide (the archive asks for general traffic patterns only) | answers the build design's opening number ("the busiest hour, *to compute*"); the August gap of 37 h 44 min (Hurricane Erin, source) stays the seminar's problem | hours |
| C3 | P2 | **0.1 in binary carried by the Patriot clock; a fixed width by Ariane 501** | At the float slides: 0.1 has no finite binary form (float64 keeps `0x3FB999999999999A`; float32 `3DCCCCCD`, recomputed). Patriot battery, Dhahran, 25 Feb 1991: time counted in tenths of a second, 0.1 held in a 24-bit register, error 9.5 × 10⁻⁸ s per tick; `FormulaSteps`: 100 h = 3 600 000 ticks → 0.34 s (recomputed) → the range-gate shift of GAO's table (687 m, *verify* in the scanned appendix); the Scud was not tracked; 28 soldiers were killed. One SVG: clock error against hours of uptime, 0 to 100 h, GAO's points on the line. At "Integers of Fixed Width": Ariane 501, 4 June 1996, a 64-bit float converted to a 16-bit signed integer (limit 32 767), about 37 s after ignition (*verify* in the Inquiry Board report), one slide | new; in P2 and not P1, because the build design teaches floats and fixed widths in P2 | a day |
| C4 | P11 | **Local to global significance, derived** | Four slides. (1) 1 − 0.95²⁰ = 0.64 restated as 1 − (1 − p)^N. (2) December 2015: ATLAS 3.9σ local (p = 4.8 × 10⁻⁵), 2.1σ global (p = 0.018), so N ≈ 375 effective places (recomputed); CMS 3.4σ and 1.6σ, N ≈ 170 (recomputed); the four significances read in the two abstracts (source). The note: N is an effective count over mass and width, not a number of bins. (3) V1. (4) The 2016 data: no excess (ATLAS briefing, source); one static spectrum from HEPData `ins1609773`, Table 9 (37 fb⁻¹) | extends the build design's "750 GeV (local and global significances, *verify*)": the numbers are now verified and joined by one formula | with V1 |
| C5 | P2 | **One value followed through every layer** | The deck's opening value, the first row's mass 1880.649 MeV/c², on every slide of the "inside a computer" path, under a strip `LayerPath` (V16) with the current layer lit: as text 8 bytes `31 38 38 30 2E 36 34 39`; as float32 `44EB14C5` = 1880.6490478515625 (recomputed); eight or four cells of memory, one capacitor per bit (the Branch Education DRAM clip); loaded into a register; written back to disk as the same eight characters. The adder keeps its own integers (7 + 1) | new strip. The idea was written for the Vilnius reading 21.5 °C (integer 215 tenths, which a signed byte cannot hold, so int16); that variant needs the Vilnius file introduced again in P2 | days |
| C6 | P13 | **One LHCb collision followed from the detector to the CSV** | Each stage one slide with its rate and the reduction from the stage before, under the same strip with other labels: 30 MHz read out with no hardware trigger → the event-builder servers → first level on GPUs (Allen, about 500 cards, to about 1 MHz) → disk buffer, alignment and calibration → second level on CPUs (Amdahl here) → storage → tape and the WLCG tiers → open data → `D0_KPi.csv`, 91 583 rows, 3.9 MB. Every rate with its paper; the lecturer checks them against current running. Correct reference: the CPU and GPU comparison is Comput. Softw. Big Sci. 6, 1 (2022), not "5, 13 (2021)" | extends P13 (the opening's note asks exactly this) and `RateFunnel` (V22) | days |
| C7 | P10 | **The intercept of a fit as a measurement: Jupiter weighed from four moons** | After the planets' line of slope 1.5: Io, Europa, Ganymede and Callisto (421 800, 671 100, 1 070 400, 1 882 700 km; 1.769, 3.551, 7.155, 16.689 d; NASA fact sheet, source) on the same log axes: a parallel line. Then T² = 4π² a³ / (G M) with Io's numbers in SI (a = 4.218 × 10⁸ m, T = 152 854 s) → M = 1.90 × 10²⁷ kg; the four moons give 1.900, 1.899, 1.898, 1.898 (recomputed); the Sun is 1047 times heavier, read from the distance between the lines. Static figure and `FormulaSteps` | new; the lecture's "known answer" part gains about 4 min. The exoplanets stay the seminar's problem | a day |
| C8 | P7 | **The O-ring flights, some rows left out and all rows in** | One slide, two panels from the 23 flights before 28 January 1986 (Rdatasets `DAAG/orings`, source: 23 rows, 53–81 °F): left, only the 7 flights with damage (53, 57, 58, 63, 70, 70, 75 °F); right, all 23, with the launch-morning temperature as a vertical line and its source named (one value, 31 °F air or 36 °F, *verify*). °C on the main axis, °F on a second one. The figure says which column it plots (row 18 has Blowby 2 and Total 1). The note: the rows a figure leaves out are a choice of the same kind as where an axis starts; Tufte's account of the engineers is disputed (Robison et al. 2002; the page answered 403, to read by hand), so the slide claims only what the two panels show | new pair for "Misleading and honest" (the build design asks for two or three more) | a day |
| C9 | P6 | **A quadratic loop found by measuring** | After the counts for N, N log₂ N and N²: a two-row table. 63 000 items, each checked against a list of the earlier ones: 1 984 531 500 comparisons (the author's own count, source); in a hash table: 63 000. Load time on the author's machine about 6 min before, 1 min 50 s after (source), February 2021. The publisher's confirmation and fix (March 2021): *verify* in the press article. Then the week's machine check (membership in a list inside a loop) | new; one point more on `CostCurves`. Label which count is meant: N² = 1.77 × 10¹⁰, pairs N(N − 1)/2 = 8.85 × 10⁹ (recomputed) | hours |
| C10 | P12 | **Same script, two operating systems, two results** | Opening, two slides: six NMR output file names in the two orders `glob` returned; the script paired files by position; the same inputs gave different chemical shifts; the fix is `sorted(glob(...))` (Bhandari Neupane et al., Org. Lett. 21 (2019) 8449; the open author manuscript says the protocol was "cited over 130 times in the last five years", source). The "150 to 160 studies" of the first draft is not in the paper and is dropped. Closing case: K11 | new | a day |
| C11 | P9 | **1/√N read off Rutherford and Geiger's run, numbers first** | (1) The table (57, 203, 383, 525, 532, 408, 273, 139, 45, 27, 10, 4, 0, 1, 1: 2608 intervals, 10 097 particles, recomputed) against Poisson's prediction. (2) The whole run as one count: 10 097 ± 100, 1.0 %; the rate 0.516 ± 0.005 per s over 19 560 s (recomputed). (3) "A run a quarter as long": √2524 ≈ 50, 2.0 %; the order of the intervals is not published, so no sub-run is shown. (4) Times an efficiency with its own ±: relative uncertainties added in squares, with numbers | extends "Counts" in P9; no new component | hours |
| C12 | P9 | **"Comparing two numbers" on two open disagreements** | The neutron lifetime: bottles 878.4 ± 0.5 s (PDG average) against the beam 887.7 ± 1.2 ± 1.9 s (Yue et al. 2013): 9.3 s, 4.0 standard deviations (recomputed; the stat/sys split *verify* in the paper). One table line for the W mass: CDF 80 433.5 ± 9.4 MeV against CMS 80 360.2 ± 9.9 MeV, 5.4; ATLAS 80 366.5 ± 15.9 MeV, 0.3 from CMS (recomputed). A static figure of the published neutron values against year (PDG listing) | extends "comparing two numbers"; the closing case of P9 | a day |
| C13 | P8 | **The base-rate table rerun with the LHC's numbers** | The same two-by-two form as the rapid test (265 / 663 = 0.40). At 13 TeV: Higgs production about 55.6 pb, inelastic pp 78.1 ± 2.9 mb, so one collision in 1.4 billion (7.1 × 10⁻¹⁰, recomputed). A selection that keeps every Higgs and one ordinary collision in a million, labelled "assumed": P(Higgs \| selected) = 0.07 % (recomputed). Both cross-sections reread when built | new; one slide | hours |
| C14 | P10 | **The start year as a curve, with a published case** | With V4. Then a two-row table from IPCC AR5 WG1 SPM (2013): 1998–2012, 0.05 [−0.05 to 0.15] °C per decade; 1951–2012, 0.12 [0.08 to 0.14]; the report's sentence that trends from short records are very sensitive to the start and end dates (*verify* the wording in the PDF, which opens). The slide quotes the IPCC figures and nothing else | extends `StartYear` | with V4 |
| C15 | P5 | **A commit id is a checksum** | `echo hello \| git hash-object --stdin` → `ce013625030ba8dba906f756967f9e9ca394464a` on every machine; the empty file → `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (both recomputed as SHA-1 of `blob <size>\0` + content). Optional closing slide on review: what the history keeps (who wrote a line, who reviewed it, when), shown as `git log` metadata of OpenSSL's heartbeat fix (commit `96db902`, "Add heartbeat extension bounds check.", source), not as C code | extends "a commit id as a checksum of its content (recall)" | hours |
| C16 | P4 | **The file's own provenance note** | The data card says it: after the eruption of late November 2022, the values from December 2022 to 4 July 2023 come from Maunakea, about 21 miles north (the file's header, source); the figure marks those months. Interpolated months carry a negative `sdev` | extends the P4 data card; the order "each construct when the task needs it" is already the build design's part 2 | hours |
| C17 | P14 | **The threshold chosen by significance** | s/√b beside the accuracy on `ThresholdCounts`, introduced on the slide before as "signal over the size of the background's fluctuation"; the two best thresholds marked. The 2014 challenge's own measure (AMS, with its +10 term) goes into the note with its source | extends `ThresholdCounts` | with V14 |
| C18 | P1, P14 | **Shannon's two papers** | P1, one slide: the word "bit" in print in 1948; one of the 32 Lithuanian letters, all equally likely: log₂ 32 = 5 bits; UTF-8 stores `a` in 8 bits and `ą` in 16. P14: the letter-guessing game of the 1951 paper with the room (V26), beside Shannon's printed guess counts. **No source was checked for this idea**: read both papers before building | new | a day to days |
| C19 | P11 | **Three results checked by more data** | A three-row table, then one slide each. LHCb pentaquarks: 2015, P_c(4450) at 12σ; 2019, nine times more decays, a narrow P_c(4312) at 7.3σ and the 4450 structure resolved in two (numbers *verify* in the two PRLs; the lecturer confirms the sample sizes). The 750 GeV excess: one line pointing to C4 in the same deck. OPERA: K7. Under the table: a significance counts only the uncertainties that were listed | new. Reworked: HEPData holds the 2019 spectrum (`ins1728691`) and not the 2015 one, so the 2015 spectrum comes from LHCb's public figure (the paper is CC BY 3.0) or is left out | days |
| C20 | P1 | **Two experiments, two numbers (2012)** | A two-row table at "ATLAS and CMS as two independent experiments": 126.0 ± 0.4 ± 0.4 GeV and 125.3 ± 0.4 ± 0.5 GeV (*verify* in the two papers); the difference 0.7 GeV against 0.86 GeV, 0.8 of its uncertainty (recomputed) | new table. Reworked: neither 2012 paper has a HEPData record and the ATLAS paper is CC BY-NC-ND, so the planned redraw of a diphoton spectrum is dropped | hours |
| C21 | P3 | **A second sum catches a swap** | After "a checksum by hand" (sum of bytes mod 256): `7.2\n` and `2.7\n` have the same sum, 162; the running sum of sums differs, 472 against 462; Adler-32 = `0x01D800A2` against `0x01CE00A2` (recomputed with `zlib.adler32`). One line ties it to the `adler32:` value on a CERN Open Data record. The modulus 65521 goes into the note (RFC 1950, section 2.2) | extends the checksum slides | hours |

## 3. Interactive visuals (ranked)

Every demo below uses the build design's kit (`DemoFrame`, `DemoSlider`,
`DemoButtons`, `DemoReadout`, `useDemoSync`), takes its data by a `src`
prop from a JSON written by the week's data script, and is drawn in SVG.

**V1 · `BumpHunt`, a different spectrum on every phone** (P11; a form of it
in P8). Extends the build design's `BumpHunt`.
- Shows: a falling background-only histogram of 45 bins with √n bars, the
  largest upward excess ringed.
- Controls: "new data" (seeded, synced); a tally over the presses. New: a
  phone that opens the slide from an SVG QR code is outside the sync
  channel (a `BroadcastChannel` reaches only windows of one browser,
  checked in `PairSum.vue`) and seeds itself with
  `crypto.getRandomValues`, so each phone has its own spectrum.
- Prints: the largest local significance; how often some bin passes 2σ and
  3σ, beside the expected shares 0.64 and 0.059 for 45 bins (recomputed;
  the component's own 10 000 seeded draws give the number to print, since
  the Gaussian formula is approximate for Poisson counts). In a room of
  60: about 39 phones above 2σ, 3 or 4 above 3σ.
- P8 form: `TwentyLooks` with k set to the number of people present.
- Effort: a day on top of the planned component.

**V2 · `BlindBox`, the window opened last** (P11). Extends `BlindWindow`,
raised to priority 1.
- Shows: the D⁰ mass histogram with the signal window under a grey box.
- Controls: step 1, a line through the sidebands by two handles or "fit";
  step 2, the window's width by a slider, then "lock"; step 3, "open";
  step 4, "move the window after looking". Reset covers it again.
- Prints: the background expected under the box with its ±; after opening,
  counted, yield = counted − expected with its ±, the significance, pulls
  under the histogram; in step 4 the yield changing with the window. A
  line records the order: "window locked before opening".
- Numbers of the opening state from the build design's window (1841–1889
  MeV/c²: 55 112 seen, 33 377 expected). Two other windows are in use
  (1840–1890: 56 577 in the window, recomputed; the 2026 JSON's 1846–1884);
  the 2027 data script keeps one.
- Effort: days. The build design's sealed envelope becomes the paper form
  of the same steps.

**V3 · Formula terms linked to figure marks** (all weeks). See S3.

**V4 · `StartYear` with the curve of all start years** (P10). Extends
`StartYear`.
- New: a lower panel, slope ± against start year as a band from 1881 to
  2015, the current start marked; χ² per degree of freedom in the readout.
- Prints: +0.39 ± 0.06 (1961), +0.55 ± 0.11 (1991), +1.05 ± 0.80 °C per
  decade (2015), as checked in the build design. Years with fewer than 350
  days are left out by the stated rule (`TAVG` is missing for 1916, 1917
  and 1944; the record ends on 24 Aug 2025; source).
- Beside it: the recorded LLM sentence with its date. Effort: a day.

**V5 · One valley for three uses** (P10, P14). Extends `DescentValley`.
- New: `points` and `model` as props, so the Vilnius fit, `PeakValley` and
  one neuron share the code; a click on the top view sets the start (the
  room names a corner); two paths at once, η and 2η, in two role colours,
  with S per step in a small log plot; a path that leaves the box stops at
  the edge with its S printed; a second button draws Minuit's path (K2).
- P14: the logistic loss of one neuron over a weight and its bias on a
  small sample of record 328, introduced on its own slide.
- Effort: days. The scenes stay the deck's own, so no toolkit release.

**V6 · `BaseRateSquare`** (P8). Extends `NaturalFrequencies`.
- New: a button that widens the infected strip twentyfold (at 0.5 % it is
  a hairline); presets 0.5 % and 5 %; 265 and 398 printed in the colours
  of their areas.
- Prints: 265, 235, 398, 99 102; 265 / 663 = 0.40; at 5 %, 2650 / 3030 =
  0.87 (recomputed). Effort: hours on top.

**V7 · `SimpsonMosaic`** (P8). Extends `SimpsonSplit`.
- New: a slider that moves women's applications from departments C–F to
  A–B with every department's rate fixed; the pooled 30.4 % rises past the
  men's 44.5 %.
- Prints: 1198 / 2691 = 44.5 %, 557 / 1835 = 30.4 % (recomputed), the six
  pairs of rates (24 counts of `UCBAdmissions`, total 4526, source).
  Effort: hours on top.

**V8 · `PoissonCounts` with a time line, and `RoomDecay`** (P9). Extends
`PoissonCounts`; `RoomDecay` is new.
- `PoissonCounts`, new: a time line in 7.5 s intervals with seeded ticks
  at 3.87 per interval, each interval's count dropping into the histogram;
  a slider joins k intervals. Prints: mean 3.87 k, spread √(3.87 k), the
  relative spread: 51 % for k = 1, 10 % for k = 26 (recomputed).
- `RoomDecay`: a number field per round for the people still standing (W4);
  points with √n bars, the expected curve N₀(5/6)^k; a switch to a log
  axis; a seeded "roll for 60" button, labelled as a simulation. Prints:
  the fitted slope beside ln(6/5), the half-life 3.8 rounds (recomputed).
- Effort: a day in all.

**V9 · `GitPlaces` and `CommitGraph` with scenarios and real ids** (P5).
Extends both.
- New: a `scenario` prop (alone, pair, fork); in "pair" two rows of
  columns, the second push refused, pull, merge, a conflict; ids taken
  from a scripted run in a throwaway repository with fixed author and
  dates at build time, so an amended commit shows a new id.
- Prints: the typed command and the `git status --short` line of each
  state. A snapshot of ROOT's newest commit (message, date, id; no e-mail)
  is stored on the build day; nothing is fetched in class. Effort: days.

**V10 · Bytes of a word** (P1, P2). Extends `TextBytes`, `BitBulbs`,
`FloatBits`.
- `TextBytes`, new: the UTF-8 prefix bits (`110xxxxx`, `10xxxxxx`) dimmed;
  a second switch "save as Windows-1257", where ė is one byte, `EB`.
  Default word Žvėrynas: 8 letters, 10 bytes (recomputed). Decoding uses
  the browser's `TextDecoder('windows-1257')`; only the encoder needs the
  128-entry table from unicode.org.
- `FloatBits`, new: the formula (−1)^s × 1.f × 2^(e−127) above the cells,
  each term in the colour of its cells; `3DCCCCCD` and `C1826666`
  (recomputed); flipping the last bit of −16.3 moves it by 1.9 × 10⁻⁶.
- Effort: hours each.

**V11 · `HashLive`, a checksum computed on the slide** (P1, P3, P5, P12).
New.
- Shows: one editable line of the deck's file with its SHA-256 as 64 hex
  digits and 256 cells. Props `text`, `mode` (`sha256`, `git`), `short`.
- Controls: edit one character.
- Prints: the number of changed bits (about half of 256). P3: the same
  digits as `shasum -a 256` printed in the terminal. P5 (`git`): the id of
  C15. P12: the result table's checksum before "delete all" and after the
  rebuild. No digits on workflow nodes: Snakemake decides by modification
  times.
- `crypto.subtle.digest` works on https and localhost only (MDN, source);
  a fallback line otherwise. A fixed line is hashed, not the live file
  (NOAA rewrites it every few days). Effort: a day.

**V12 · `HalvingSearch` that zooms, `SortRace`** (P6). Extends
`HalvingSearch` and `SortSteps`.
- `HalvingSearch`, new: the strip zooms by two per click so the window
  always fills the slide; 133 041 → 66 520 → … → 1 in at most 18 looks
  (recomputed).
- `SortRace`: selection sort and merge sort on the same 16 bars on the
  same clicks, the compared pair in the accent. Prints: 120 against at
  most 49 comparisons; at 256 bars 32 640 against 1793. The median is read
  from the middle at the end.
- Effort: a day on top. Optional live timing in the presenter's window (the
  station list sends `Access-Control-Allow-Origin: *`, source; 11.4 MB),
  with a stored result as the default.

**V13 · `LogStraighten`** (P10). Extends `LogAxes`.
- New: a slider that morphs both axes from linear to logarithmic (tick
  labels only at the two ends; the frames between carry none); a slider
  for k in T = a^k turning about the Earth at (1, 1).
- Prints: the sum of squared misses of log T, smallest at k = 1.50. The
  second line is Jupiter's moons (C7), static; TRAPPIST-1 stays out of the
  lecture (the exoplanets are the seminar's problem, and the Exoplanet
  Archive sends no CORS header). Effort: a day.

**V14 · `CutExplorer`** (P14). Extends `ThresholdCounts`; `TriggerCut`
gains data URL, labels and units as props.
- New: a column selector; the baseline "always background" printed first;
  s/√b (C17); the point on the efficiency against false-alarm curve.
- With `Weight` selected the two histograms separate: shown as the leak
  only after it is checked on the file (the Open Data portal did not
  answer on 17 Dec). Effort: days, mostly the data script.

**V15 · The room's counts in `SoftmaxTemperature`** (P14). Extends it.
- Counts mode: + buttons in the presenter's window, one press per raised
  hand for each of four words after "Tomorrow in Vilnius it will be".
  Scores are ln(count), so at T = 1 the bars are the room's shares and
  p ∝ count^(1/T) is on the slide; "draw" samples five continuations with
  a shared seed.
- Real-model mode: the ten most probable next tokens of GPT-2 small for
  five prepared prompts, computed offline and committed with model and
  version; a Lithuanian sentence cut into tokens, the count beside the
  word count.
- Effort: hours for the counts, a day for the prepared probabilities.

**V16 · `LayerPath`** (P2, P13). New.
- A strip of the layers as a chain, the current one lit, the value in that
  layer's form below; a small header, no controls. Props: labels, values,
  current. Effort: a day.

**V17 · `GateAdder` from the transistor up, and read too early** (P2).
Extends `GateAdder`.
- New: a first level, a NAND gate of 4 transistors drawn as switches, its
  truth table lit by two inputs; in the chain of 8, the carry moves one
  stage per click and "read now" shows the wrong sum before it arrives.
- Prints: 7 + 1 through three stages; 255 + 1 = 0 with a carry out; 40
  gates (8 × 5); 224 transistors (28 per full adder, *verify* in Weste and
  Harris). Standard gate symbols, one line weight, the accent for a wire
  at 1. Effort: a day on top.

**V18 · `PipeStages` with the lines it gets wrong** (P3). Extends
`PipeStages`.
- New: a switch that marks the lines the simple version miscounts
  (malformed requests, `-` for the bytes), with their counts. The question
  is fixed on the slide: "hour of the day" gives 24 groups after
  `uniq -c`; "hour of the month" gives about 744. Effort: hours on top.

**V19 · `TraceLoop` from a recorded trace** (P4). Extends `TraceLoop`.
- New: the trace recorded at build time with `sys.settrace` on the real
  file, so the slide shows what Python did; a "run to the next pass"
  button; a second run without the `if`, ending in the traceback as Python
  printed it. Effort: a day.

**V20 · `StaleChain` as a graph** (P12). Extends `StaleChain` and
`TwoTeams`.
- New: a `graph` prop (two downloads, two tables, one comparison, one
  figure); "dry run" lists the jobs as `snakemake -n` does, with their
  count; the two branches rebuild side by side (`-j 2`).
- HadCRUT5 is now version 5.2.0.0, under the Open Government Licence v3
  with a set acknowledgement text (source); GISTEMP's server refused the
  connection on 17 Dec. Effort: a day.

**V21 · `MemoryScale`: a tape row and the course's files** (P1, P2, P13).
Extends `MemoryScale`.
- New: a row "tape (a robot fetches, the drive winds)" with the time to
  first byte (*verify* in a CTA talk); an `items` prop that marks each
  deck's own file on the size axis (6.1 MB Vilnius file, 11.4 MB station
  list, 205 MB log, 1 EB of LHC data); a marker that moves to each object
  of W13. Effort: hours.

**V22 · `RateFunnel` with bytes and time budgets** (P13). Extends
`RateFunnel`; it replaces the static trigger-chain figure.
- New: one level per click; a slider for the event size. Prints: bytes per
  second at each level and per year of beam (10⁷ s); the decision time
  each level has (25 ns between crossings). Each rate in the JSON with its
  paper (arXiv:1912.09161, arXiv:2401.06630, both CC BY 4.0) and the date
  read. Effort: a day on top.

**V23 · `ChannelTest`** (P7). New; it can replace the build design's show
of hands.
- Shows: one real ratio drawn three ways: two bars on a common axis, two
  pie slices, two circles by area.
- Controls: the lecturer types the room's middle guess per panel; a click
  reveals.
- Prints: the true percentage and each panel's miss, ordered, beside
  Cleveland and McGill's order (1984). About 3 min. Effort: a day.

**V24 · Labels revealed on a figure** (P7, P11). New wrapper `FigParts`.
- An SVG overlay with one label per click, each a thin leader line and two
  words. P7: on a published LHCb figure (K4). P11: on the drawing of one
  row of the file (K6). No controls beyond the clicks. Effort: a day with
  the first figure.

**V25 · `VeloTriplets`** (P6). New. See K10.

**V26 · `GuessLetters`** (P14). New.
- A sentence behind boxes; the lecturer reveals a letter after the room's
  guesses; a volunteer's number of guesses per position fills a bar chart.
  Beside it Shannon's printed counts (C18). The game is in English; the
  note says the room plays in its second language. Effort: a day.

**V27 · Small additions** (P13). `AmdahlLaw`: two time fields and a
"measured point" drawn with its label (W8). `PacketRoute`: the light bound
beside the measured round trip (W6). Hours each.

Not proposed as new components:

- `ErrorTriangle`: covered by `AddInSquares` and `SystematicShift`.
- `PeakBuildUp` (four-lepton events): parked until a data source with
  per-event masses is confirmed (K16).
- `TriggerRoom` (the room votes on 10 candidates): optional, 3 min; its
  "peak window" label is a proxy, not truth.
- `LiveMark` (W18) and `LiveCounts` (W17): optional.
- A stepped zoom on `MemoryScale`: a log axis already holds one byte to
  one exabyte.

## 4. One visual system for all decks

The four visual sources (`tokens.css`, `figures/src/style.py`,
`figure-look.css`, the explain3d palette) change together, in one commit;
the palette part is a toolkit change with a release and a pin bump.

### S1 · Role colours

One role, one colour, in static figures, demos, 3D scenes and formulas.
Lecture 9's D⁰ figure (`_d0_fit_fig` in `fitting.py`) already has this
assignment and is the model; its pulls move from the first series colour to
the data colour.

| Role | Token (new) | Value | Drawn as |
|--|--|--|--|
| Measured data | `--role-data` | `--fg` `#f2f5f9` | points with error bars |
| Fitted model | `--role-model` | `--c1` `#f8b64f` | solid line |
| Background | `--role-background` | `--c2` `#6edb98` | dashed line |
| Signal | `--role-signal` | the model's colour | fill at 0.25 |
| Uncertainty, 68 % | `--role-band-68` | its object's colour | fill at 0.40 |
| Uncertainty, 95 % | `--role-band-95` | its object's colour | fill at 0.18 |
| What is being discussed now | `--accent` | `#7dd3fc` | one thing at a time |
| A machine's answer | `--role-machine` | `--c4` `#8a9cfc` | only on the machine-check slide |
| Reference lines, labels, captions | `--dim` | `#8b97a6` | never body text |

- The number derived on the slide is bold `--fg`; it has no colour of its
  own.
- The series colours `--c1` to `--c6` enter `tokens.css` (the build design
  already says so; `figure-look.css` defines none today). `style.py` gains
  `ROLE`, read from the tokens as `BG` and `FG` are; the fit families move
  from `CYCLE[n]` to `ROLE[...]` (115 index uses in `figures/src` today).
- The accent is also `CYCLE[0]`, the first series colour. In a figure with
  roles it is no longer an ordinary series.
- At most three role colours besides the accent on one slide.

### S2 · Status colours that do not collide

- **Changes the build design**, which keeps "one colour for a failure,
  `--warn`". In OKLab `--warn` `#fbbf24` lies 0.038 from the model's
  `#f8b64f`, and `--ok` `#2dd4bf` lies 0.069 from the background's
  `#6edb98` (recomputed): a failure and a fitted line would look alike.
- A failure is `--bad` `#f47069` (today only in `style.py`), in figures,
  demos and slides. `--ok` marks only the verdict of a check (a tick, a
  word), never a series. `--warn` leaves plots and demos.
- `--bad` against `--c3` `#e88bc0` is 0.115: check the pair with the
  `dataviz` skill's palette validator on `#050507`, protan and deutan
  included, before the commit.
- Style guide section 4: "`--bad` for a failure". 24 components use
  `var(--warn)` today; each changes when its deck is rebuilt.

### S3 · Formula, figure and number linked

- `FormulaSteps` gains `\hl[name]{…}`: at that click the slide root
  carries `data-hl="name"`, and a CSS rule lights the marks of class
  `t-name` in the accent. Presenter and audience agree, because it follows
  Slidev's click counter, not the pointer. One thing is lit at a time.
- Where a figure shows two or three roles at once, a term may be set in its
  role's colour instead (`\role{model}{a x + b}`): the two parts of
  Amdahl's bar, the true and false positives of the base-rate square, the
  sign, exponent and fraction of a float.
- Static figures that need it: `build.py` sets a `gid` on the artists and
  a small `<Fig src>` component inlines the SVG with its ids prefixed
  (several Matplotlib SVGs on one page otherwise share clip-path ids). All
  other figures stay `<img>`.
- First slides: P10, χ² = Σ ((y − (a x + b)) / σ)² in five clicks (points,
  line, misses, error bars, the sum); P9, s/√N on Michelson's 100 values;
  P8, the rapid test.
- `check-style.mjs`: no hex colour in a formula. Effort: days.

### S4 · One grammar for diagrams that are not plots

For P2 (gates, adder), P3 (pipes), P5 (commit graphs), P11 (review chain),
P12 (chain of files), P13 (trigger chains, tiers). It gives the build
design's "diagram variant" its rules; the reasons are the lecturer's "these
neon ones, they look too AI generated" (27 Oct) and "less cartoonish"
(7 Dec).

| Element | Form |
|--|--|
| Box | 1 px `--fg` outline, no fill, corners 2 px |
| File | a box with its name in Space Mono |
| Program or process | a box with rounded ends |
| Arrow | 1 px, one arrowhead shape, 6.25 px long (a major tick) |
| The current step | `--accent` |
| A stale or failed step | `--bad` |
| Other text | the figures' face |

- `figures/src/schematic.py`: `box()`, `file()`, `process()`, `arrow()`,
  `chain()`, `dag()`, used by `git.py`, `hardware.py`, `workflows.py`,
  `lifecycle.py`.
- `figure-look.css`: `.sch-box`, `.sch-arrow`, `.sch-stale` for diagrams
  built by clicks (`StaleChain`, `MemoryScale`, `GitPlaces`).
- `lectures/content/setup/mermaid.ts` takes the same stroke, radius and
  fonts, or the remaining Mermaid blocks are redrawn.
- One page of the grammar in `docs/svg-figure-recipe.md`. Effort: days.

### S5 · Pinned axes: a sequence of figures that builds in place

- `style.save(fig, name, pin="michelson")` turns constrained layout off for
  the group and fixes the axes rectangle in inches, the limits and the
  bins. With the theme's fade between slides, only the new layer appears.
- The ranges and bins live in `lectures/content/datasets.json` (the build
  design's registry; no such file exists yet).
- `scripts/measure-figures.mjs` fails when the axes rectangles of one pin
  group differ by more than 0.5 px. Slides of a group share one layout.
- First groups: P9, Michelson's 100 values → the five experiment means →
  the mean ± s/√N → the reference line; P10, ten yearly means → line →
  misses; P11, the histogram → background → Gaussian → pulls.
- Effort: days.

### S6 · An uncertainty drawn three ways, a quantity set one way

- Three marks only: a bar on a point (cap 2 pt), a band on a curve (0.40
  and 0.18), a fan of lines for a slope. `style.band(ax, x, lo, hi, level)`
  keeps the families from drifting.
- The legend is a frameless one-line key under the plot (glyph and words),
  the same strip under static figures and demos.
- `check-style.mjs` gains: `±` without spaces, a hyphen-minus before a
  digit in prose, a digit glued to a unit, `frameon=True` in a figure
  module. A KaTeX macro sets a quantity with its ±.
- Effort: a day.

### S7 · Recurring slide forms, each from a registry

| Form | What it fixes | vs build |
|--|--|--|
| The data slide (`DataCard`) | Left, the first three lines of the file as they are, in mono; right, the five-row table. In decks with two or more files (P9, P10, P14) a `--dim` source stamp at the lower left, from `data:` in the frontmatter. The first 8 hex digits of the file's SHA-256 and the date checked in `datasets.json`. A generated "Data sets" page in the workbook from the same JSON. No histogram per column | extends `DataCard` and `datasets.json` |
| Machine check (`MachineCheck`) | The recording kept verbatim in `lectures/content/machine-checks/PNN.json` (prompt, tool, date, answer); the slide shows the answer up to the number that differs, in `--role-machine`, the derived number in bold `--fg`, the check in one line with ✓ or ✗ | extends `MachineCheck` |
| CERN slide (`CernLink`) | `lectures/content/cern-links.json`: week, text, address, one number with its "as of" date, image file, record, credit, licence. Three rows: where, what the idea does there, one number. `scripts/check-links.mjs`, run by hand before a release, requests every address in this file and in `datasets.json` | extends skeleton item 11 |
| Section slide | Under the hairline, the deck's parts as ticks on an axis: passed `--fg`, current `--accent`, the rest `--dim`; `section.vue` already counts the section slides | new |
| Recap | A third column: `\| Part \| You can now \| Today's number \|`, for example "Fitting \| find a line by walking downhill on S \| +0.55 ± 0.11 °C per decade" | changes skeleton item 13 |
| Closing case | The last part before the answer (C1), under a corner tag "Case" | new |

Photographs for the CERN slide: CERN's general terms allow educational use
but say an image "may not be … made available for use by third parties"
(copyright.web.cern.ch, source), and this site and repository are public.
Use an image only when its own record states CC BY, and store the record
and licence in `cern-links.json`. Where the idea is a result, an approved
plot or a vector figure of the course's own comes first.

### S8 · Cover plates

- One line drawing per lecture from that lecture's own file, on the right
  45 % of the cover: 1 px `--fg` lines, one accent element, no axes, one
  `--dim` mono caption naming it ("D⁰ → K⁻π⁺, 45 bins of 2 MeV/c², LHCb
  open data").
- Examples: P1 one line of the Vilnius file as bytes; P6 the 18 halvings
  as nested intervals; P9 Rutherford and Geiger's counts with the curve;
  P10 the contours of S with the path; P11 the peak with √n bars; P13
  Amdahl's curves.
- A family `covers.py`; `"plate"` and `"term"` in `decks.json` (`cover.vue`
  has `'Autumn 2026'` hard-coded on line 30); the same plate small on the
  landing row and at the head of the workbook's lecture page.
- A plate is drawn only when its data set is verified. Effort: days.

### S9 · Additions to the demo kit

The build design's kit covers the frame, slider, buttons, readout and
sync. Three additions: `DemoSlider` takes `danger-from` (the part of the
range where the descent diverges, marked the same way everywhere; today a
gradient is copied between `DescentValley` and `LineDescent`); ←/→ move the
focused slider and R resets; touch targets of at least 44 px, for V1 on
phones. Hours.

### S10 · A specimen deck

- An `allOnly` deck showing every type level, the card and table, each
  slide form of S7, the role and status colours with their names, the
  diagram grammar, and the same ten yearly means as a static figure, a
  demo and a 3D scene side by side.
- `pnpm review` compares it after any change to one of the four visual
  sources: a review step, not a CI gate (CI fonts set slides 15–20 px
  taller).
- `check-style.mjs` flags hex colour literals in components and figure
  modules (today `BubbleChart` 4, `LineDescent` 2, `PeakValley` 1,
  `handson.py` 2).
- The workbook takes the slides' fonts (`font: false` and the theme's
  `fonts.css` and `tokens.css` through `extra_css`; today Inter and
  JetBrains Mono).
- Effort: days. It is the acceptance test of S1–S7 and of the planned
  `tokens.json`.

### S11 · One mathematical face

`FormulaSteps` sets its symbols in KaTeX's faces and the axis beside it in
the figures' face, so the two χ on one slide differ. Step 1 only: the five
`font-family` rules of `FormulaSteps.vue` (lines 340, 347, 350, 355, 396)
move to `var(--font-figure)`; compare Lecture 9's formula slides with
`shots-diff.py`. KaTeX stays for display formulas in For the Curious.
Hours.

## 5. Wow moments (ranked)

Each takes at most about 6 min unless said. "Replaces" names the build
design's room activity of that week when the two compete; a deck keeps one
main room activity.

| # | Week | What happens | Cost | What can fail live | Fallback |
|--|--|--|--|--|--|
| W1 | P11 | **A spectrum with no signal, different on every phone** (V1). The room opens the slide from a QR code; a show of hands counts the phones above 2σ and 3σ against the expected 64 % and 5.9 %; the next slide is December 2015 (C4) | a day of work; nothing to buy | the deck loads slowly on phones or the hall has no signal; fewer than about 30 phones give a ragged count | the lecturer presses "new data" twenty times and the tally fills on the screen |
| W2 | P3 | **The pipe finds a shuttle launch** (C2). Optional `**Live:**` run of the pipe on the 20.7 MB file in a terminal; a NASA photo of the launch (a 15–20 s clip only if one is found with clear terms; the mission page has none) | hours | the Internet Traffic Archive is an old server: the file must be on the lecturer's disk beforehand | the slides carry every output; no live run is needed |
| W3 | P11 | **Unblinding in a fixed order** (V2). The room sets the background and the window, the lecturer locks them, one click opens the box; a second pass moves the window after looking | days of work | this file's peak shows in 100 rows, so nobody is surprised by the opening; the point is the order of the steps | three static figures (covered, locked, open). To make the opening less obvious, apply the pT cut first |
| W4 | P9 | **The room decays.** Everyone stands with a die; each round all roll and a six sits down; the lecturer types the number standing into `RoomDecay` (V8). With 60 people about 10 sit in round one (spread 2.9, recomputed), then about 8, 7, 6; on a log axis the points fall on a line; half-life 3.8 rounds. Six rounds. Replaces "two dice, the doubles" | 100 dice, about 10–15 EUR; hours of work | fewer than 25 people give a ragged curve (run it twice and add the counts) | the seeded "roll for 60" button, said to be a simulation |
| W5 | P1 | **A word as 48 students, misread, then one flipped bit.** Six rows of eight hold an arm up for 1 and spell "Ačiū" in UTF-8: `41 C4 8D 69 C5 AB` (recomputed). `TextBytes` reads the same 48 bits as Windows-1257: "AÄ¨iÅ«". One student lowers an arm: on the slide one digit of a line of the Vilnius file changes (`0x31` to `0x33`) and its SHA-256 changes in about half of its bits (V11). Then Schaerbeek, 18 May 2003: 4 096 = 2¹² votes too many for one candidate, "attributed to" one flipped bit (the cause was never proven; the primary report survives only in a web archive). Extends "eight volunteers are one byte" | none; a day of work with V11 | fewer than 48 people: "Aš", 3 bytes, 24 people (recomputed) | the two components alone |
| W6 | P13 | **A packet to CERN against the speed of light.** One slide with the bound: Vilnius to Meyrin 1 645 km on the great circle; there and back 11.0 ms in vacuum, about 16 ms in fibre (recomputed). `**Live:**` `ping` and `traceroute` (`tracert`) to info.cern.ch; the measured round trip typed beside the bound (about 45 ms connect time from this machine on 17 Dec). Then the same reasoning for the trigger: 25 ns is 7.5 m of light | hours | the hall's network blocks ping; info.cern.ch answers on http only (its https certificate had expired on 17 Dec) | `curl -w '%{time_connect}'` to line-mode.cern.ch; a recorded output with its date |
| W7 | P14 | **The room's own next-word distribution** (V15). Hands per word become counts, the counts become the bars; the temperature slider reshapes the room's distribution; five draws give five continuations. Then the same slider on a real model's stored probabilities | hours to a day | none for the stored version. A model running in the browser (84.9 MB from a public address that sends CORS, source) depends on the hall's Wi-Fi and may print crude text | the stored probabilities are the main version; the live model is optional and loaded before the lecture |
| W8 | P13 | **The room's point on Amdahl's curve.** The build design's timed pair sum (32 cards, five rounds against one student adding all); the two times typed into `AmdahlLaw` give the room's speed-up as a point beside the curve and the ideal 31/5; the note names the serial parts (handing out cards, finding a partner, the slowest pair) | printed cards; hours | benches make pairing slow, which moves the point further from the ideal and is still the lesson | `PairSum` as it is |
| W9 | P2 | **The four-bit adder read too early.** The build design's four volunteers as full adders, with one step added: the lecturer asks for the answer after two seconds, before the carry has arrived, and it is wrong; `GateAdder`'s "read now" shows the same (V17). Next slide: a clock period longer than the longest path | paper | a rule applied wrongly: call it a faulty gate and repeat | the component |
| W10 | P6 | **Eight cards of real elevations, comparisons counted.** Volunteers hold the elevations of eight named GHCN stations; sorted by swapping neighbours (at most 28 comparisons) and by merging halves (at most 17), a counter clicked for each. `SortRace` follows on 16 bars. Sound is off (a tone per comparison adds nothing). Replaces "sorted by height" | printed cards | volunteers take longer than planned: cap at 8 people | the component |
| W11 | P9 | **The room times a pendulum.** A 1.00 m pendulum (by the ruler): 2.006 s, 20.06 s for ten swings (recomputed). Twenty phone timings typed in: a histogram, s, s/√N. Then the string measured to the bob's centre, 1.02 m: the mean sits several standard errors from the first prediction. At most one of W4 and W11 on the main path | string and a weight; a day of work | typing twenty values takes time | ten values from the first row; `SystematicShift` alone |
| W12 | P5 | **add, commit, push across four tables.** Four A4 labels on four tables; a sheet with one changed line is carried: `add` puts a copy on table 2, `commit` seals table 2 into a numbered envelope on table 3, `push` copies the envelopes to table 4; a second volunteer clones table 4. Then `GitPlaces` with `git status --short` after each step. Reason: "L6 was too difficult" (27 Oct). The build design's paper conflict follows it | paper, envelopes | none | `GitPlaces` |
| W13 | P2 | **Storage on the table.** A memory module, an opened hard disk, an SSD and a tape cartridge under the document camera while `MemoryScale` marks each one's capacity and access time (V21) | e-waste; a used cartridge | objects passed round a large hall do not come back: keep them at the front | photos at twice their displayed size |
| W14 | P13 | **A call from LHCb's cavern during the shutdown.** Long Shutdown 3 began at the start of July 2026 and Run 4 is planned for about June 2030 (source), so no beam in autumn 2027; the cavern can be entered. Ten minutes with a colleague at Point 8: the opened detector, the room's questions through the lecturer. LHCb arranges visits only through CERN personnel (source) | a colleague's half hour; booked weeks ahead | access cancelled at short notice, weak signal underground, the hall's audio | a call from the surface; the course's LHCb clip |
| W15 | P11 | **One collision that turns.** A new explain3d scene: detector outlines and the tracks of one event, dragged and turned; click 1 leaves the K and the π; click 2 the row of the CSV. A flight of about 0.2 mm cannot be seen at detector scale, so K6 carries the columns and this scene the place | a week+; an event released for the purpose | several hundred tracks make the SVG slow (keep the 100 of highest momentum and say so); permission for an event | the scene's stored still; K6 |
| W16 | P12 | **Rebuilt on a machine nobody in the room owns.** A small public repository with the seminar's workflow; the SHA-256 of the result table from the lecturer's laptop beside the same digits on a hosted runner's log. A second run with one unpinned package: the figure's digits differ, the table's agree | a day | the run queue is slow or a download fails (the raw files are cached with their licences) | last night's green run; the course's own `qa.yml` run |
| W17 | P9 | **Counts from a detector on the desk** (optional). A USB Geiger counter, or two CosmicWatch detectors if the workshop builds them (about 0.3–0.37 Hz in coincidence, source); counts per 7.5 s beside the 1910 table | hardware and weeks of lead time for the built version | Web Serial works in Chrome and Edge only | the lecturer types counts; a recorded log, dated |
| W18 | P8 | **Yesterday's maximum on the record** (optional, one slide). Open-Meteo's daily maximum for Vilnius (no key, CORS open, CC BY 4.0, source) marked on the station's `TMAX` for the same calendar days since 1881, with its percentile. One caption line: a model's grid cell against a station thermometer | a day | the fetch fails in the hall | the last stored value with its date |

## 6. CERN showpieces

One per week is the CERN slide; the others are second choices or go to For
the Curious.

| # | Week | Showpiece | What must be checked first | Effort |
|--|--|--|--|--|
| K1 | P9 | **A systematic error with a period of 12 hours.** Two figure slides after Michelson, redrawn with credit. (1) LEP's beam energy over a day with the predicted tide curve; the Z mass ± 2.1 MeV beside it for scale. (2) The bending-field record of 17 November 1995 with steps at train times, one marked "16:50, TGV Geneva–Paris". The note: more data would not have averaged either away; both showed when the measurement was plotted against time | The tide numbers (about 1 mm on the 26.7 km ring, "up to 120 ppm") were seen only in search snippets: the SL report's host did not resolve; read Nucl. Instrum. Meth. A 357 (1995) 249. The train: the EPAC96 paper (opens) dates its figure 17 November 1995, not the 13th; it says "several MeV" per effect, and its 12 MeV is the rise over a 14-hour fill, not one train. Redraw, do not re-host | a day |
| K2 | P10 | **Minuit's path on the same valley.** On `DescentValley` a second button draws MIGRAD's accepted steps from the same start, with two counters: function calls of gradient descent and of Minuit. Caption: "Minuit, F. James and M. Roos, CERN, 1975". A second click draws the Δχ² = 1 contour (For the Curious unless the main path has reached parameter uncertainties) | The path is logged offline by a committed script with iminuit (conda-forge, MIT; source) on the deck's own χ², probe calls marked apart from accepted steps. No sentence about Higgs fits on the slide | a day |
| K3 | P11 | The 750 GeV excess with V1 and C4 | done (C4); nothing from the papers is re-hosted | – |
| K4 | P7 | **The parts of a figure, read off a published LHCb plot.** The D⁰ mass fit of LHCb-PAPER-2012-041 as vector, its parts labelled one click at a time (V24): points with √n bars, the total fit, signal, background, "Candidates / (2 MeV/c²)", the experiment label. The next slide: the course's own D⁰ figure, labelled the same way | The paper is CC BY 3.0 (source): the credit says 3.0, not 4.0, and no page gives a blanket licence for all LHCb papers. `mutool convert -F svg` of `Figure_1a_Dzero_mass.pdf` gave 0 `<image>` elements (`pdftocairo` is not installed here). Pick the figure with a pull panel if one exists. The build design wants a "Preliminary" label: a second small example | a day |
| K5 | P13 | One collision from the detector to the CSV (C6), with the arithmetic slide: 30 MHz × the event size = bytes per second, and how fast a 1 TB disk fills | Event size, buffer size (30 or 40 PB in two talks) and 10 GB/s: from arXiv:2412.05041 and LHCb's pages, by the lecturer. The Vilnius line: the EGI 2024 report (source) says VU is the participant and CMS is supported since 2012; it gives no number for the site; confirm the wording with VU | with C6 |
| K6 | P11 | **One row of the file, drawn.** A 2D transverse view at two scales: left, the first VELO sensors in mm (Run 1 strip detector, 7 mm from the beam, source); right, in µm: the collision point, the D⁰ flight L_xy = (PT/M) · c · TAU from the row's own numbers (PT = 3000 MeV/c, TAU = 0.40 ps → 193 µm, recomputed), the K and the π leaving its end, the impact parameter as a dashed line. One click per column with the row's value (V24) | The CSV has no track momenta and no vertices: directions are illustration and the note says so. Whether `MasterclassData.root` holds them: look on the build day. Record 401's licence: the portal did not answer | days |
| K7 | P11 | **Two results corrected after publication.** (1) R_K: 2021, 0.846 (+0.044/−0.041), 3.1σ from 1; 2022, the full sample and a revised background estimate, 0.949 (+0.042/−0.041 stat, ± 0.022 syst; source). (2) OPERA: 60.7 ± 6.9 ± 7.4 ns early in 2011; 6.5 ± 7.4 (+8.3/−8.0) ns in the final paper (source). Two points with error bars each | The lecturer decides whether his own experiment's R_K is shown. The 2021 value and the 2022 paper's wording for the cause: read in the papers. OPERA's two causes with their sizes (73 ns, 15 ns) are not in the final arXiv text: cite the JHEP paper's body or leave the sizes out | a day |
| K8 | P2 | **Tape as the last rung.** A row in `MemoryScale` (V21), then one slide: 1 EB of LHC data on about 60 000 tapes (home.cern, December 2025, source), so 17 TB a tape on average, the division written out | The time to first byte: from a talk on cta.web.cern.ch (the address in the idea was dead). A photo only under S7's rule (the CDS search page could not be read by script) | hours |
| K9 | P8 | **Which runs CMS keeps.** After the penguins' `NA`: five lines of the validated-runs JSON, `{"190645": [[10, 110]], "190646": [[1, 111]], ...}` (source: the CMS open data guide), with its meaning: run number, then ranges of 23-second luminosity sections in which every subdetector was declared good. The note: the list is made by detector experts before any physics result is looked at | The three luminosities (delivered, recorded, validated) are not confirmed: the twiki has the first two, not the third. Without a sourced third number the slide shows the JSON only. Record 1002 did not answer | hours |
| K10 | P6 | **Search by triplet at 30 MHz.** After halving. `VeloTriplets` (V25): a simulated event of straight tracks on the real module positions, labelled "simulated"; "all triplets" shows hits per plane cubed; "sort by φ, then search a window" sorts each plane, finds the window by halving and shows the new count and the ratio. Then the arithmetic: 30 000 000 crossings a second over about 500 GPU cards is 60 000 events a second per card (a throughput, not a time per event) | Read arXiv:2207.03936, section 3, before drawing the steps; that paper is CC BY-NC-ND, so no adapted figure. The Allen repository ships no sample events (source). "52 modules" and "41 million pixels" need a source; 55 µm pixels and 5.1 mm are confirmed | days |
| K11 | P12 | **Analysed again after 24 years.** A timeline of four dates: ALEPH records collisions at 91 GeV, 1992–1995; LEP is switched off, 2000; the archived files are converted to a current format; a new measurement appears in 2019 (Badea et al., PRL 123, 212002), on a question not studied in 1995. Under it, what had to survive: data, format description, selection code, simulation. Next slide: the `reana.yaml` of `reana-demo-root6-roofit` (MIT, source) cut to inputs, environment, steps and outputs, beside the deck's Snakefile | The ALEPH archive is used under the collaboration's policy and is not open data; the arXiv paper is not CC BY: the slide says neither. Dates from home.cern's LEP page | hours |
| K12 | P13 | **The first web page fetched by hand.** A magic-move fence of `curl -v http://info.cern.ch/hypertext/WWW/TheProject.html` recorded on the build day, one step per click: the name looked up, the request line, `HTTP/1.1 200 OK`, the first lines of HTML (2.2 kB, source). Then the page as the 1992 line-mode browser showed it, re-typed as a fence | Nothing is fetched in class from the slide (plain http from an https site is blocked). The scan of the 1989 proposal only if its CDS record states a licence that allows a public site | hours |
| K13 | P14 | **The challenge file carries its own split.** On the data slide of record 328: a bar cut in four by the `KaggleSet` column (expected 250 000 trained on, 100 000 scored in public, 450 000 scored once at the end, 18 238 unused; counted by a committed script). 1785 teams; the winner scored 3.81 (ATLAS news, source) | The public-against-private scatter of all teams needs Kaggle's leaderboards behind a login, with user names and unclear terms: commit only derived, anonymous points, or use a two-row table from the challenge paper | a day |
| K14 | P11 | Pentaquarks, 2015 to 2019 (C19) | see C19 | days |
| K15 | P5 | **ROOT's history as a figure.** Commits per year from the first commit to 2026 with contributors per year; one `git blame` excerpt with a line from the 2000s beside one from 2026. 99 811 commits on master on 17 Dec 2026 (GitHub API). No Gource film: glowing dots on black are the look rejected on 27 Oct | numbers taken on the day the figure is made, dated in the caption | a day |
| K16 | P11 | **A peak growing with the data (four leptons).** Parked | CMS records 5500 and 5501 did not answer; the ATLAS education release's licence and per-event masses are unconfirmed; the open sample reaches about 3σ, not 5; P11 is full | – |
| K17 | P1 | Two experiments, two masses (C20) | see C20 | hours |

## 7. Week by week

"Case" is the closing case of C1. "First" is what to build for the week;
"second" waits for time on the main path or goes to For the Curious.
Minutes are the ideas' own estimates.

| Week | Case (last 15 min) | First | Second | Watch |
|--|--|--|--|--|
| P1 Information and Data | two experiments, two masses, 0.7 GeV apart (C20, K17) | W5 with V10 (`TextBytes`) and V11; S7 data slide | C18 (the bit, one slide); V21 (the file on the size axis) | floats and Patriot are in P2 |
| P2 Inside a Computer | one table, three sizes: 3.9 MB as CSV, 1.3 MB as ROOT (the build design's) | C3 (Patriot, Ariane); C5 with V16; V17 with W9; K8 with V21 | W13; V10 (`FloatBits` formula) | three clips at most; the strip must not add words |
| P3 The Command Line | the busiest hour and its reason (C2, W2) | V18; V11 (the terminal's digits); C21 | K12's `curl` as the deck's first command | the August gap stays the seminar's problem; no hosts on slides |
| P4 Python and Environments | the rise per decade: 8.6 ppm from 1959, 26.3 ppm to 2025 (the build design's) | V19; C16 | – | 105 min, split week |
| P5 Git and GitHub | who changed the raw table, read from the history (the build design's answer) | W12 then V9; C15 with V11 (`git` mode) | K15; the OpenSSL log metadata | the verdict of 27 Oct: fewer live terminal slides |
| P6 Algorithms and Data Structures | 2.0 × 10⁹ comparisons in a loading screen (C9) | V12; W10 | K10 with V25 (about 8 min: main path only if a part shrinks) | four parts already; K10 is the first to cut |
| P7 Data Visualisation | the O-ring flights (C8) | K4 with V24 | V23 (about 3 min) | about 75 reused slides: add by replacing |
| P8 Describing Data and Probability | the base rate at the LHC: one collision in 1.4 billion (C13) | V6; V7; K9 | the P8 form of V1; W18 | the week is full: V7's slider and K9 are the first to cut |
| P9 Uncertainty of a Measurement | the neutron lifetime, 4.0 standard deviations between two methods (C12) | W4 with V8; C11; K1 (about 6 min) | W11; W17 | check Michelson's reference value first (9.5); at most two room activities |
| P10 Fitting by Gradient Descent | Jupiter weighed from its moons (C7) | V4 with C14; V5; K2 (about 4 min); S3's χ² slide | V13 | nine demos on the main path already |
| P11 A Signal on a Background | results checked by more data: 750 GeV, the pentaquarks (C4, C19) | V1 with W1 and C4 (about 6 min); V2 with W3; K6 (about 5 min) | K7 (about 4 min; the lecturer decides); W15; K16 parked | the hard block (the fit) must end by minute 75; OPERA stays in For the Curious unless K7 is taken |
| P12 Reproducible Workflows and Tests | data analysed again after 24 years (K11) | C10 (opening); V20; V11 (before and after the rebuild) | W16 | the four-lepton plot of record 5500 only after the portal answers |
| P13 From a Laptop to the Grid | the CSV on the laptop: 91 583 rows from 30 MHz (C6, K5) | V16 with C6; V22; W8 with V27; W6 | K12 (about 5 min); W14 (10 min) | W14 and K12 together do not fit: choose one |
| P14 Machine Learning | one prompt, five runs, five answers (V15); the letter-guessing game if C18 is built | V14 with C17; K13; V15 with W7; V5 (the neuron's valley) | V26 | one lecture for three old ones: every addition replaces a slide |

## 8. Effort and order of work

By the labels (hours = half a day, a day = 1, days = 3, a week+ = 6):
stage 0 about 19 working days, the shared components about 10, the "first"
column of section 7 about 44 more; about 70 in all. Everything in this file
comes to roughly 105. These are sums of labels, not measured times, and
they exclude writing the decks themselves.

**Stage 0 · Before any deck (many weeks reuse it).**

| Order | Work | Used by | Effort |
|--|--|--|--|
| 1 | S1 and S2 in one commit: `--c1`…`--c6`, the role tokens, `--bad` in `tokens.css`; `style.ROLE`; classes in `figure-look.css`; the explain3d palette in a toolkit worktree, a release, the pins bumped (then check `git diff pnpm-lock.yaml`) | every figure and demo from P7 on | days |
| 2 | The demo kit of the build design with S9's additions | every new demo | planned there |
| 3 | S3: `\hl[name]`, `\role{}`, `<Fig src>`, and S11's font step | P8–P11, P13, P14 | days |
| 4 | S7: `datasets.json`, `machine-checks/`, `cern-links.json`, the section axis, the Recap column, `check-links.mjs`; the matching `check-style.mjs` rules | all 14 decks | days |
| 5 | S4: `schematic.py`, the `.sch-*` classes, `setup/mermaid.ts` | P2, P3, P5, P11, P12, P13 | days |
| 6 | S5 and S6: pin groups, `style.band`, the key strip, the checker's regexes | P7–P11 | days |
| 7 | C1: `hard: true` and the lines in `timing-report.mjs`; the paragraph in the style guide | all | hours |
| 8 | S10: the specimen deck, as the test of 1–6 | review of every later change | days |

**Stage 1 · Components shared by several weeks.**

| Component | Weeks | Effort |
|--|--|--|
| `HashLive` (V11) | P1, P3, P5, P12 | a day |
| `LayerPath` (V16) | P2, P13 | a day |
| `MemoryScale` items and tape row (V21) | P1, P2, P13 | hours |
| `TriggerCut` with data, labels and units as props (V14) | P13, P14; its histogram code in V2 | days |
| `DescentValley` with `points` and `model` (V5) | P10, P14 | days |
| `BumpHunt` (V1) | P11; `TwentyLooks` in P8 | a day on top |
| `FigParts` (V24) | P7, P11 | a day |

**Stage 2 · Week by week in teaching order**, each week's data script
first (it prints every number the slides and demos show), then the "first"
column of section 7, then the "second".

**Stage 3 · What needs lead time, started early.**

- The call from Point 8 (W14): booked weeks ahead through the lecturer.
- An LHCb event for W15, if wanted: asked of LHCb outreach.
- 100 dice, printed cards, the pendulum, the storage objects (W4, W8, W10,
  W11, W13).
- A detector for W17, only if the workshop builds one.
- Licences read per image for any CERN photograph (S7).
- A recheck of opendata.cern.ch (records 401, 328, 1002, 5500, 5501, 700)
  once the portal answers.

Not worth its cost now: W15 (a week+ for one scene), K16 (data preparation
for a week that is full), W17 (hardware), the live language model in W7
(the stored probabilities do the same), a full `DemoFrame` port of the 2026
demos in one go (port each with its deck, as the build design orders).

## 9. Sources and their checks

All checks on 17 December 2026. "Opens" means the address answered and the
cited fact was read there.

### 9.1 Changed or dropped because of a check

| Idea | What the check found | What this file does |
|--|--|--|
| K1 LEP train | The EPAC96 paper's figure is dated 17 Nov 1995; "several MeV"; 12 MeV is a rise over a 14-hour fill | date corrected; no size for one train on the slide |
| K1 LEP tides | The SL report's host does not resolve; "120 ppm" seen only in snippets | numbers held until the journal paper is read |
| C10 Willoughby–Hoye | "150 to 160 studies" is not in the paper; "cited over 130 times in the last five years" is | the estimate dropped, the paper's sentence used |
| C10, K16 CMS record 5500 | the portal returned 504 all day | not the closing case of P12 (K11 is); K16 parked |
| C19 pentaquarks | no HEPData record for the 2015 paper; one for 2019 (`ins1728691`) | 2015 from LHCb's public figure or left out |
| C20 Higgs 2012 | no HEPData record for either paper; the ATLAS paper is CC BY-NC-ND | table only; the spectrum redraw dropped |
| C4 750 GeV spectra | HEPData has the 2015 + 2016 ATLAS spectrum (`ins1609773`) and no 2015 one | one static figure of the later data; the 2015 excess as numbers |
| C6 | the CPU and GPU comparison paper is Comput. Softw. Big Sci. 6, 1 (2022) | reference corrected |
| K4 | the paper is CC BY 3.0; the summary page states no licence; `pdftocairo` is not installed, `mutool` gives 0 `<image>` | credit and tool corrected |
| K7 | the CERN Courier article is at cerncourier.com/a/lhcb-brings-leptons-into-line/; OPERA's 73 ns and 15 ns are not in the final arXiv text | address corrected; sizes left out unless read in JHEP |
| K8 | the CTA page moved to cta.web.cern.ch/cta/pages/presentations.html; no mount time found | time to first byte marked *verify* |
| K9 | the guide page moved to …/analysis/selection/validatedRuns/; "validated" luminosity is not on the twiki | excerpt from the guide; the third number only with a source |
| K10 | the Allen repository has no sample events; the triplet paper is CC BY-NC-ND; two VELO numbers unsourced | simulated straight tracks, labelled; no adapted figure |
| K11 | the arXiv paper is not CC BY; the ALEPH archive is not open data | the slide claims neither |
| K12 | home.cern's "birth of the web" page moved to …/computing/the-birth-of-the-web; the proposal page answers on http only; the CDS record sits behind a bot check | addresses corrected; the scan only with a stated licence |
| K13 | Kaggle's leaderboards need a login and carry user names | derived, anonymous points or a table from the paper |
| S7 CERN photographs | CERN's terms bar making an image "available for use by third parties" | an image only when its record states CC BY |
| S4 | `mermaid.ts` is at `lectures/content/setup/`, not `theme/setup/` | path corrected |
| S5 | no `datasets.json` exists yet | the build design's `lectures/content/datasets.json` holds the ranges |
| S3 | `figure-look.css` and `tokens.css` define no series colours | S1 adds `--c1`…`--c6` first |
| S11 | `FormulaSteps.vue` has five KaTeX font rules, not four | five named |
| V17 | `viz_hardware_transistors.svg` is a transistors-per-chip plot, not a schematic | used only for the count beside the adder's 224 |
| V20 | HadCRUT5 is 5.2.0.0 (18 Sep 2026), OGL v3, with a required acknowledgement; GISTEMP unreachable | version and licence stated; GISTEMP to recheck |
| W2 | the STS-70 page has photos and no video; the mission patch is restricted | a photo; a clip only with clear terms; no patch |
| W5 | Schaerbeek's primary report is offline; the cause was never proven | "attributed to", source named |
| W6 | the bound depends on the medium: 11.0 ms in vacuum, about 16 ms in fibre | both printed |
| W11 | a live form sheet (no address, cache of minutes, CORS unknown) | dropped; values are typed |
| W3, V2 | "59 of the first 100 rows" holds for 1840–1890; 52 for 1845–1885; the build design uses 1841–1889 | one window, from the 2027 data script |
| C8 | the ethics page on Tufte's account answered 403 | reference only, read by hand, nothing quoted |

### 9.2 Not reachable on the day: check before use

- opendata.cern.ch: HTTP 504 on every request. Unconfirmed: the title and
  licence of record 401 (the D⁰ file), record 328's licence, size and
  whether `Weight` separates the classes, records 1002, 5500, 5501, 700.
  The DOIs of 328 and 5500 resolve to the portal.
- data.giss.nasa.gov: connection refused.
- jwenning.web.cern.ch (the SL report on tides): no DNS answer.
- cds.cern.ch records: behind a bot check; open in a browser.
- Paywalled or closed to scripts, DOI confirmed through Crossref: Dalal,
  Fowlkes and Hoadley 1989; Bickel et al. 1975; Rutherford, Geiger and
  Bateman 1910; Cleveland and McGill 1984; the CDF W mass; the ATLAS
  diphoton paper at JHEP.

### 9.3 Opened and confirmed

| Week | Source | Confirmed |
|--|--|--|
| P1 | unicode.org `CP1257.TXT`; Python | the mapping table opens; "Ačiū" = `41 C4 8D 69 C5 AB`, read as cp1257 "AÄ¨iÅ«" |
| P1 | Wikipedia, Electronic voting in Belgium | 4 096 extra votes, 18 May 2003; "one explanation" |
| P1–P10 | NOAA NCEI `LH000026730.csv` | 6 119 696 bytes; Vilnius; `TAVG` from 1 Jan 1881 to 24 Aug 2025; CORS open; cite Menne et al. 2012 |
| P2 | GAO IMTEC-92-26; Arnold's page; the Ariane 501 report | all open; the GAO and Ariane PDFs are scans without a text layer (tables to type by hand); 0.34 s on Arnold's page |
| P2 | home.cern, one exabyte | "60 thousand tapes"; LEP's data "on just a handful of tapes" |
| P3 | Internet Traffic Archive, NASA-HTTP | "The traces may be freely redistributed"; 20 676 672 bytes gzip for July, also over https; no CORS; the August gap from 1 Aug 14:52:01 to 3 Aug 04:36:13; analysis asked to stay at general traffic patterns |
| P3 | nasa.gov, STS-70 | launch on 13 July 1995 at 9:41:55 a.m. EDT |
| P4 | NOAA GML `co2_mm_mlo.csv` | 824 rows to October 2026; CORS open; the Maunakea note in the header |
| P5 | GitHub API, OpenSSL, Pro Git | the commit endpoint sends CORS, 60 requests an hour, and includes e-mails (to drop); fix commit `96db902…`; the blob id rule |
| P6 | NOAA `ghcnd-stations.txt`; the author's write-up on loading times | 11 441 526 bytes, CORS open; 63k items, 1 984 531 500 comparisons, about 6 min to 1 min 50 s |
| P7 | Rdatasets `DAAG/orings`; LHCb-PAPER-2012-041 | 23 rows, 7 flights with damage; the figure PDFs open |
| P8 | Rdatasets `UCBAdmissions`; LHC Higgs WG; PRL 117, 182002 | total 4526; the 13 TeV table opens; the inelastic cross-section paper (CC BY 3.0) |
| P9 | PDG; PRL 111, 222501; home.cern (CMS W mass); arXiv:2403.15085; EPAC96 | all open; the D⁰ mean life 410.3 ± 1.0 fs in the 2025 listing |
| P10 | NASA planetary and Jovian fact sheets; IPCC AR5 SPM; iminuit; Crossref (James and Roos 1975) | values as used in C7; the PDF opens; iminuit 2.33.0 on conda-forge |
| P11 | arXiv:1606.03833, arXiv:1606.04093; the ATLAS briefing; HEPData; arXiv:2103.11769, 2212.09152; arXiv:1109.4897; arXiv:1405.7808 | the four significances; "not confirmed by the 2016 data"; R_K 2022; OPERA's first and final numbers; the VELO at 7 mm |
| P12 | PMC6919963; reana-demo-root6-roofit; Met Office HadCRUT5; arXiv:1906.00489 | the paper's facts; the YAML's parts; OGL v3; ALEPH 1992–1995 at 91 GeV |
| P13 | arXiv:1912.09161, 2105.04031, 2412.05041, 2401.06630; info.cern.ch (http); the LS3 schedule; LHCb Pit 8 visits; the EGI 2024 report | about 500 GPU cards, 40 Tbit/s; HTTP 200 on http; LS3 from July 2026, Run 4 about June 2030; visits through CERN personnel |
| P14 | the challenge paper; ATLAS news; Hugging Face `Xenova/distilgpt2` | 1785 teams, 3.81; 84.9 MB with CORS, base model Apache-2.0 |
| P8 (W18) | Open-Meteo | CORS open, no key, CC BY 4.0, non-commercial use |

### 9.4 Recomputed in this session

- `D0_KPi.csv`: 91 583 rows; in 1840–1890 MeV/c²: 59, 613, 6 309 and
  56 577 of the first 100, 1 000, 10 000 and all rows; in 1845–1885: 52,
  536, 5 530, 49 253.
- Significances: p(3.9σ) = 4.81 × 10⁻⁵, p(2.1σ) = 0.0179, N = 375;
  p(3.4σ) = 3.37 × 10⁻⁴, p(1.6σ) = 0.0548, N = 167. 1 − 0.97725⁴⁵ = 0.645;
  1 − 0.99865⁴⁵ = 0.059 (for 40 bins: 0.60 and 0.053).
- Jupiter from Io, Europa, Ganymede, Callisto: 1.900, 1.899, 1.898, 1.898
  × 10²⁷ kg; Sun to Jupiter 1047.7.
- Bytes: 21.5 as float64 `4035800000000000`; 0.1 as float64
  `3FB999999999999A`, as float32 `3DCCCCCD`; −16.3 as float32 `C1826666`;
  1880.649 as float32 `44EB14C5` = 1880.6490478515625; "Žvėrynas" 10 bytes.
- Counts: 133 041 × log₂ = 2.26 × 10⁶; 133 041² = 1.77 × 10¹⁰; pairs
  8.85 × 10⁹; 18 halvings. Rutherford and Geiger: 2608 intervals, 10 097
  particles, 3.87 per interval, 0.516 per s.
- Comparisons of two numbers: neutron 4.04; CDF against CMS 5.37; ATLAS
  against CMS 0.34; the two 2012 masses 0.82.
- Base rates: 265 / 663 = 0.400; 2650 / 3030 = 0.875; 55.6 pb / 78.1 mb =
  7.1 × 10⁻¹⁰; 0.071 %.
- Others: Patriot 0.342 s; the pendulum 2.006 s; the half-life of a die
  3.80 rounds; 1 645 km: 5.5 ms one way in vacuum, 16.1 ms there and back
  in fibre (n = 1.468); L_xy = 193 µm; Adler-32 of `7.2\n` and `2.7\n`:
  `0x01D800A2`, `0x01CE00A2`; the two Git ids of C15; OKLab distances 0.038,
  0.069, 0.115.

### 9.5 Corrections this review suggests for the plan and the build design

1. **Michelson's reference value** (P9's opening number, the plan's 4.0
   row, `SystematicShift`). The arithmetic 59.9 km/s = 7.6 standard errors
   is right against c in vacuum. A critic recalls that the 100 values of
   `morley` are speeds measured in air and that Stigler (Ann. Stat. 5,
   1977) compares them with 734.5 on the data's scale. If so the distance
   is 117.9 km/s, 14.9 standard errors (recomputed), and the five
   experiments' comparison changes too. Not checked here: read Stigler's
   table before the number opens a lecture.
2. **The failure colour**: `--bad`, not `--warn` (S2).
3. **The NASA log**: 1 891 714 lines by the idea's count, 1 891 715 in the
   build design; the data script settles it. The file is also served over
   https.
4. **HadCRUT5**: version 5.2.0.0; the licence is verified (OGL v3) with its
   acknowledgement line; GISTEMP still to verify.
5. **No beam in autumn 2027**: a "live LHC status" moment would show a
   shutdown; W14 uses it.
6. **info.cern.ch** answers on http only; link `http://`.
7. **P6 counts**: say "pairs" with 8.85 × 10⁹ and "N²" with 1.77 × 10¹⁰.
8. **Photographs from CDS**: the rule of S7, for every deck.
9. **Windows on the D⁰ mass**: three are in use (1840–1890, 1841–1889,
   1846–1884); keep one in the 2027 data script.

### 9.6 Not checked at all

- Shannon's 1948 and 1951 papers (C18): no source was opened.
- GAO's appendix table (687 m) and the Ariane report's 37 s: the PDFs are
  scans; read by eye.
- Weste and Harris (28 transistors per full adder): a printed book.
- The PC Gamer article's details (C9): only its status was checked.
- The 2012 Higgs masses, the 2015 and 2019 pentaquark significances, R_K's
  2021 value, the Z mass, the PDG's neutron-lifetime average, the two LHC
  cross-sections, the CMS luminosities: quoted from memory or secondary
  pages; each is read in its paper or the PDG when its slide is written.
- The NASA log's counts (C2): made by the idea's author on 17 Dec 2026 and
  not repeated in this session.
