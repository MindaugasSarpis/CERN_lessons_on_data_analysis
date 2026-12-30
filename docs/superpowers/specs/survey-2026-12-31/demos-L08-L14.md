# Demo survey, Lectures 8–14 (31 Dec 2026, read-only reviewers, Opus medium)

Proposals only. Line numbers refer to the decks at blocks-2027 f2144c5. Weak-demo lines for 11–14 come from reading, not from running check-demos.

## 08 Uncertainty of a Measurement — 8 demos (PoissonCounts, PropagateBand, GaussianAreas central, AddInSquares, MeanSpread random/band, IntervalCoverage, BlockMeans); 122.5 min
Dry: "The Distance from the Centre in Widths: z" → "The Gaussian Curve and the Height of Its Top" (491–677, 5 static, ~11 min); "Independent Uncertainties Add in Squares" → "The Mean of N Measurements: s ÷ √N" (817–942, ~9.5 min); "The Difference of Two Measured Numbers…" → "Two Measurements of One Quantity, Combined" (1203–1368).

| P | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | "The Histogram at the Centre…" 532 | drag a marker over the Michelson histogram (bins 50 km/s), read z: 1070 → +2.75, 620 → −2.94; guess the height one width out; press: e^(−z²/2) = 0.607, 0.135, 0.011; drag σ 50 → 150; at 79.0: 25.2 / 15.3 / 3.4 / 0.28 per bin vs counts 28 / 12, 10 / 1, 3 / 1, 1 with √n bars | REUSE GaussianAreas, new mode="height" | histogram slide + "Heights as Powers of e" + "Centre μ and Width σ" (6 min) | −1.5 |
| A | "Two Measurements of One Quantity, Combined" 1337 | ATLAS 126.0 ± 0.57, CMS 125.3 ± 0.64 as bands; predict whether the combination is narrower than both; 125.69 ± 0.42; drag CMS σ: equal σ → σ ÷ √2; CMS σ 2.0 → 125.95 ± 0.54; drag CMS value: z = 0.8 | CombineTwo (new) | combination slide (2.5 min) | +1 |
| B | "What an Error Bar Shows" 344 | second PoissonCounts with :bars and syncId; guess how many of 12 bars reach the line: 8 of 12, set 2: 10 of 12 | REUSE PoissonCounts | static figure (2.5 min) | −0.5 |
| B | "The Share of Cases Beyond \|z\| = 1, 2, 3" 1233 | two halves of the tape at z = 2.8 as a two-sided tail, 0.5 % | REUSE GaussianAreas mode="tail" | table slide (1.5 min) | +0.5 |

Weak: PropagateBand shows an abstract 1/x → put the Rutherford rate and the mean interval on the axes, guess the ± before the nudge.

## 09 Fitting by Gradient Descent — 10 demos (MissSquares, SecantTangent, DescentSteps, DescentValley, LineDescent, SlopeChi2 ×2, StartYear, PolyDegree, LogAxes); 132 min
Dry: "The Line f(x) = a x + b…" → "The First Step of the Line, in Numbers" (599–786, ~16.5 min); "The Ten Yearly Means…" → "χ² Around the Mean" (975–1105, ~11.5 min); "The Misses of the 1881–2024 Line, in Order" → "What the ± Does Not Cover" (1291–1353).

| P | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | "The Misses of Two Trial Lines" 631 | predict smaller S: A (a 0, b 8) or B (0.2, 7.5); A S = 5.11, B 6.28, B's 2021 square 2.73; hold b = 8, drag a to the cut's lowest point a = 0.036 | REUSE FitLine (S label, σᵢ = 1, no χ² this early) | "Two Trial Lines" + "S Nudged Along a" (4.5 min) | −1 |
| A | "The Map of S over a and b" 751 | DescentValley at steps = 0: which way is downhill from (0, 8)? arrow 20.30 along a, 0.65 along b | REUSE DescentValley | static map (2.5 min) | −2.5 |
| B | "A Miss Counted in Error Bars: the Pull" 1030 | click a year → its pull (2024: +1.13); predict χ² flat 9.75, best 8.00 | REUSE FitLine (σᵢ = 0.724) | "Pull" + "χ²: the Squared Pulls, Added" (4.5 min) | −1.5 |

Weak: DescentValley and LineDescent back to back show the same descent twice → one slide with both, syncId (−3). Table on "One Step Downhill, in Numbers" (458) repeats DescentSteps' 7.476, 7.971, 8.070 → cut (−2). "The Misses of the 1881–2024 Line, in Order" (1291) repeats StartYear's pull strip → cut (−2). All changes: 132 → ~122 min.

