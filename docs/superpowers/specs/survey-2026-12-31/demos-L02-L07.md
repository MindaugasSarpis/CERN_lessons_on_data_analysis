# Demo survey, Lectures 2–7 (31 Dec 2026, read-only reviewers, Opus medium)

Proposals only; the lecturer has not chosen. Line numbers refer to the decks at blocks-2027 f2144c5.

## 02 Inside a Computer — 8 demos (BitBulbs, GateAdder, FloatBits, FetchExecute, SeekRow, LogAxes, MemoryScale, RowsTimesBytes); 126 min
Dry: "The Main Parts of a Computer" → "The Adder … Counted in Transistors" (712–817, two clips + two static figures); "The Clock and the Cores" (870); "A List Holds Addresses…" → "The Memory of the List…" (958–996); the OS run "What the Operating System Does" → "Where the Bytes of the Table Go" (1405–1531, ~13 min; its process tables still *to record*).

| Pri | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | A List Holds Addresses, an Array Holds the Values (958) | slider 1 → 91 583 masses, toggle list/array: 8-byte address cells pointing to scattered 24-byte objects vs one block of 8-byte cells; 2 998 976 vs 732 744 bytes, 32.7 vs 8 bytes a mass; room predicts the ratio (~4×) | ListArrayMemory (new) | static figure 958 | +0.5 |
| A | Switches in a Row Make AND… (777) + transistor count (793) | click two transistor switches in series/parallel → AND/OR lamp; "build" stacks XOR 20 → half adder 26 → full adder 58 → 8 columns 464; 4004 (2300 ≈ 5 adders), M2 Pro (40 billion ≈ 86 million adders); room guesses 86 million | SwitchGates (new) | 777 + FormulaSteps 793 | +1 |
| B | The Clock and the Cores (870) + Toy CPU QuickCheck (892) | cores slider 1 → 12 splitting 274 749 ticks (0.09 ms) with a start cost per core; predict 12 cores (anticipates L13) | REUSE ProcessOverhead | 870 | +1 |
| B | Two Programs Open the Same File (1446) + Where the Bytes Go (1500) | click open in editor/spreadsheet/Python: one copy on disk, one per process in RAM, measured sizes (needs the *to record* numbers) | FileInMemory (new) | QuickCheck 1446 + table 1500 | +0.5 |

## 03 The Command Line — 6 demos (PathWalk, TextBytes, GrepLines, PipeStages ×2, TallyChart); 125 min
Dry: "Read the Prompt" → "The Words of wc -l" (181–342); "What the Shell Replaces", "Read an Error Message" (408–492); "Read the Two Ends of a File" → "Standard Input" (512–663); hand checksum (696–771, three FormulaSteps); "awk: the Fields…" (1289–1369); "Exit Status" → "The Checksum Line Stops…" (1673–1790).

| Pri | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | A Script Without set -e Runs On… (1722) + The Checksum Line Stops… (1760) | rebuild.sh line by line, toggles set -e, address (Jul95/Jul96/Aug95), shasum line; Step shows each $?: curl 404 → 22, stale `14926 13/Jul/1995:09` with $? 0, or a stop; Aug95 `6321 31/Aug/1995:11` or FAILED $? 1 | ScriptRun (new) | 1722 + 1760 | +1 |
| A | The Checksum of the Whole File: SHA-256 (796) | after the swap demo: 6245 → 6254 keeps byte sum 210, SHA-256 changes ~half its 256 bits; room guesses how many of 64 hex digits change | REUSE TextBytes (+ sha256 readout in mode="sum") | static 796 | +1 |
| A | What the Shell Does with a Line (222) | room types a line (`wc -l data/raw/jul95.log`, `ls data/raw/*`), steps six stages: split, expand `*`, PATH lookup (/usr/bin/wc), run, print, $?; predict word count | ShellLine (new) | 222 + 408 | +1 |
| B | awk: the Fields of a Line… (1289) | pick line 1 or 1 421 675; fields boxed and numbered from both ends (NF = 10; $NF, $(NF-1)); $9 or `cut -f9` shows the empty field | FieldSplit (new) | magic-move + figure | +0.5 |
| B | Output and Errors Are Two Streams (590) + Standard Input (627) | toggles `>`, `2>`, `|`: first.txt 87 bytes, none.txt 0, error on screen | StreamTaps (new) | 590 + figure 627 | +0.5 |

## 04 Python and Environments — 5 demos (AverageWithMark, TraceLoop ×2, RiseStep, TracebackSteps ×2; SmoothingWindow in Curious); 117.5 min (most room)
Dry: "A Typed Command Starts Python" → "for: Once for Each Item" (185–433, mostly magic-move code); "Read a File Line by Line" → "825 Months in Rows of Twelve" (610–778); "Where import Looks" → "An Environment" (1204–1272).

| Pri | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | Where import Looks (1204) + An Environment (1254) | shelves: script folder, standard library, the env's packages; room types `import co2` / `math` / `numpy`, switches base / analysis / after `conda install` (115 packages); marker searches in order → module or ModuleNotFoundError; second row for `python` on PATH | SearchOrder (new) | figures 1204 + 1254 | +1 |
| A | Text Is Not a Number: float() (323) | two fields of the 1974 line as str or float, press `+`: `'330.20' + '330.45'` → `'330.20330.45'`, floats → 660.65, str + int → TypeError | PlusTypes (new) | 323 | +0.5 |
| B | Read a File Line by Line (610) + Skip # (646) | pointer walks NOAA lines: `#` skipped, `year` header lights ValueError, list counter → 825 | FileLines (new) | 610 + 646 | +1 |
| B | 825 Months in Rows of Twelve (749) | drag index 0 → 824 over rows of twelve; readout year/month (March 1958 = 0); predict January 1974 | MonthGrid (new) | FormulaSteps | +0.5 |
| B | A Package: Files, a Version and What It Needs (1219) | `conda install uproot` unfolds 7 named needs into 21 packages (29.5 MB); guess the count | DependencyTree (new) | table | +0.5 |

Weak: 04 AverageWithMark (77) already shows `8 0.33`, so TraceLoop "with the if" (596) repeats it → drop the script button from the opening. 04 TracebackSteps case 2 (1333): two clicks in 3.5 min → let the room choose "edit the script" / "install into the env", rerun. 03 PipeStages second use (1250) repeats 1162 → open on the UTC switch, ask the new busiest hour (13 → 13:00 UTC).

## 05 Git and GitHub — 6 main demos (DiffHunks ×2, CommitId, GitPlaces laptop, PushOrder, CommitGraph fork) + 3 in Curious; 120 min
Dry: "The Branch main Moves" → "push" (597–699); "restore" → "revert" (719–822); "A Merge Conflict" → "A Merge Has Two Parents" (1089–1164); "Who Changed Line 7" → "… ROOT" (1408–1578).

| Pri | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | The Branch main Moves with Each Commit (597) | Curious demo into the main part: room says the parent before each commit (`f89c96f`, `2e63716`, `ad42fb5`), main moves; keep its revert press for the revert slide (`007e2ba`) | REUSE CommitGraph stage="alone" | viz_p05_branch.svg | +0.5 |
| A | A Merge Has Two Parents (1140) | predict parents: Tomas `983a52e`, Smiltė `2e9914a`, merge `027d3e9` "2 parents", `log --graph` under | REUSE CommitGraph scene="shared" | viz_p05_merge.svg + v-click | +0.5 |
| A | A Merge Conflict (1089) | Smiltė edits README line 3; room drags Tomas's edit to line 1/2/3/7, predicts auto-merge or conflict; line 3 → `<<<<<<< HEAD / ======= / >>>>>>> 983a52e` | MergeOrConflict (new) | magic-move + v-click table | +1 |
| B | Who Changed Line 7 of the Raw Table (1408) | click any of 13 lines of co2_2024.csv → blame (commit, author, date, message); guess which line has a second author: 7, `2bf681e` Tomas | BlameLines (new) | magic-move + table | +0.5 |
| B | A Remote Is a Second Copy (653) | Curious demo up: predict GitHub after commit and after push: 3 commits, `* [new branch] main -> main`; doubles as the fallback if the live push fails | REUSE GitPlaces stage="github" | two static SVGs | +0.5 |

Optional: Find the Commit by Halving (Curious, 1638) static; HalvingSearch (deck 12) could step 8 ✓, 12 ✗, 10 ✓, 11 ✗.