## 10 A Signal on a Background — 6 demos (CandidateCount ×2, GaussianAreas tail, PeakFit, BumpHunt, ClosureTest; PeakValley in Curious); 120.5 min
Dry: "The Signal Window and Two Sidebands" → "The Yield from the First 200 Candidates" (187–281, ~9 min); "A Model in Two Parts" → "One Step Downhill in μ and σ" (535–677, ~12.5 min); "The Fitted Mass Under 120 Selections" → "Two Results Corrected After Publication" (916–1120, ~25 min, one room activity).

| P | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | "The Fitted Mass Under 120 Selections of Rows" 916 | pairs choose cuts on PT, IPCHI2, TAU (6 × 5 × 4) and read the fitted mass ± and its distance from the world average; task: find one that agrees; 1.2 to 5.5 standard errors below; press: all 120, 70 within 1σ of 1864.47, 116 within 2σ; leads into "What Is Fixed Before the Window Is Opened" | SelectionScan (new, from the 120 stored fits) | static figure (2.5 min) | +1 |
| A | "Cross-Check: Another Range, Bin Width and Background Shape" 1074 | predict which moves more against its ±, mass or yield; five toggles redraw fit and pulls; yields 20 993 ± 276, 20 653, 21 017, 19 898, 21 583 (spread 1685 ≈ 6 ×); mass moves 0.05, half its ± | REUSE PeakFit, new variants toggle | table (3.5 min) | 0 |
| B | "Background Alone, Counted 305 Times" 305 | "next block of 300 rows" drops each upper-sideband count into a histogram; guess share within 43.6 ± 6.6: 211 of 305, 69 % vs 68.3 % | BlockCounts (new) | static figure (2 min) | +0.5 |
| B | "The Background Part: a Straight Line" 553 | PeakFit in stages: line alone (pulls show the peak), then the Gaussian | REUSE PeakFit, new stage prop | "Background Part" + "Peak Part" (4.5 min) | −1.5 |
| B | "The Signal Window and Two Sidebands" 187 | drag the window's half-width on 91 583; predict yield and z when widened or a sideband pushed into the peak | REUSE CandidateCount, draggable window | part of 187–220 (3.5 min) | +0.5 |

Weak: PeakFit has five sliders and no question → open on the background-only stage, ask where the pulls will be before the Gaussian.

## 11 Reproducible Workflows and Tests — 6 demos (TextBytes, TwoTeams ×2, StaleChain, KnownAnswerTests, VersionOnDate); main part ~118–124 min
Dry: "The Yearly Tables…Drop" → "A Script for the Chain" (295–531); "The Size of the Difference…1.0475" → "A Test That Cannot Fail" (772–848); "An Environment Made from the File Alone" → "A Result Tried in Another Folder" (1111–1234); "FAIR" → "Grades with Student Numbers" (1280–1372).

| P | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | The Seed of a Step That Draws at Random 582 | "run" draws 56 of 56 years with replacement, fits 1000 slopes, prints first years, ±, short sha256; seed off / 2027; unseeded runs 0.0103, 0.0097; seed 2027 → 1976, 1995, 1970, 0.0094, same checksum; seed 1 → 0.0098 | SeededDraws (new) | click table | +1 |
| A | The Size of the Difference… 772 + Compare Within a Tolerance 788 | drag a tolerance on a log axis 10⁻¹⁸ → 1; marks: rounding miss 2.2×10⁻¹⁶, N−1 bug's miss 0.35; lights test(right mean), test(N−1 mean); pick one that passes the right code and stops the bug; 0.0001 °C printed digit marked | ToleranceWindow (new) | tolerance figure + FormulaSteps (keep monaco cell) | 0 |
| B | An Environment Made from the File Alone 1111 → A Result Tried… 1219 | tick files into Git and packages into environment.yml, "clone and rebuild": stops at first missing piece (ModuleNotFoundError: matplotlib; results/ not committed is fine); all ticked: 7 tests passed, 63f5d02d… | FreshClone (new) | "What Goes into Git" + "Another…" table (keep live slide) | +1 |
| B | What Counts as Personal Data 1306 | toggle age, postcode, sex on a class list; counter of unique rows; needs a real/published distribution (Sweeney 87 % is in Curious) | SingledOut (new) | "Grades…" QuickCheck | +1 |

Weak: the two TwoTeams slides (432, 1403) ~960 lines apart, same visual → the second could open on the difference view with starts 1970–2000 set (−1).

## 12 Algorithms and Data Structures — 7 demos (HalvingSearch ×2, HashBuckets, TallyByKey, SortSteps ×2, SortedShare, CostCurves; SortSteps insertion in Curious)
Dry: "What an Algorithm Is" → "Halving in Python" (81–331); "Comparisons…Triangle" → "Merging Two Sorted Lists" (945–998); "The Run Time…4000" → "A List Twice as Long" (1253–1292).