## 06 Data Visualisation — 6 demos (TallyByKey, BinWidthExplorer, CountAgain, BubbleChart, PaletteHeatmap, TurningSurface) + AxisStartBars; 123 min
Dry: "The Spread of 200 Counts" → "A Pull" (403–531); "Axis Labels" → "Same Parts on LHCb" (539–665); "Median and Quartiles" → "Yearly Mean on a Time Axis" (999–1139); "Tufte's Lie Factor" → "A Line Through 36 Days" (1208–1364).

| Pri | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | A Pull (494) | histogram of 1500 drawn days with its pull panel, live count within 1 / 2 bars (draw 1: 26 and 37 of 37); "draw again": 2.7-bar bins happen (157 of 200 draws); toggle "expected from 1900–1915" / "shifted 1 °C" → pulls past 2 | PullPanel (new, DemoPlot + p07_draws) | viz_p07_pull.svg + FormulaSteps | +1.5 |
| A | r: How Near the Points Lie (1089) + Anscombe (1111) | drag one point of the 11-point Anscombe table, r (0.82) and side counts update; step the four tables, r stays 0.82 | DragOneR (new) | 2 SVGs + Anscombe SVG | +1 |
| B | The Box Hides the Two Peaks (1044) | toggle box → strip → histogram; predict peaks the box shows | BoxStripHist (new) | 3-panel static | +0.5 |
| B | Ice Days as Circles Sized by Radius (1233) | radius ∝ days vs area ∝ days, 2005 (65) vs 2007 (46); estimate by eye; 1.41 vs 2.0, lie factor 2.4 | CircleScale (new) | 2-panel static | +0.5 |
| B | Counts from 1 to 2016 on a Logarithmic Axis (615) | linear ↔ log; can the single 35.4 °C day be seen? | REUSE LogAxes (line mode) | viz_p07_log.svg | +0.5 |

Weak: PaletteHeatmap only switches palettes → ask the room to read one week under rainbow, then viridis, show the true value. TurningSurface uses Maunga Whau, not the lecture's data, nothing to predict → ask where the 190 m top is before "map".

## 07 Describing Data and Probability — 8 demos (FiveChecks, MissSquares, FourDraws, MeanMedianDrag, CountsTable, NaturalFrequencies, TwentyLooks, SimpsonSplit); 123 min
Dry: "A Number for Each Bird: i" → "How Far Each Bill Lies" (238–374); "The Side of a Square: √" → "The Median" (441–588); "Three Species as Shares" → "Two Columns Counted Together" (723–808); "Independent Events" → "Probabilities Multiply" (973–1033); "r Read on Two Scatter Plots" → "Flipper Length" (1254–1414).

| Pri | Where | Proposal | Component | Replaces | +min |
|--|--|--|--|--|--|
| A | Bill Depth Against Bill Length, by Species (1343) | predict sign of r for all birds (−0.24), toggle by species: Adelie +0.39, Chinstrap +0.65, Gentoo +0.64; then species means | SplitScatter (new) | 3 click-swapped SVGs | +0.5 |
| A | The Bills Within One s of the Mean (558) | slider k·s around 43.92 mm on 342 bills; guess share within 1 s: 204 (0.60); 2 s: 336 (0.98) | SpreadBand (new) | viz_p08_bill_hist_sd.svg | +0.5 |
| B | One Bird Drawn at Random, 1000 Times (764) | draw 1, 10, 1000 (seeded); running Adelie share → 0.438 vs 152/344 = 0.442; predict after 100 (45) | DrawShare (new) | 3 SVGs | +0.5 |
| B | Independent Events: Sex and Species (973) | sex × species field: female share ~0.50 per species (73/146, 34/68, 58/119); click Biscoe: P(Gentoo) 0.36 → 0.74 | REUSE CountsTable (new field) | two static tables | +0.5 |
| B | r Read on Two Scatter Plots (1254) | click a point, same-side counts (297/45) beside r = +0.87; only with SplitScatter | REUSE SplitScatter | static SVG | +0 |

Weak: none; move MeanMedianDrag's "quartiles and whiskers" press onto the percentile slide (612) instead of the static box SVG.