| P | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | The Largest Number 103 → The Steps of a Scan 202 | step through 22 LH elevations, pointer, `largest`, `steps` → 168 (DUKSTAS) in 21 steps; "find": name a station, predict steps; Vilnius at 41 656 of 133 041; absent id costs 133 041; average (1+N)/2 = 66 521 | REUSE TraceLoop (mode="max" / "find") | 4 slides | −2 |
| B | Many Lookups: a Scan Each, or a Sort First 1095 | slider k 1 → 2000, bars k × 66 521 vs 2 096 728 + 18k; predict crossover: 32; at 2000 scans total 169 004 756 (597 absent) | LookupBreakEven (new) | FormulaSteps + table | +1 |
| B | The Run Time for 133 041 Ids 1253 | replay recorded runs 4000 (0.14 s), 8000 (0.63 s); predict N = 133 041: 155 s by N²; selection vs merge side by side | TimeOnN (new) | FormulaSteps | +1 |

Weak: "Merging Two Sorted Lists" (982), eight static SVGs then SortSteps merge right after → drop, or open SortSteps merge at the last merge of two sorted halves of 4.

## 13 From a Laptop to the Grid — 6 demos (RateFunnel, TriggerCut, PairSum, ProcessOverhead, AmdahlLaw, PacketRoute; TriggerCut view z + MemoryScale in Curious)
Dry: "A Laptop CPU…" → "The Trigger Chains" (169–287); "The Cut at 6000…Four Counts" → "Kept Share…at Five Cuts" (381–548); "What a Batch System Does" → "One LHCb Collision…to a Plot" (1169–1260).

| P | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | Kept Share, Efficiency, Purity and z at Five Cuts 529 | drag the PT cut, live kept share, efficiency, purity, z, ±; predict largest z (3750, z = 95.7), purest (7000), smallest ± (3000); answers the "disk holds 20 %" question | REUSE TriggerCut view="z" (from Curious into main) | table | +1 |
| A | What a Batch System Does 1169 + The Job Goes to the Data 1223 | split a job into N across sites, toggle data-to-job / job-to-data; bars queue + transfer (size ÷ bandwidth + RTT) + compute; job script of a few kB < 1 s vs 1 PB at 100 Gbit/s in 22 h; 3.9 MB at 42 ms and 100 Mbit/s | JobToData (new) | batch figure + job-to-data figure | +1.5 |
| B | Four Kinds of Chips 230 + Which Chip for Which Work 254 | 91 583 candidates through a PT cut on CPU cores, GPU lanes, FPGA pipeline; toggle same step / branchy chain; needs sourced chip numbers | ChipLanes (new) | two tables | +1 |

Weak: RateFunnel opens on ATLAS in an LHCb lecture → open on experiment="lhcb", ATLAS second.

## 14 Machine Learning — 7 demos (ThresholdCounts ×2, PerceptronPlayground, NextWordCounts, WordLists, AttentionLines, SoftmaxTemperature; NudgeChain + ROC in Curious)
Dry: "The Share of Signal per 10 GeV" → "One Neuron on All 30 Columns" (323–765, ~25 min of figures and FormulaSteps); "A Chat Assistant" → "What the Classifier at 100% Learned" (1341–1580, except SoftmaxTemperature).

| P | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | The Share of Signal per 10 GeV 323 + From a Step to the Sigmoid 397 | nine bin shares (0.59 … 0.09) as dots; drag w₁ and b, the sigmoid moves, readout mean loss; "cut at 30 GeV" shows the step: share 0 at 50–60 GeV where rows say 0.28; predict where ŷ = 0.5; row 100000 → 0.343 | SigmoidShares (new) | 2 slides | +1 |
| A | The Mean Loss, Pass by Pass 656 + Mean Loss and Rows Right 698 | 1 / 100 / 20 000 passes: boundary moves over the ATLAS scatter, loss falls from 0.693, rows right rises; "rescaled" switch: raw GeV 0.5759 → 0.5701 after 20 000, rescaled w₁ = −0.907, w₂ = 0.451, b = −0.800; predict which trains faster | REUSE PerceptronPlayground (train mode + loss trace) | 2 figure slides | +1 |
| B | The Loss Has a Slope at Every b 561 | drag b over the first eight rows: wrong-count jumps (3 at b = 0.9), flat between; mean loss bends smoothly | CountVsLoss (new) | figure | +0.5 |

Weak: ThresholdCounts with Weight (864) crams three points → split the 0.41 point, or show N_sig/√N_bkg only before "add Weight".
