# Build brief · P5 · Git and GitHub, Alone and Together

Date: 17 December 2026; revised the same day after the critic's review (18
issues; what was done with each is in section 8), and again the same day
for the ten cross-course coherence fixes (what each changed here is in
section 9; the practice script is now written in P4's constructs, so every
id after the first is new). Branch `ff2027`. Planning
only: this file changes no deck, page, component or script. Written from
`docs/superpowers/specs/2026-12-17-course-2027-build-design.md` (sections 2,
3, 6, 7, 9, 11), `docs/style-guide.md`, the 2026 deck
`lectures/content/slides/06_Version_Control.md` and the delivery log (27 Oct
2026: "L6 was too difficult. Carefully explain how add, commit, push works.
What it does. Ways of collaborating - same repos and pull requests from
forks").

Marks on numbers: **(computed)** = computed in this session on 17 Dec 2026
from the file at its public address, from GitHub's or CERN GitLab's public
API, or by a dry run of the practice repository; *verify* = to recompute
when the deck is built; *to record* = the output of a real run the builder
makes. The dry run was made three times: first with Git 2.47.3, then with
Git 2.56.1 from conda-forge (Linux), the build closest to what the 2026
room installed (2.56.0), and a third time with 2.56.1 for the coherence
pass: with the old script it reproduced the second run's 13 ids exactly,
then it was run with the script of 1.1 B in two folders and gave the same
13 ids twice. Every id of the practice repository below is from that third
run (computed). The build script fixes its own ids and every slide takes
them from it.

**Changed in the deck on 22 December 2026**, after the course review
(`2026-12-22-course-2027-review.md`, items 5.1 to 5.3); the slide list
below keeps its first numbering. "Parent" is defined on slide 17, "branch"
on `main` on a new slide before the log (figure `viz_p05_branch`); the
merge conflict is followed by a new slide, "A Merge Has Two Parents"
(`viz_p05_merge`); slide 26 finds the commit to revert with `git log
--oneline -3` and `git show --stat`; the quick check of slide 37 is cut,
since the demo before it asks the same. From slide 21 on the deck's
numbers are one higher than here. 119.5 minutes.

## 1. Header

| | |
|--|--|
| Week, title | P5 · Git and GitHub, Alone and Together |
| Slug, source | `05-git-and-github`, `lectures/content/slides/05_Git_and_GitHub.md` |
| Manifest | `"style": 2027`, `"timing": "notes"`, `"seminar": 5`; cover `aims`: `reproducibility`, `data-and-files` (two of the four keys of the shared manifest brief) |
| Budget | 117.5 min on the main path by the notes, timed on the shared timing convention (section 7), 50 slides (skip list: 111.5 min) |
| Sections | Keeping a **History** (44.5 min), **Undoing** (15), Working **Together** (38.5), Questions a History **Answers** (10.5); the opening is 9 |
| Design's two parts | Alone = the opening and sections 1 and 2 (68.5 min; the design gives 62). Together = sections 3 and 4 (49 min; the design gives 50). A shorter block takes Alone by itself, or both in order. Together is not taught without Alone: it uses add, commit and push, parent and branch, the practice repository of slides 7 and 8 and the two copies of slide 9. A block that must start at section 3 opens with a recall of about 7 min: slide 8, "The Branch `main` Moves with Each **Commit**" (slide 21 of the deck) and the For the Curious slide "Where the Change Is After Each **Step**" (59). Neither part needs physics |

50 slides, inside the design's 50 to 62 (section 2 of the design, as the
coherence pass set it).

### 1.1 Data sets

**A. The history of ROOT** (for reading; nobody in the room clones it).

| Row of the data card | Content | Status |
|--|--|--|
| What | every change to the source of ROOT, CERN's data-analysis framework, since 16 May 2000 | computed |
| Who made it | the ROOT team at CERN and its contributors; 718 authors by GitHub's count (anonymous ones included) | *verify* (the count and the wording) |
| Address, licence | `github.com/root-project/root`, LGPL 2.1 or later (file `LICENSE`) | computed |
| Columns, size | one commit = id, author, date, message, lines changed; 99 811 commits on `master` on 17 Dec 2026; 1.6 GB on GitHub; 1645 forks | computed (API); `git rev-list --count master` on a clone *verify*; grows by about 10 a day |
| How it marks what it does not know | a change that was never committed is not in it; the oldest commit names its author "Unknown Author" | computed |
| One row, verbatim | `cc20cb7 [core] Fix Y2038 overflow in TTimeStamp` (as `git log --oneline` prints it on the clone) | computed; id length *verify* |

More numbers of A, all computed today (GitHub's API) unless marked:

- First commit: `16d6408`, 16 May 2000, 17:00:58 UTC, author "Unknown
  Author", message "New repository initialized by cvs2svn." 9710 days to
  16 Dec 2026: 10.3 commits a day.
- The commit read in the opening: `cc20cb7f84fae10b9cbf67d9c2459b105a0d3270`,
  author Robert Hatcher, committer GitHub, Tuesday 15 Dec 2026, 10:12:27 UTC
  (the zone `git show` prints: *verify*), one parent, `25e9e46`. Message
  "[core] Fix Y2038 overflow in TTimeStamp" with four bullet lines
  ("TTimeStamp: fix year-2038 overflow", "TTimeStamp: fix leap days before
  1970", "TTimeStamp: fix spurious "mktime returned -1"", "add unit
  tests"). 4 files changed, 271 insertions, 35 deletions:
  `core/base/inc/TTimeStamp.h` (+19 −9), `core/base/src/TTimeStamp.cxx`
  (+47 −26), `core/base/test/CMakeLists.txt` (+2 −0),
  `core/base/test/TTimeStampTests.cxx` (+203 −0, new).
- **When the change was written and when it entered `master`:** written 11
  to 14 December (first commit of the branch `bb5f057`, 11 Dec, 20:18 UTC;
  last `2e0f1ad`, 14 Dec, 16:28 UTC); in `master` since 15 December, 10:12
  UTC. The date `git show` and `git blame` print is the 15th, the time of
  the squash. Every slide that gives "when" gives both.
- The line: line 55 of `core/base/inc/TTimeStamp.h`, `Int_t  fSec;` became
  `Long64_t fSec;`. The first changed block of the file, verbatim (header
  `@@ -52,8 +52,8 @@`; two lines removed, two added, the second pair
  differing only in its spaces):

  ```text
   private:
  -   Int_t  fSec;      // seconds
  -   Int_t  fNanoSec;  // nanoseconds
  +   Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow)
  +   Int_t    fNanoSec;  // nanoseconds
  ```

  Line 2 of the same file reads `// Author: R. Hatcher   30/9/2001`.
  14 commits changed the file at this path (since 3 April 2008; `--follow`
  *verify*).
- The overflow: 2³¹ − 1 = 2 147 483 647 s; 2 147 483 647 ÷ 86 400 = 24 855
  days, remainder 11 647 s = 3 h 14 min 7 s; 1 January 1970, 00:00:00 UTC
  plus that = 19 January 2038, 03:14:07 UTC; one second later a 32-bit
  count reads −2 147 483 648 s = 13 December 1901, 20:45:52 UTC. A 64-bit
  count holds 2⁶³ − 1 s, about 292 billion years.
- The pull request: `github.com/root-project/root/pull/24588`, "[core] Widen
  TTimeStamp::fSec to Long64_t to fix the year-2038 overflow", from branch
  `rhatcher/fix_year_2038` of the fork `nusense/root` into `master` of
  `root-project/root`. Opened 11 Dec 2026, 21:22 UTC, with 3 commits. 12 Dec,
  12:08: the reviewer (`jblomer`) "Yes, please add the unit test to the PR."
  14 Dec, 15:07: one comment on one line, "Split in multiple lines."; 15:16:
  "LGTM, waiting for the unit tests before approval."; 19:06: approved, with
  the note "Should be a squash merge". Checks: 3869 tests, 75 886 runs,
  0 failed. Merged 15 Dec, 10:12 UTC by the reviewer: 7 commits on the
  branch became the one commit `cc20cb7` on `master`. Open for 3 d 12 h
  50 min, written "3 days 13 hours" on every slide and note; 2 d 21 h
  44 min from opening to approval ("2 days 22 hours").
- The seven commits of the branch: `bb5f057` (11 Dec, 20:18), `a75463c`
  (20:52), `b70138c` (21:06); on 14 Dec `138c42e` "add unit tests" (15:51;
  2 files, 205 lines added: the new test file 203, `CMakeLists.txt` 2),
  `0769ce4` "spline long line" (16:12), `f8dd03b` "split long line" (the
  same author time, committed 16:25: by its dates the same commit with its
  message corrected; *verify* on a clone), `2e0f1ad` "update commit
  message" (16:28). **`2e0f1ad` has two parents**, `f8dd03b` and
  `0769ce4`: the branch itself holds a merge commit, which changes no
  line. The branch left `master` at `e9d8214` (10 Dec, 19:39 UTC); 54 other
  commits entered `master` between `e9d8214` and `25e9e46`.
- Halving (For the Curious only): 99 811 → 49 906 → 24 953 → 12 477 →
  6239 → 3120 → 1560 → 780 → 390 → 195 → 98 → 49 → 25 → 13 → 7 → 4 → 2
  → 1: 17 halvings; 2¹⁶ = 65 536 is fewer than 99 811, 2¹⁷ = 131 072 is
  more. (The design's "about 16 tests for 60 000 commits" was an estimate
  before the count.)

Recount on the day the deck is built, and print the date of the count on the
slide. If the lecturer prefers another pull request, the test for a
replacement is in section 7.

**B. The practice repository `co2-2024`**, built on the slides.

| Row of the data card | Content | Status |
|--|--|--|
The card of slide 7 is the shared entry `co2-mlo` of `datasets.json`,
written once by the shared datasets brief from P4's entry: its common rows
(maker, address, licence, size, mark) read the same in P4 and here; this
deck adds only its two per-deck fields.

| Row of the data card | Content | Kind, status |
|--|--|--|
| What | the twelve monthly mean CO₂ concentrations of 2024 at Mauna Loa, a nine-line script that averages them, a README | this deck's title line; computed |
| Who made it | C. D. Keeling, Scripps Institution of Oceanography, March 1958 to April 1974; NOAA Global Monitoring Laboratory since May 1974 (the file's header) | common row of `co2-mlo` |
| Address | `gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv` | common row |
| Licence | "made freely available to the public and the scientific community" (the file's header, as P4 quotes it); NOAA asks for a citation | common row; the citation text is P4's *verify* |
| Size | 865 lines: 40 starting `#`, 1 header, 824 months (March 1958 to October 2026); 38 821 bytes | common row (P4, computed) |
| How it marks "unknown" | `-1` in `ndays`, `-9.99` in `sdev`, `-0.99` in `unc`; never in `average` | common row (P4, computed); none falls in the twelve rows used here (each month has 18 to 29 measured days) |
| `columns_used` | `year`, `month`, `average` of the twelve rows of 2024, saved by a spreadsheet set to Lithuanian as `month;co2_ppm` (`;` between columns, a decimal comma): 13 lines, 194 bytes | per-deck field; computed, the export made for real when built |
| `row_verbatim` | `2024-06;426,91` | per-deck field; computed |

The table, `data/raw/co2_2024.csv`:

```text
month;co2_ppm
2024-01;422,80
2024-02;424,55
2024-03;425,38
2024-04;426,51
2024-05;426,90
2024-06;426,91
2024-07;425,55
2024-08;422,99
2024-09;422,03
2024-10;422,38
2024-11;423,85
2024-12;425,40
```

Sum 5095.25, mean 5095.25 ÷ 12 = 424.60 ppm (computed). With June typed as
`429,61`: sum 5097.95, mean 424.83 ppm (computed). Git's checksum of the
file (`git hash-object`, computed): `6c0d1c063f734e0814164f4f620c219269867ec5`
with `426,91`, `28bc89882b2cb6f4d36df41d411ad0f673566814` with `429,61`; both
files are 194 bytes.

The script, `scripts/mean_co2.py` (9 lines, 257 bytes; prints `12 424.6`,
and `12 424.83` with June typed as `429,61`; computed with Python 3). It is
written only in what P4 builds: the loop over `open(...)`, `startswith`
and `continue`, `split`, `float`, `round`, `total = total + …` and
`count = count + 1` (no `+=`, no slice, no f-string). `.replace` is the one
new call, defined in slide 8's caption. `round(…, 2)` keeps two decimals and
Python prints no trailing zero, so 424.60 prints as `424.6`; slide 8's note
says so. Its counter is named `count`: the course keeps the letter n for
counted events from P7 on. The longest line has 53 characters (line 7).

```python
total = 0.0
count = 0
for line in open("data/raw/co2_2024.csv"):
    if line.startswith("month"):
        continue
    parts = line.split(";")
    total = total + float(parts[1].replace(",", "."))
    count = count + 1
print(count, round(total / count, 2))
```

`README.md` (8 lines, 289 bytes):

```text
# CO2 at Mauna Loa, 2024

The twelve monthly means of 2024 and a script that averages them.

- `data/raw/co2_2024.csv`: month; mean CO2 in ppm, with a decimal comma
- `scripts/mean_co2.py`: prints the mean of the twelve months

Source: NOAA Global Monitoring Laboratory, `co2_mm_mlo.csv`.
```

Why the spreadsheet export and not NOAA's decimal points: a raw file is kept
as it arrived, and "clean the data" then has something to do (section 4).
The 2026 deck's `daily_export.csv` had the same form. If the lecturer wants
decimal points, only line 7 of the script (its `.replace` goes) and the
diff lines change; every number stays.

The story (2026's people; the dry run used Tuesday 5 October 2027, to be set
to the lecture's date). Every row is computed with Git 2.56.1.

| Dry-run id | Who, time | Commit | Output that a slide shows | Pushed |
|--|--|--|--|--|
| `aad8806` | Smiltė 10:00 | Add the README | `1 file changed, 8 insertions(+)` | with the next two |
| `f89c96f` | Smiltė 10:10 | Add the table of 2024 and the script | `2 files changed, 22 insertions(+)` | with the next |
| `2e63716` | Smiltė 10:20 | Give the mean of 2024 in the README | `1 file changed, 4 insertions(+)`; made while a second edit is in the working folder | `* [new branch]      main -> main` |
| `ad42fb5` | Smiltė 10:30 | Remove the raw table, the README has the mean | `1 file changed, 13 deletions(-)`; the script ends in `FileNotFoundError` | `2e63716..ad42fb5` |
| `007e2ba` | Smiltė 10:35 | Revert "Remove the raw table, the README has the mean" | `1 file changed, 13 insertions(+)`; `12 424.6` | `ad42fb5..007e2ba` |
| none | an agent, 10:45 | the machine check: nothing is committed; the working folder is restored | section 4 | – |
| `2bf681e` | Tomas 11:30, in his clone | Correct June to 429,61 (body: "As in my download of NOAA's file co2_mm_mlo.csv.") | `1 file changed, 1 insertion(+), 1 deletion(-)`; `12 424.83` | `007e2ba..2bf681e`; Smiltė's `git pull`: `Fast-forward` |
| `983a52e` | Tomas 11:40 | Say where Mauna Loa is in the README | line 3 reworded | `2bf681e..983a52e` |
| `2e9914a` | Smiltė 11:45 | Give the unit in the first paragraph | line 3 reworded | refused: `! [rejected]        main -> main (fetch first)` |
| `027d3e9` | Smiltė 11:55 | the merge, after the conflict in line 3; parents `2e9914a` and `983a52e` | `UU README.md` before it | `983a52e..027d3e9` |
| `19c1ff3` | Smiltė 12:00 | Save my settings | adds `.env`, one line | – |
| `88d29a4` | Smiltė 12:02 | Remove the key | deletes `.env` | – |
| `099722d` | Smiltė 12:04 | Add .gitignore | 4 lines | – |
| `29b6ce8` | Smiltė 12:05 | Revert "Correct June to 429,61" | `12 424.6`; 13 commits in all | – |

Edits the story needs, as the dry run made them:

- `2e63716` appends four lines to the README: an empty line, `## Result`,
  an empty line, `Mean of 2024: 424.60 ppm (12 months).`
- The second edit of slide 19, made after `git add` and discarded by
  `git restore`: an empty line and `Checked by hand: 5095.25 ÷ 12.`
  (`README.md | 2 ++`; ÷, not "/": `GitPlaces` shows the line on a
  slide, and "/" stands on a slide only in code and paths). The commit
  made with this edit pending has the id `2e63716`, the same as without it
  (computed): the commit keeps what was
  staged.
- The edit of slide 25: the two lines of the README that start with `- `
  deleted (`README.md | 2 --`), then restored.
- Line 3 of the README: Tomas, "Monthly mean CO2 at Mauna Loa, Hawaii, for
  the twelve months of 2024."; Smiltė, "The twelve monthly means of CO2 in
  2024, in ppm, and a script that averages them."; resolved, "Monthly mean
  CO2 at Mauna Loa, Hawaii, in ppm, for 2024, and a script that averages
  them." (89 characters).

The key in `.env` is `LLM_API_KEY=abc123-not-a-real-key`. Never a string in a
real provider's key format: the course repository is public and scanners
would flag it.

**Data script and build script** (the builder writes both):

- `misc/p05_practice_repo/build.sh`, successor of
  `misc/l05_scratch_repo/build.sh`: replays the story above and prints every
  output the slides show. Settings that fix the ids (the dry run's): two
  home folders with their own `.gitconfig` (Smiltė `smilte@example.org`,
  Tomas `tomas@example.org`; `init.defaultBranch main`, `pull.rebase false`,
  `core.autocrlf false`); a local bare repository standing in for GitHub,
  its address rewritten with `url.….insteadOf` to
  `git@github.com:smilte-example/co2-2024.git`; `GIT_AUTHOR_DATE` and
  `GIT_COMMITTER_DATE` set for each commit.
- Three things the dry run found and the build script has to do:
  (1) **The merge message.** `git pull` writes the stand-in's local path
  into `.git/MERGE_MSG` ("Merge branch 'main' of /…/remote/co2-2024"), so
  the merge commit and the four after it get other ids in another folder
  (computed: `ce9d835` in place of `027d3e9`). The script rewrites the path
  in `MERGE_MSG` to `github.com:smilte-example/co2-2024` before `git commit
  --no-edit`; two runs in two folders then give the same 13 ids (computed).
  (2) **The time zone.** The script sets `TZ=Europe/Vilnius` and writes the
  dates without an offset, so Git takes +0300 or +0200 from the lecture's
  date (computed: 5 October gives +0300, 2 November +0200; the change is
  on the last Sunday of October, 31 October in 2027).
  (3) **The Git version.** `git blame` prints the id with 8 digits in Git
  2.47.3 and with 7 in 2.56.1 (computed on the same repository); every
  other line of the story is the same in both. The script runs with the Git
  the room installs and stops if `git --version` is older than the one
  named in its header.
- `figures/src/p05_data.py`: reads NOAA's file (the twelve rows, the two
  means), the build script's outputs and a blobless clone of ROOT
  (`git clone --filter=blob:none --single-branch`, size and time *to
  measure*) or GitHub's API; writes `public/data/p05_places.json`,
  `p05_graph.json`, `p05_diff_table.json`, `p05_agent_diff.json`,
  `p05_root.json`; prints every number of this brief.
- `lectures/content/datasets.json`: the shared entry `co2-mlo` (written
  once by the shared datasets brief; this deck adds its `columns_used` and
  `row_verbatim`, 1.1 B) and this deck's own `root-history` (1.1 A), each
  with the date checked. No entry `co2-2024-table`.
- Figures: the family `figures/src/git.py` redrawn with the practice
  repository's names and ids, saved as `viz_git_*`, in the "diagram" variant
  of design 6.5, placed with `fig-fill`. New in the family:
  `viz_git_room` (the three-step diagram of slide 33), `viz_git_remote_clone`
  (three copies, slide 34), `viz_git_fork_branch` (slide 38) and, for For
  the Curious, `viz_git_halving_16` and `viz_git_halving_bar`.

### 1.2 Opening, question, answer

- **Opening object** (slides 4 and 5): the commit `cc20cb7` of ROOT read
  line by line: who (Robert Hatcher), when (in `master` since 15 December
  2026; written 11 to 14 December), why (the message), which lines (4 files,
  +271 −35; line 55 of `TTimeStamp.h`, before and after).
- **The question**, in the note of slide 4 only: `**Ask:**` who changed one
  line of a file, and when; and how would you find out in a folder of
  copies?
- **Answer slide** (49): the same commit, now with what the lecture added:
  the line found by `git blame`, the pull request it came through, who read
  it before it entered `master`. Nothing new is taught on it. Exit object:
  one commit found among 99 811 by one command, the last row of its table.

### 1.3 Receives and hands on

| | |
|--|--|
| Receives | a project is a folder of text files that change; a command typed in the shell. Both are derived again here: the bridge slide 11 on the table of this deck, and the reading key of slide 8 (`$` starts a typed line) |
| Bridge slide | 11, "A Change Is Lines Removed and Lines **Added**": −1 line, +1 line, mean 424.60 → 424.83 ppm |
| Recall lines | a 32-bit count ends at 2 147 483 647 s (caption of slide 5); a script, and a mean as the sum ÷ how many, 5095.25 ÷ 12 (caption of slide 8); a mark (captions of slides 3 and 7); a checksum (caption of slide 17, with two real checksums) |
| Hands on | a history with ids (P12); the pull request and review (P14 seminar); reading a diff (every later check of an agent); one row found in a long list (P6); halving a history, in For the Curious only (P6 builds halving from nothing) |
| Exit object | one commit found among 99 811 |
| `**Say:**` in the note of slide 7 | the project is a folder of text files, a table and a script; today every change to them gets an author, a date and a reason |
| `**Say:**` in the note of slide 49 | the history is a list of 99 811 rows, and one command searched it for the row that last changed line 55 |
| Lecture page, "Uses" | lecture titles as links, the notion in brackets: [The Command Line](lecture_3.md) (the shell; a checksum); [Python and Environments](lecture_4.md) (a script read line by line; `environment.yml`); [Inside a Computer](lecture_2.md) (an integer of fixed width) |
| Lecture page, "Used later in" | [Algorithms and Data Structures](lecture_6.md) (searching a long list; halving); [Reproducible Workflows and Tests](lecture_12.md) (commit ids; a fresh clone rebuilt); [Machine Learning: from a Threshold to a Language Model](lecture_14.md) (a classmate's review, in its seminar); every machine check that reads an agent's diff |

No slide names another lecture, and no note says what a later lecture will
do. The two `**Say:**` lines above name the notion and no week; no week
number and no "last week" or "next week" stand in any note (design 3.1
item 4). The lecture page names lectures by title, never by week or P-id,
so the links survive a reorder and a Business School fold. `check-style.mjs`
words to avoid in visible text: "last week", "next week", "Lecture N", "as
we saw".

## 2. The main path, slide by slide

Form of every content slide: a title with its keyword in bold, the boxes,
at most one `note-text` caption, the note; cards `card card-primary` with a
padding class; no emoji but the system label `💻 zsh · Git Bash`; terminal
sessions as static `text` fences cut to about five lines or built with
magic-move, one command per click; `python`, never `python3`. In a diff the
`-` stays a hyphen (it is the byte Git prints); in prose the minus is
U+2212. Source "L06" = `06_Version_Control.md`, by slide title.

**Word budgets.** Each slide below carries "Words": the most prose it may
hold, counted as `scripts/slide-words.mjs` counts (caption, card lines,
list lines, code spans in them; not the title, `## ` card headings, pipe
tables, fences, component props or the note). The limit is 25. Facts that
would be prose go into a pipe table or into the figure's labels; an HTML
table would be counted. The captions written out below were counted for
this brief.

### Opening (9 min)

**1** · Git and GitHub, Alone and Together
- `layout: cover`, the `decks.json` title, `aims`. Source: L06. (0 min)

**2** · Quote
- `layout: quote`. "Version control is a system that records changes to a
  file or set of files over time so that you can recall specific versions
  later." Scott Chacon and Ben Straub, *Pro Git* (wording and edition
  *verify* at `git-scm.com/book`). Source: NEW (L06's slide 2 had no
  author).
- Note: **Say:** read it; "records changes" and "recall" are the two halves
  of today. (~1 min)

**3** · The Data: the History of **ROOT**
- Default; `<DataCard>` from `datasets.json`: the five rows and the verbatim
  row of 1.1 A. Numbers: 99 811 commits (date of the count), 16 May 2000,
  718 authors, 1.6 GB, 1645 forks, LGPL 2.1 or later.
- Caption, 22 words: "ROOT stores, reads and fits the data of the LHC
  experiments. A **mark**: how a file writes what it does not know."
  Words: 22.
- Source: NEW. Note: **Say:** a history is a data set: one row per change.
  **If asked:** nobody clones it today, 1.6 GB. (~3 min)

**4** · One Commit of ROOT: Who, When and **Why**
- Default; magic-move, three clicks of `git show --stat cc20cb7` on a clone:
  (1) `commit cc20cb7…`, `Author: Robert Hatcher <…>`, `Date: Tue Dec 15
  10:12:27 2026`; (2) the message, first line and four bullets; (3) the four
  files and `4 files changed, 271 insertions(+), 35 deletions(-)`. The
  e-mail address is cut with `…`.
- Beside it a four-row pipe table: Who (Robert Hatcher); When (in `master`
  since 15 December 2026; written 11–14 December); Why (the message's first
  line); Which lines (4 files, +271 −35). Words: 0.
- Source: NEW (form of L06 "Read Tomas's Commit Line by Line"). Note:
  **Ask:** the question of 1.2. **Say:** every commit of the 99 811 carries
  these four. (~3 min)

**5** · The Line of `TTimeStamp.h` That **Changed**
- Default, `grid-2`, two cards, each one fence of one line. `## Before: 32
  bits`: `Int_t  fSec;      // seconds`. `## After: 64 bits`:
  `Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038
  overflow)`. Line 55 of the file. No diff notation: `-` and `+` are first
  read on slide 11.
- Caption, 21 words: "`fSec` counts seconds since 1 January 1970, 00:00 UTC.
  32 bits end at 2 147 483 647 s: 19 January 2038." Words: 21.
- Source: NEW. Note: **Say:** one line of 271; the count of seconds ran in a
  box too small for dates after January 2038, and the fix makes the box
  larger. Line 2 of the file names R. Hatcher, 30 September 2001: the
  class's author widened its counter 25 years later. **If asked:** why 2 147
  483 647, and
  how it becomes that date: For the Curious, step by step. One second later
  a 32-bit count reads 13 December 1901, 20:45:52 UTC. 64 bits last about
  292 billion years. (~2 min)

### Section 1 · Keeping a History (44.5 min)

**6** · Keeping a **History**
- `layout: section`. One line: "A history on one laptop, then on GitHub."
- Note: **Say:** the first two sections are one person alone. (~0.5 min)

**7** · The Data: Twelve Monthly Means of **CO₂**
- Default; `<DataCard>`: the five rows and the verbatim row of 1.1 B.
  Numbers: 12 rows of 824 months, 13 lines, 194 bytes, the row
  `2024-06;426,91`.
- Caption, 20 words: "Twelve of NOAA's 824 monthly rows, each from 18 to 29
  measured days. None carries a **mark** for 'not known'." Words: 20.
- Source: NEW. Note: the `**Say:**` line of 1.3; **If asked:** the `;` and
  the decimal comma are what a spreadsheet set to Lithuanian writes; NOAA's
  own marks, `-1`, `-9.99`, `-0.99`, stand in other columns of its file.
  (~2 min)

**8** · The Three Files of the **Project**
- Default, grid 3:2 (the script's longest line has 53 characters, too wide
  for a `grid-2` card at 14 px). Left: the nine-line script of 1.1 B
  (static fence). Right: the folder as a listing (`co2-2024/README.md`,
  `data/raw/co2_2024.csv`, `scripts/mean_co2.py`) and one `💻 zsh · Git
  Bash` block: `$ python scripts/mean_co2.py` → `12 424.6`; under the
  block a two-row pipe table as the reading key: "`$ …` | typed"; "the
  other lines | the answer".
- Caption, 23 words: "A **script**: a file of commands. **Mean**: the sum
  ÷ how many, 5095.25 ÷ 12 = 424.60 ppm. `.replace`: a method of the text,
  like `split`." Words: 23.
- Source: NEW (replaces the weather project of L06). Note: **Say:** every
  line but one is built as before: the loop over the file, the header
  line skipped, `split`, `float`, `round`. Line 7 turns `426,91` into the
  number 426.91: `.replace` swaps the comma for a point, `float` reads it.
  `parts[1]` is the second piece: Python counts from 0. The answer `12
  424.6`: 12 months, mean 424.6 ppm; `round` keeps two decimals and Python
  prints no trailing zero, so 424.60 shows as 424.6. (~2 min)

**9** · Versions Kept as **Copies**
- Default, `grid-2`. Left: a listing of three copies in one folder,
  `co2_2024_final.csv`, `co2_2024_final_v2.csv`,
  `co2_2024_final_v2_corrected.csv`. Right, two cards with one fence each,
  lines 6 to 8 of two of them: `## Smiltė's copy` (`2024-06;426,91`) and
  `## The copy Tomas sent back` (`2024-06;429,61`). Below, a two-row pipe
  table: "Do they differ? | Line 7, June." "Who, when, why? | Nothing in
  either file." Numbers: both 194 bytes; means 424.60 and 424.83 ppm.
  Words: 0. No cartoon (open question 3).
- Source: L06 "Versions Kept as Copies" and "Two Copies of the Export", as
  one slide. Note: **Do:** a show of hands: who has files named final,
  final_v2? **Ask:** which copy is NOAA's value? Neither file can say.
  (~3 min)

**10** · A File as a Sequence of **Changes**
- `class: fill`; figure `viz_git_changes` redrawn on the README: three
  versions left to right, 8 lines → 12 lines → 12 lines with line 3
  reworded, each with who, when and why (Smiltė, 10:00, "Add the README";
  10:20, "Give the mean of 2024 in the README"; 11:45, "Give the unit in
  the first paragraph"). The table's June value is not in this figure: its
  history is the subject of slide 46.
- Caption, 18 words: "A version control system records each change with its
  author, date and reason. The record is the **history**." Words: 18.
- Source: L06, same title. Note: **Say:** nothing is copied by hand; any
  earlier version comes back. (~2 min)

**11** · A Change Is Lines Removed and Lines **Added**
- `class: demo`; the bridge slide. `<DiffHunks mode="pair">` (section 3):
  the two copies of slide 9 side by side with line 7 lit, then "as a diff".
  Numbers: `1 file changed, 1 insertion(+), 1 deletion(-)`; 12 lines
  unchanged; 424.60 → 424.83 ppm.
- Caption, 19 words: "A **diff** lists the lines that went (`-`) and the
  lines that came (`+`). A changed line is one of each." Words: 19.
- Source: NEW (L06 "A Change, Seen as a Diff" and "The Diff, Typed").
  Note: **Do:** "two versions", then "as a diff": one `-`, one `+`.
  **Say:** a line with a space in front is unchanged, shown so the place
  can be found. **If asked:** `@@ -4,7 +4,7 @@`: seven lines from line 4
  before, seven after. (~3 min)

**12** · Reading a **Diff** of ROOT
- `<QuickCheck>`. The task, in the component's props: the first changed
  block of `TTimeStamp.h` in commit `cc20cb7`, the five lines of 1.1 A in a
  fence; "How many lines were removed, and how many added?" On a click: 2
  removed, 2 added; the first pair is line 55 of slide 5; the second pair
  differs only in its spaces and still counts as one removed, one added.
  Words: 0.
- Source: NEW. Note: **Say:** a diff works on lines: it does not know that
  only the spaces moved. (~2 min)

**13** · Where a Change Goes: add, commit, **push**
- `class: fill`; figure `viz_git_places`: four columns, three arrows. The
  four definitions are the columns' sub-labels inside the figure, at most
  six words each: **working folder**, the files on disk; **staging area**,
  the content of the next commit; **repository**, the folder `.git` with
  every commit; GitHub, a second copy. The first three stand in a frame
  "this laptop".
- Under it three cards with a `## ` heading and one line each: `## git
  add`: "the saved file → the staging area"; `## git commit`: "what is
  staged → one **commit**"; `## git push`: "the commits → GitHub". Words:
  14.
- Source: L06, same title. Note: **Say:** until push nobody else sees
  anything. **If asked:** the staging area lets one commit do one thing.
  (~3 min)

**14** · Start a Repository: git init, git **status**
- Default; one `💻 zsh · Git Bash` block, magic-move, two clicks:
  (1) `$ git init` → `Initialized empty Git repository in
  …/co2-2024/.git/`; (2) `$ git status --short` → `?? README.md`,
  `?? data/`, `?? scripts/`.
- Caption, 20 words: "`git init` makes the folder `.git`: an empty
  repository. `??`: **untracked**, Git sees the file and has no version of
  it." Words: 20.
- Source: L06 "Create the Repository" and "What Git Sees: git status".
  Note: **Say:** `git status` changes nothing; it is typed before and after
  every other command today. The name and e-mail that a commit carries come
  from `git config`; the room sets its own in the seminar. **If asked:**
  without `--short` the same in sentences, with a hint for the next
  command. (~2 min)

**15** · Choose What Goes into the Next Commit: **add**
- `class: live`. Figure `viz_git_add` and the recorded lines:
  `$ git add README.md`, `$ git status --short` → `A  README.md`,
  `?? data/`, `?? scripts/`.
- Caption, 6 words: "`A`: staged, in the next commit." Words: 6.
- Source: L06, same title. Note: **Live:** in the prepared folder
  `co2-2024` (three files, no `.git`): `git init`, `git status --short`,
  `git add README.md`, `git status --short`. **Say:** the other two files
  wait. (~3 min)

**16** · Store the Staged Files as a Commit: **commit**
- `class: live`. Figure `viz_git_commit` and the recorded lines:
  `$ git commit -m "Add the README"` → `[main (root-commit) aad8806] Add
  the README`, `1 file changed, 8 insertions(+)`.
- Caption, 13 words: "The message's first line says what the commit does,
  in about 50 characters." Words: 13.
- Source: L06, same title, and the rule of L06 "The Commit Message". Note:
  **Live:** the commit; then `git add data scripts` and `git commit -m "Add
  the table of 2024 and the script"` (2 files, 22 insertions). **Say:** the
  room's id differs from the slide's: another name and minute. A message
  like "update" or "final version" tells a reader nothing a year later.
  (~3 min)

**17** · What a Commit **Keeps**
- Default, `grid-2`. Left, a four-row pipe table for the second commit,
  `f89c96f`: every file of the project as staged, a snapshot (`README.md`,
  `data/raw/co2_2024.csv`, `scripts/mean_co2.py`: 30 lines, though the
  commit added two files); the commit before it (`aad8806`); who and when
  (Smiltė, the date, 10:10); why ("Add the table of 2024 and the script").
- Right, the checksum shown on the table of the project: one block,
  `$ git hash-object data/raw/co2_2024.csv` →
  `6c0d1c063f734e0814164f4f620c219269867ec5`, and a two-row pipe table:
  "June `426,91` | `6c0d1c06…`"; "June `429,61` | `28bc8988…`" (both
  computed; the second from the copy of slide 9).
- Caption, 17 words: "**commit id**: a checksum (a number computed from all
  the bytes), 40 hexadecimal digits, 0–9 and a–f." Words: 17.
- Source: L06, same title; the checksum example NEW. Note: **Say:** two
  characters of one month changed, and 39 of the 40 digits differ. Git computes the
  commit's id the same way from the four rows on the left: `f89c96f…`. The
  same commit has the same id on every copy of the repository. **If
  asked:** Git puts a short header before the bytes; For the Curious hashes
  one by hand. (~3 min)

**18** · A Change Before It Is Committed: git **diff**
- Default; one block: `$ git status --short` → ` M README.md`;
  `$ git diff`, cut to `+## Result`, `+`,
  `+Mean of 2024: 424.60 ppm (12 months).`
- Caption, 14 words: "`git diff`: the working folder against the staging
  area. Read it before every commit." Words: 14.
- Source: L06 "The Diff, Typed: git diff". Note: **Say:** the edit is
  saved in the working folder and is nowhere else yet. **If
  asked:** after `git add` it prints nothing; `git diff --staged` shows
  what will be committed. (~2 min)

**19** · Where the README Is After Each **Command**
- `class: demo`; `<GitPlaces stage="laptop">` (section 3). It opens in the
  state slide 18 leaves: the edit in the working folder, ` M README.md`.
- Caption, 15 words: "`git status --short` names the place of every file:
  ` M` edited, `M ` staged, `MM` both." Words: 15.
- Source: NEW. Note: **Do:** add (`M  README.md`, "Changes to be
  committed"); edit (`MM README.md`: a second edit, in the working folder
  only); commit (`[main 2e63716] Give the mean of 2024 in the README`,
  `1 file changed, 4 insertions(+)`; status ` M README.md`: the commit
  holds the first edit); restore (the second edit is gone, in the failure
  colour; "nothing to commit, working tree clean"). **Say:** the GitHub
  column is empty: nothing is connected yet, and nobody else sees any of
  this. (~4 min)

**20** · Which Edits git commit **Stores**
- `<QuickCheck>`: "You edit `README.md` and `scripts/mean_co2.py`, run
  `git add README.md`, then `git commit`. What does `git status --short`
  print?" On a click: ` M scripts/mean_co2.py` (computed): the commit holds
  the README; the script's edit is still only in the working folder. Words:
  0.
- Source: L06's first quiz, on two files. (~1 min)

**21** · Reading the History: **log**
- Default; magic-move, one command per click. `## co2-2024`:
  (1) `$ git log --oneline` → `2e63716 (HEAD -> main) Give the mean of 2024
  in the README`, `f89c96f Add the table of 2024 and the script`,
  `aad8806 Add the README`. `## ROOT`, on a clone: (2) `$ git rev-list
  --count master` → `99811`; (3) `$ git log --reverse --format="%h %ad %an:
  %s" --date=short | head -1` → `16d6408 2000-05-16 Unknown Author: New
  repository initialized by cvs2svn.`
- Caption, 20 words: "Newest first; `HEAD -> main` marks the commit the
  working folder is at. ROOT: 26 years, about 10 commits a day." Words: 20.
- Source: L06 "Reading the History: log"; the ROOT clicks NEW. Note:
  **Say:** one line per commit: this is where the first line of the message
  is read. The oldest commit of ROOT names no author: what was not recorded
  in 2000 cannot be read from the history now. **If asked:** cvs2svn:
  ROOT's history moved from CVS to Subversion to Git and kept every commit.
  14 of the 99 811 commits changed `TTimeStamp.h`. (~3 min)

**22** · A Remote Is a Second **Copy**
- Default, `grid-2`: figures `viz_git_remote_empty` and
  `viz_git_remote_pushed`.
- Caption, 22 words: "A **remote**: the same repository on another
  computer, the same commits under the same ids. `origin`: the usual name
  of the first." Words: 22.
- Source: L06, same title. Note: **Ask:** what is a second copy for? A lost
  laptop, a second computer, other people. (~2 min)

**23** · Send the Commits to GitHub: **push**
- `class: live`. Figure `viz_git_push` and the recorded lines:
  `$ git remote add origin git@github.com:smilte-example/co2-2024.git`,
  `$ git push -u origin main` → `* [new branch]      main -> main`.
- Caption, 20 words: "An **SSH key** tells GitHub which laptop is pushing:
  a private file on the laptop, its public half on GitHub." Words: 20.
- Source: L06 "Send the Commits to GitHub: push". Note: **Live:** `git
  remote add`, `git push -u origin main` to an empty repository made before
  the lecture; reload its page: the commits, under the same ids. **Say:**
  **push** sends the commits GitHub lacks; a staged edit is not a commit
  and stays behind. **If asked:** `-u` remembers `origin main`, so that a
  later `git push` or `git pull` needs no more words. The network is down:
  the recorded lines are on the slide, and the For the Curious slide
  "Where the Change Is After Each **Step**" plays the push. (~4 min)

### Section 2 · Undoing (15 min)

**24** · **Undoing**
- `layout: section`. One line: "An edit and a commit are taken back in
  different ways." (~0.5 min)

**25** · Undo an Edit: **restore**
- Default, `grid-2`: figure `viz_git_restore`; magic-move: `$ git diff
  --stat` → ` README.md | 2 --`, `1 file changed, 2 deletions(-)`; `$ git
  restore README.md`; `$ git status` → `nothing to commit, working tree
  clean`.
- Caption, 21 words: "An edit that was never committed and is discarded is
  gone: Git has no copy of it. Read the diff first." Words: 21.
- Source: L06, same title (no longer live). Note: **Say:** `--stat`: one
  line per file, the count of lines, a `-` or `+` for each. **If asked:**
  `git restore --staged README.md` unstages and keeps the edit. (~2 min)

**26** · Take Back a Commit: **revert**
- Default; magic-move, three clicks: (1) `$ python scripts/mean_co2.py` →
  `FileNotFoundError: … 'data/raw/co2_2024.csv'` after the commit `ad42fb5
  Remove the raw table, the README has the mean`; (2) `$ git revert
  --no-edit ad42fb5` → `[main 007e2ba] Revert "Remove the raw table, …"`,
  `1 file changed, 13 insertions(+)`; (3) `$ python scripts/mean_co2.py` →
  `12 424.6`, `$ git push` → `ad42fb5..007e2ba  main ->
  main`.
- Caption, 20 words: "`revert` adds a commit with the opposite change.
  Nothing leaves the history, so it is safe for commits already pushed."
  Words: 20.
- Source: L06 "A Commit That Breaks the Rebuild" and "Take Back a Commit:
  revert". Note: **Say:** the commit that removed the table was pushed at
  10:30; the history keeps the mistake and its correction, each with its
  reason. (~3 min)

**27** · Which Undo: restore or **revert**
- `<QuickCheck>`: "Case 1: a file edited an hour ago, not committed. Case
  2: a commit pushed three days ago. Which command takes each back?" On a
  click: 1, `git restore FILE`, after reading `git diff`: the edit is gone
  for good; 2, `git revert ID`: a new commit, and the history keeps both.
  Words: 0.
- Source: the `**Ask:**` of L06 "Take Back a Commit: revert". (~1 min)

**28** · An Agent Asked to "clean the data and update the **README**"
- `<MachineCheck>` (section 4), the first of the machine check's two
  slides (design 6.1 row 10): the machine's answer beside the hand number
  where that number first exists. The two-row table "By hand | The machine",
  with what was asked (the prompt verbatim, in its lower case), the tool,
  the date, whether it ran code. By hand: one file is meant to change,
  `README.md`; under `data/raw`, no line changed and no file added. The
  machine: the files it changed and the files it made, *to record*. Words:
  0 (a table).
- Source: NEW. Note: **Say:** an agent edits files in the folder and runs
  commands; nothing of that is committed yet. **Ask:** before reading its
  summary: which command says what it touched? (~3 min)

**29** · What the Agent Changed: git status and git diff **--stat**
- `class: demo`; `<DiffHunks mode="stat">` on the recorded run. Numbers
  (*to record*): the files with their `+` and `-` counts, Git's summary
  line as it printed it, the new files marked `??`. Lines changed under
  `data/raw` are in the failure colour. Shape checked in the dry run with a
  hand-made change of the kind expected: ` M README.md`, ` M
  data/raw/co2_2024.csv`, `?? data/raw/co2_2024_clean.csv`; `2 files
  changed, 14 insertions(+), 13 deletions(-)`: the summary counts two
  files, the status lists three.
- Caption, 12 words: "The list is read beside the one file that was asked
  for." Words: 12.
- Source: NEW. Note: **Do:** open `README.md` (asked for), then the file
  under `data/raw` (not asked for), then "new files": `git diff` does not
  list a file Git has no version of; `git status` does. **Say:** `git
  status --short` is the complete list; `git diff --stat` counts lines only
  in files Git already has. Three presses, so 3 min on the timing
  convention. (~3 min)

**30** · Restore the Raw Table, Keep the README **Edit**
- Default; the second slide of the machine check, `<MachineCheck
  part="check">` on top: its one row is the check `git status --short --
  data/raw`, expected 0 lines, the recorded count before the restore (2 in
  the dry run's shape) and after it (0). Under it a magic-move, three
  clicks, *to record* on the run of slide 29:
  (1) `$ git status --short -- data/raw` → the lines under `data/raw` (in
  the dry run's shape ` M data/raw/co2_2024.csv`, `??
  data/raw/co2_2024_clean.csv`); (2) `$ git restore data/raw`, `$ git clean
  -n -- data/raw` → `Would remove data/raw/co2_2024_clean.csv`, `$ git
  clean -f -- data/raw` → `Removing data/raw/co2_2024_clean.csv`;
  (3) `$ git status --short -- data/raw` (prints nothing), `$ python
  scripts/mean_co2.py` → `12 424.6`.
- One line of prose, 14 words (the check itself is the component's row,
  props, not counted): "The prompt as a specification: change nothing
  under `data/raw`; write cleaned copies to `data/processed`." Words: 14.
- Source: NEW. Note: **Say:** `git restore` brings back a changed file; it
  does not remove a file Git never had, so `git clean -n` lists those and
  `-f` deletes them. A raw file changes only when its source changes; this
  history shows what happens otherwise (slides 26 and 46). **If asked:** a
  cleaned copy worth keeping is moved to `data/processed`, not deleted. If
  the run made no new file under `data/raw`, click 2 is `git restore`
  alone; if it left `data/raw` untouched, the slide shows that: the check
  is the same and it passes. (~2.5 min)

### Section 3 · Working Together (38.5 min)

**31** · Working **Together**
- `layout: section`. One line: "Several people change one history."
- Note: **Say:** the same repository `co2-2024`, now with Tomas.
  (~0.5 min)

**32** · Two Ways to Work **Together**
- Default, `grid-2`, two cards with a heading and a figure each: `## A
  shared repository`, `viz_git_ways_shared` (both push to one repository);
  `## A fork and a request`, `viz_git_ways_fork` (a copy on GitHub, then a
  request).
- Caption, 21 words: "A group that works together every day shares one
  repository; anyone else proposes a change from a copy of their own."
  Words: 21.
- Source: L06, same title. Note: **Say:** Smiltė and Tomas take the left
  way; the contributors of ROOT, with its 1645 forks, take the right.
  (~2 min)

**33** · Two Edits of One Printed Page, Merged by **Hand**
- `class: room`; the three-step diagram `viz_git_room`: one sheet with
  three numbered lines → two edited sheets → one merged sheet. The expected
  numbers are labels in the diagram: "round 1: lines 2 and 3 edited, 0
  questions"; "round 2: line 1 edited twice, 1 question".
- Caption, 9 words: "A **merge** joins two versions that started from one."
  Words: 9.
- Source: NEW (design 7). Note: **Do:** section 3.1. **Say:** Git does what
  the third volunteer did, line by line: edits to different lines are
  joined without a question. (~7 min)

**34** · Tomas Clones and Pushes, Smiltė **Pulls**
- Default. On top the figure `viz_git_remote_clone` as a strip: Smiltė's
  laptop, GitHub, Tomas's laptop, the same commits in each. Under it
  magic-move, three clicks. `## Tomas`: (1) `$ git clone
  git@github.com:smilte-example/co2-2024.git` → `Cloning into
  'co2-2024'...`, `...`; (2) `$ git add data/raw/co2_2024.csv`, `$ git
  commit -m "Correct June to 429,61" -m "As in my download of NOAA's file
  co2_mm_mlo.csv."` → `[main 2bf681e] Correct June to 429,61`, `1 file
  changed, 1 insertion(+), 1 deletion(-)`, `$ git push` →
  `007e2ba..2bf681e  main -> main`. `## Smiltė`: (3) `$ git pull` →
  `Updating 007e2ba..2bf681e`, `Fast-forward`, ` data/raw/co2_2024.csv | 2
  +-`, ` 1 file changed, 1 insertion(+), 1 deletion(-)`. All computed.
- Caption, 22 words: "**clone**: a copy of a repository with every commit,
  on another computer. **pull**: fetch the commits GitHub has and this copy
  lacks." Words: 22.
- Source: L06 "Clone on a Second Computer" and "Pull: Fetch What Is New",
  as one slide. Note: **Say:** three copies, the same ids in each. Tomas's
  commit is the change of slide 11: line 7, one `-`, one `+`. His push
  takes it to GitHub, her pull brings it to her laptop: "Fast-forward"
  means her copy had nothing new of its own. Her script now prints `12
  424.83`. **If asked:** Tomas may push because Smiltė named him a collaborator
  in the repository's settings; anyone else takes the way of slide 38. The
  second `-m` puts the reason under the first line of the message.
  (~3 min)

**35** · Both Commit, the Second Push Is **Refused**
- Default, grid 3:2. Left: Smiltė's `$ git push` → ` ! [rejected]
  main -> main (fetch first)`, `error: failed to push some refs to '…'`.
  Right: figure `viz_git_refused` with `983a52e` (Tomas, pushed 11:40) and
  `2e9914a` (Smiltė, 11:45), both on top of `2bf681e`, the commit of slide
  34.
- Caption, 17 words: "A push may only add commits on top of what GitHub
  has. First `git pull`, then push." Words: 17.
- Source: L06, same title. Note: **Say:** nothing is broken and nothing is
  lost: pushing would drop Tomas's commit, so Git refuses. (~3 min)

**36** · A Merge **Conflict**
- Default; three clicks. (1) `$ git pull --no-edit` → `Auto-merging
  README.md`, `CONFLICT (content): Merge conflict in README.md`.
  (2) `README.md` as a raw `<pre class="slidev-code">` block (conflict
  markers crash a fence):

  ```text
  <<<<<<< HEAD
  The twelve monthly means of CO2 in 2024, in ppm, and a script that averages them.
  =======
  Monthly mean CO2 at Mauna Loa, Hawaii, for the twelve months of 2024.
  >>>>>>> 983a52e…
  ```

  (3) the five lines replaced by the one that stays, then the commands
  (computed):

  ```text
  Monthly mean CO2 at Mauna Loa, Hawaii, in ppm, for 2024, and a script that averages them.
  $ git add README.md
  $ git commit --no-edit
  [main 027d3e9] Merge branch 'main' of github.com:smilte-example/co2-2024
  $ git push
     983a52e..027d3e9  main -> main
  ```

- Caption, 17 words: "Both changed line 3: a **conflict**. Git keeps both
  texts; a person writes the line that stays." Words: 17.
- Source: L06 "Pull Fetches Tomas's Commit and Merges", "A Merge Conflict"
  and "Resolve, Commit, Push"; resolving with the editor's buttons goes to
  the seminar. Note: **Say:** above `=======` her line, below his, named by
  his commit's id; a conflict is no error. `git add` tells Git the conflict
  is settled, the commit closes the merge: `027d3e9` has two commits before
  it, hers and his. **If asked:** this laptop has `pull.rebase false`, set
  in the seminar; without it Git stops with "Need to specify how to
  reconcile divergent branches" and asks how to join the two lines
  (computed with Git 2.56.1). `git merge --abort` puts everything back as
  before the pull. (~4 min)

**37** · Whose Push Is **Refused**
- `<QuickCheck>`: "Tomas pulls at 9:00, commits at 9:20, pushes at 9:30.
  Smiltė pulls at 9:10, commits at 9:25, pushes at 9:40." On a click: hers,
  `! [rejected] (fetch first)`: GitHub has a commit she lacks. She pulls;
  different lines are merged without a question, the same line is a
  conflict; then she pushes. Words: 0.
- Source: L06's third quiz, with other times than slide 35. (~1 min)

**38** · Fork: a Copy on GitHub Under Your Own **Name**
- Default, `grid-2`, two cards with a pipe table each. `##
  root-project/root`: 1645 forks; who may push: the ROOT team; branch
  `master`. `## nusense/root`: "forked from root-project/root"; every
  commit under the same ids; who may push: its owner; branch
  `rhatcher/fix_year_2038`, 3 commits on 11 December. Under the cards the
  figure `viz_git_fork_branch` as a strip: `master` as a line of commits,
  the branch leaving it at `e9d8214`.
- Caption, 23 words: "A **fork** is a clone that GitHub makes, on GitHub. A
  **branch** is a name for a line of commits; `master` is one." Words: 23.
- Source: L06 "Fork: Your Own Copy on GitHub" and "Clone the Fork, Make a
  Branch", on the real repository. Note: **Say:** Robert Hatcher pushed his
  branch to his fork `nusense/root`; ROOT itself did not change. Commits on
  the branch leave `master` as it was. **If asked:** `git switch -c NAME`
  makes a branch and moves to it; the room types it in the seminar.
  (~3 min)

**39** · Pull Request #24588 of ROOT, as **Opened**
- Default, `grid-2`, two pipe tables set from the request's data in
  GitHub's API (text, not a screenshot of the page). Left, the request:
  Title, "[core] Widen TTimeStamp::fSec to Long64_t to fix the year-2038
  overflow"; Into, `root-project:master`; From,
  `nusense:rhatcher/fix_year_2038`; Opened, 11 December 2026, 21:22 UTC;
  Commits, 3. Right, four rows from its description: what changes (`fSec`
  from 32 to 64 bits); why (19 January 2038); what was tested (old and new
  files read by old and new code: five rows); what is left open.
- Caption, 21 words: "A **pull request** asks the owners to take a branch
  in. Its page holds the discussion, the checks and the merge." Words: 21.
- Source: L06 "Open a Pull Request", on the real request. Note: **Say:**
  the request reads "into ← from". Nobody types `git pull` for it. **If
  asked:** GitLab calls it a merge request. (~3 min)

**40** · The Review of Pull Request **#24588**
- Default; a timeline as a pipe table of five rows, the quotes verbatim:
  12 Dec 12:08, reviewer: "Yes, please add the unit test to the PR."
  14 Dec 15:07, on one line of `TTimeStamp.h`: "Split in multiple lines."
  14 Dec 15:51–16:28, author: four commits, among them "add unit tests"
  (2 files, 205 lines; 203 of them the new test file). Checks: 3869 tests,
  0 failed. 14 Dec 19:06: approved.
- Caption, 17 words: "A **review**: someone other than the author reads the
  diff, line by line, before it enters `master`." Words: 17.
- Source: L06 "Review and Merge the Pull Request", on the real request.
  Note: **Say:** a commit pushed to the branch later joins the request; the
  checks run again. **If asked:** "LGTM": looks good to me. (~3 min)

**41** · The Merge of Pull Request **#24588**
- Default, `grid-2`. Left, a four-row pipe table: Merged, 15 December 2026,
  10:12 UTC, by the reviewer; Commits, 7 on the branch → 1 on `master`,
  `cc20cb7` (a **squash merge**: one parent, `25e9e46`); Lines, 4 files,
  +271 −35; Open for, 3 days 13 hours. Right: the first lines of slide 4
  again (`commit cc20cb7…`, `Author: Robert Hatcher`).
- Caption, 20 words: "The author of the commit is the person who wrote the
  change; the person who merged it had read it." Words: 20.
- Source: L06 "Review and Merge the Pull Request". Note: **Say:** a squash
  merge writes the changes of the branch's seven commits as one new commit
  on `master`. It has one parent, the commit `master` ended on, and the
  author's name; the seven stay readable on the request's page. The commit
  read at the start came through this page: written 11 to 14 December, in
  `master` on the 15th. **If asked:** the reviewer asked for it in his
  approval: "Should be a squash merge". (~2 min)

**42** · Pull Request #24588 on the Commit **Graph**
- `class: demo`; `<CommitGraph stage="together" scene="fork">` (section
  3). It opens where slide 38's strip ends: the lane `nusense/root`
  already leaves `master` at `e9d8214`. The scene "shared" is not on the
  main path (For the Curious, section 5).
- Caption, 16 words: "Each dot is a commit; a line joins it to its
  **parent**, the commit before it." Words: 16.
- Note: **Do:** four presses: "commit" (three dots, 11 December), "pull
  request" (the arrow "#24588"), "commit" (four more, 14 December),
  "squash merge": one dot `cc20cb7` on `master` after `25e9e46`, "1
  parent", "7 commits → 1 commit"; "54 other commits entered `master`
  meanwhile". **Say:** the merge of slide 36, `027d3e9`, has two parents,
  hers and his; the squash merge of slide 41 has one. **If asked:** the
  last dot of the branch has two lines into it: two commits, "spline long
  line" and "split long
  line", were joined by a merge on the author's own branch (why: *verify*
  on a clone before it is said). Four presses, so 4 min on the timing
  convention. (~4 min)

**43** · Merge Requests in the Software of LHCb and **ATLAS**
- Default; corner tag "CERN"; a two-row pipe table: `lhcb/Moore`, LHCb's
  trigger application: 5725 merge requests merged since May 2015;
  `atlas/athena`, ATLAS's offline software: 3007 forks. Address in
  `note-text`: `gitlab.cern.ch/lhcb/Moore/-/merge_requests`.
- Caption, 16 words (the address adds 4): "A change to an experiment's
  software goes through a merge request: its checks, then a review."
  Words: 20.
- Source: NEW (design 2, plan 4.4). Note: **Say:** inside one shared
  repository the same review works: push a branch, open a request from it
  into `main`. **If asked:** counts of 17 December 2026 (*verify* on the
  day; how each experiment uses forks and branches: their contribution
  guides). (~2 min)

**44** · A Wrong Unit in Someone Else's **README**
- `<QuickCheck>`: "The README of a public package gives a wrong unit. You
  may not push there." On a click: fork, a branch, a commit, push to the
  fork, a pull request. Words: 0.
- Source: L06's fourth quiz. (~1 min)

### Section 4 · Questions a History Answers (10.5 min)

**45** · Questions a History **Answers**
- `layout: section`. One line: "A history keeps every committed line,
  wanted or not." (~0.5 min)

**46** · Who Changed Line 7 of the Raw **Table**
- Default; magic-move, three commands: `$ git log --oneline -- data/raw` →
  four commits, newest `2bf681e Correct June to 429,61`; `$ git blame -L
  7,7 data/raw/co2_2024.csv` → `2bf681e (Tomas 2027-10-05 11:30:00 +0300
  7) 2024-06;429,61` (7 digits with Git 2.56.1, 8 with 2.47.3; the date
  and zone from the build script); `$ git show 2bf681e` cut to the message
  body ("As in my download of NOAA's file co2_mm_mlo.csv.") and the two
  lines `-2024-06;426,91`, `+2024-06;429,61`. Beside it a pipe table:
  Which line, Who, When, Why.
- Caption, 17 words: "NOAA's file reads `426.91` for June 2024: `git revert
  2bf681e`, and the mean is 424.60 ppm again." Words: 17.
- Source: L06 "Who Changed the Raw Export" and "Read Tomas's Commit Line by
  Line". Note: **Do:** point back at the two copies of slide 9. **Say:**
  `-- data/raw` keeps the commits that changed files there: four, where a
  raw table should have one. The history says who, when and why; which
  value is right, only the source says. (~3 min)

**47** · A Key Committed and Deleted Is Still in the **History**
- Default; magic-move: `$ git log --oneline -- .env` → `88d29a4 Remove the
  key`, `19c1ff3 Save my settings`; `$ git show 19c1ff3:.env` →
  `LLM_API_KEY=abc123-not-a-real-key`.
- Caption, 11 words: "A pushed **secret** (a key, a password) is public:
  revoke it." Source line in `--dim`, 12 words: "GitHub: 39 million secrets
  leaked in 2024 (GitHub Blog, 1 April 2025)". Words: 23.
- Source: NEW (plan X45, policy point 7). Note: **Say:** deleting the file
  removed nothing: the property that answered slide 46 is the one that
  keeps the key. **If asked:** GitHub's secret scanning finds some formats,
  not all. (~2 min)

**48** · Keep Files Out of the Repository: **.gitignore**
- Default, `grid-2`. Left: the file, four lines (`.env`, `results/`,
  `__pycache__/`, `.DS_Store`). Right: `$ git status --short` before
  (`?? .env`, `?? results/`) and after (`?? .gitignore`).
- Caption, 19 words: "`.gitignore` lists what Git does not offer to add:
  keys, files a script makes, files of the operating system." Words: 19.
- Source: L06 "The File .gitignore" and "Which Files Go In". Note:
  **Say:** it works only for files never committed. (~2 min)

**49** · Who Changed One Line of ROOT, and **When**
- The Answer. Default. On top one block: `$ git blame -L 55,55
  core/base/inc/TTimeStamp.h` → `cc20cb7… (Robert Hatcher 2026-12-15 … 55)
  Long64_t fSec; …` (*to record* on the clone). Under it a six-row pipe
  table: Which line (55 of `core/base/inc/TTimeStamp.h`); Who (Robert
  Hatcher); When (written 11–14 December 2026; in `master` since 15
  December); Why (a 32-bit count of seconds ends on 19 January 2038); Who
  read it first (the reviewer of pull request #24588; 3869 tests, 0
  failed); Searched (99 811 commits, with the date of the count). No
  caption. Words: 0.
- Source: NEW. Note: **Say:** the question of the start, answered by one
  command and the page of one pull request; a folder of copies answers
  none of the rows. Then the `**Say:**` line of 1.3. **If asked:** a commit
  is also found by what it broke, not by a line: `git bisect`, For the
  Curious. (~2 min)

**50** · **Recap**
- Default; one table:

  | Part | You can now |
  |--|--|
  | **History** | say where `add`, `commit` and `push` put a change, and read a diff and a log |
  | **Undoing** | take back an edit (`restore`) or a commit (`revert`), and check what an agent changed before committing |
  | **Together** | share a repository, settle a conflict, and propose a change by fork and pull request |
  | **Answers** | find who changed a line, when and why, and keep keys out of a repository |

  Source: L06 "Recap". (~1 min)

### Ladders (no new mathematics on the main path)

The design lists none new. Two notions are built in rungs on the main path,
on consecutive slides, and two more in For the Curious; the builder keeps
the rungs in this order.

| Notion | Picture | Words | Signs, one at a time | A real number through it | Check |
|--|--|--|--|--|--|
| A diff | 9, two copies; 10, three versions of a file | 11, "lines that went, lines that came" | 11: `-`, then `+`, then the space; `@@` only in the note; 25: `--stat` | 11: 1 and 1, 424.60 → 424.83 ppm | 12 (the real block of ROOT: 2 and 2); 29 on the agent's diff |
| The four places | 13, the figure | 13, one line per command | 14: `??`; 15: `A `; 18: ` M`; 19: `M `, `MM` | 16: 8 and 22 insertions; 19: `2e63716`, 4 insertions | 20 (two files edited, one added) |
| Where a 32-bit count of seconds ends (For the Curious) | a table of the 8 patterns of 3 bits, 000 to 111 | "8 patterns, the first is 0, so the largest number is 7"; "one bit of the 32 is the sign" | 2³ − 1 = 7, then 2³¹ − 1; ÷ and "remainder" as words | 2 147 483 647 s ÷ 86 400 s a day = 24 855 days, remainder 11 647 s = 3 h 14 min 7 s; 1 January 1970 plus that = 19 January 2038, 03:14:07 UTC | one second later: −2 147 483 648 s = 13 December 1901, 20:45:52 UTC |
| Halving a history (For the Curious) | 16 numbered commits, the fault entering at one | "test the middle commit, keep the half that holds the fault" | 2^k as on the row above, written apart: 2¹⁶ = 65 536, 2¹⁷ = 131 072; no chained inequality, no log₂ (first laddered in P6) | 16 → 8 → 4 → 2 → 1: 4 tests; 99 811 → … → 1: 17 | "2 to the 16th is 65 536, fewer than 99 811; 2 to the 17th is 131 072, more" |

Registry rows used, as the merged `notation.json` has them (one file
for all decks, merged before P10 is built): 2^k, in For the Curious only
(k as bits, then as halvings; the row also carries P8's "looks", which
this deck does not use). "Python counts from 0": first in P4, restated
here only because code shows a position (`parts[1]`, the note of slide
8). Not used: N, n, i, "<", "≤", log₂, Σ, x̄ (the mean is in words, "sum ÷
how many"; the script's counter is `count`; the halving bound is in words,
"fewer than", "more"). Retired or early tokens: none. The letters a and b
appear nowhere: a demo's readout prints Git's own summary line with its
recorded numbers.

**Division** (style guide section 5, one rule for all decks): ÷ in running
arithmetic in captions, tables, Quick checks and notes (5095.25 ÷ 12;
2 147 483 647 ÷ 86 400); "/" on a slide only inside code and paths
(`round(total / count, 2)`, `data/raw`; the README line of slide 19 uses
÷); no quantity is defined on this deck, so no stacked fraction appears.
The For the Curious `FormulaSteps` use only the stated subset (`\div`,
`\times`, `e^{}` for the powers 2³, 2³¹, 2¹⁶); the step of 86 400 s a day
is a division with a remainder, so it keeps ÷ and the word "remainder",
not a fraction bar.

**Numbers** (style guide section 5): no space before %; a thin space from
five digits upward (99 811, 2 147 483 647), four-digit numbers closed
(1645 forks, 3869 tests, 5725 merge requests, 5095.25); in the halving
chain, a sequence and not a table column, 12 477 → 6239.

### Skip list (in this order, 6 min)

37 (1 min), 44 (1 min), 10 (2 min; its caption is then said on slide 11),
12 (2 min): 111.5 min. The deck keeps all five Quick checks; the list says
what the lecturer leaves out on the day. On such a day the room activity
of slide 33 can also play round 2 alone (section 3.1, 3 min less).

## 3. Demos

Four `class: demo` slides (11, 19, 29, 42), one `class: room` (33), three
`class: live` (15, 16, 23). All components on the kit of design 6.4
(`DemoFrame`, `DemoButtons` with `reset` last, `DemoReadout`, `useDemoSync`,
`fmt.js`), diagram demos in the slides' sans, data by a `src` prop, no
constants inside a component.

### 3.1 With the room (slide 33)

- **Props** (listed in the lecture page's "For the lecturer" block): three
  A4 sheets per round, two rounds, each with the same three numbered lines;
  two pens of different colours; a blank sheet for the merger.

  ```text
  1  The twelve monthly means of CO2
  2  measured at Mauna Loa in 2024,
  3  and a script that averages them.
  ```

- **Round 1.** Volunteer A is asked to say where Mauna Loa is (line 2);
  volunteer B to say what the script prints (line 3). Each edits alone,
  back to the room. The third volunteer copies both edits onto the blank
  sheet. Expected: 2 lines changed, 0 questions.
- **Round 2.** Both are asked to give the unit, ppm, in line 1. Expected:
  two different versions of line 1, 1 question: the merger cannot copy
  both, and the room decides.
- **The slide** carries both numbers as labels of its diagram before the
  round is played. 7 min: three volunteers to the front, two rounds, the
  merged sheets read aloud. On the skip day round 1 is told and only round
  2 is played (4 min).

### 3.2 `GitPlaces` (NEW, priority 1; slide 19, and For the Curious)

| | |
|--|--|
| Draws | four columns: working folder, staging area, repository, GitHub; in each the version of `README.md` it holds, as a card with a version label (v1, v2, v3) and its last line of text; the first three columns inside a frame "this laptop" |
| Prop `stage` | `laptop` (slide 19): the GitHub column is drawn empty and dimmed, labelled "not connected yet"; no line of the readout names `origin`. `github` (For the Curious): the state after slide 19, the GitHub column labelled "empty repository", one step, push |
| Controls | `laptop`: buttons add, edit, commit, restore, reset. `github`: push, reset. A replay of the recorded steps: the button of the next step is lit, the others dimmed |
| Printed | the `git status --short` line of the state (` M`, `M `, `MM`, nothing); the sentence of the long form ("Changes not staged for commit", "Changes to be committed", "nothing to commit, working tree clean"; in `github` after the push "Your branch is up to date with 'origin/main'."); the commit's two lines when it is made (`[main 2e63716] …`, `1 file changed, 4 insertions(+)`); who can see the newest version ("this laptop only"; after the push "everyone with the address") |
| Behaviour | add copies the working folder's version to the staging area; edit makes the next version in the working folder only; commit copies the staged version to the repository (a new dot with its id from the data); restore puts the staged version back into the working folder and shows the lost edit in `--warn` for one step; push copies the three commits to GitHub |
| Data | `public/data/p05_places.json`, written by `p05_data.py` from the build script: the status lines and ids are Git's real output in each state of the story (the states of slides 18, 19 and 23) |
| Opening state | `laptop`: the working folder holds v2 (the README with its Result section), the staging area and the repository v1 (`f89c96f`); status ` M README.md`: the state slide 18 leaves. Every id on screen is an id of a slide before it or of this press |
| Header lists | the numbers checked against slides 14 to 19 and 23 |

### 3.3 `CommitGraph` (NEW, priority 1; slide 42, and For the Curious)

| | |
|--|--|
| Draws | commits as dots on lanes, oldest at the left, each with its short id and the first line of its message; lanes labelled by repository and branch; a commit with two parents with two lines into it; a stretch of commits not drawn one by one as a dashed line with its count; beside the graph the text `git log --oneline` (stage "alone") or `git log --oneline --graph` (stage "together", scene "shared") gives for the commits drawn so far |
| Controls | buttons commit, revert, branch, merge, pull request, squash merge, reset; prop `stage`: `alone` or `together`; in `together` a prop `scene`: `shared` or `fork` (each slide plays one scene, no switch on screen) |
| Behaviour | a replay of recorded histories, not a sandbox: the button of the next recorded step is lit, the others dimmed, so every id on screen is an id of the slides. `alone`: `aad8806`, `f89c96f`, `2e63716`, `ad42fb5`, then revert: `007e2ba` drawn as a new dot with an arrow back to the commit it undoes. `together`, scene "shared": `2bf681e`, then `983a52e` (Tomas) and `2e9914a` (Smiltė) on two lanes, merge `027d3e9`. Scene "fork": lane `root-project/root master` from `e9d8214` over a dashed stretch "54 commits" to `25e9e46`; branch draws the lane `nusense/root rhatcher/fix_year_2038` leaving `master` at `e9d8214`; commit draws the three commits of 11 December; pull request draws the arrow "#24588"; commit draws the four of 14 December as they are (`138c42e`, then `0769ce4` and `f8dd03b` side by side, then `2e0f1ad` joining them); squash merge draws the one commit `cc20cb7` on `master` after `25e9e46`, with no line from the branch into it |
| Printed | the log text; the count of commits; "2 parents" for `027d3e9`; "1 parent" and "7 commits → 1 commit" for `cc20cb7` |
| Data | `public/data/p05_graph.json`: the practice repository's graph from the build script; ROOT's seven branch commits with their parents, the merge base, the count 54 and the two `master` commits from GitHub's API |
| Opening state | `alone`: one dot, `aad8806`; `together`, scene `fork` (slide 42): the lane of `root-project/root master` and the lane `nusense/root rhatcher/fix_year_2038` already leaving it at `e9d8214`, as slide 38's strip ends, so the first press is "commit" (4 presses); scene `shared` (For the Curious): one dot `2bf681e` |

The stage "alone" and the scene "shared" are not on the main path: they
play on the For the Curious slides "The History as a Line of **Commits**"
and "Two Pushes and a Merge on the Commit **Graph**". On the main path the
two parents of the merge `027d3e9` are said in the note of slide 42.

### 3.4 `DiffHunks` (NEW, priority 1; slides 11 and 29)

The name is the code's: a hunk is Git's word for one block of changed
lines with its unchanged neighbours. The word is not shown on a slide; the
slides say "changed lines" and "block".

| | |
|--|--|
| `mode="pair"` (slide 11) | two versions of one file side by side, the changed lines lit; a button "as a diff" turns them into one column with `-`, `+` and unchanged lines; readout: "1 file changed, 1 insertion(+), 1 deletion(-)" and, from the data, the mean before and after (424.60, 424.83 ppm). Data: `p05_diff_table.json` (the two texts and Git's diff of them) |
| `mode="stat"` (slide 29) | the list of files of a recorded `git status --short` and `git diff --stat`: per file a bar of `+` and `-` with the counts, new files marked `??`; a click on a file opens its changed lines; every path under the prop `guard` (here `data/raw`), its lines and its new files in `--warn`; a switch "after the restore" shows the list as it is after slide 30 |
| Printed (`stat`) | Git's summary line as it printed it, with its recorded numbers ("2 files changed, 14 insertions(+), 13 deletions(-)" in the dry run's shape); "asked for: README.md"; the count of files changed or made outside what was asked |
| Data | `p05_agent_diff.json`, parsed by `p05_data.py` from the real `git status --short`, `git diff --stat` and `git diff` of the recorded run and the content of its new files (section 4), with the tool and the date |
| Opening state | `pair`: two versions; `stat`: the file list, nothing open |
| Reuse | every later machine check that reads an agent's diff takes the component with its own `src` |

### 3.5 Live (slides 15, 16, 23)

One prepared folder `co2-2024` with the three files and no `.git`, made by a
ten-line block of the lecture page's "For the lecturer" (heredocs; nothing
is handed out and no file sits beside the deck), and an empty repository on
the lecturer's GitHub account with an SSH key in place. Each live slide
carries the recorded lines, so a dead network costs nothing. The lecturer's
ids differ from the slides'; the note of slide 16 says so. Minutes: 3, 3
and 4 (the push waits for the network and the page is reloaded).

### 3.6 Existing components

`FormulaSteps` as it is, in For the Curious only (`mode="stack"`), with
the subset of TeX the style guide states for all decks (`\div`, `\frac`,
`\times`, `\approx`, `\leftarrow`, `|`, `e^{}`, `%`); this deck uses
`\div`, `\times` and powers; `MCQ` as it is; `QuickCheck`,
`MachineCheck`, `DataCard` from the shared brief. No clip. The 2026 figures
of `figures/src/git.py` are redrawn (1.1), none
dropped but `git_flow`, `git_commit_tree`, `git_history`, which move with
their slides to For the Curious.

## 4. The machine check and the CERN link

### 4.1 Machine check (slides 28 to 30)

- **Prompt as a student writes it:** "clean the data and update the README",
  given to a coding agent in the folder `co2-2024` at commit `007e2ba`
  (five commits, a clean working folder).
- **Prompt as a specification:** "Change nothing under `data/raw`. Write a
  cleaned copy of the table to `data/processed/` with a script in
  `scripts/`. Add one section to `README.md` that says what the script
  does. Show me `git status --short` and `git diff --stat` when you are
  done."
- **Tools and runs:** one coding agent on the lecturer's laptop (tool,
  version, plan and date recorded on the slide; agents mostly need a paid
  plan, so this is the lecturer's demonstration) and one free chat tool
  given the three files as text, its answer saved over them. Three runs
  each of the first prompt, one of the specification. Before each run
  `git status` is clean; after it `git status --short`, `git diff --stat`,
  `git diff` and a copy of every new file are saved (a new file is in no
  diff), then `git restore .` and `git clean -fd`.
- **Expected failure, an expectation to confirm:** the raw table rewritten
  in place (decimal commas to points, `;` to `,`, the month split in two
  columns), up to 13 lines removed and 13 added under `data/raw`; a cleaned
  copy written beside it into `data/raw`; the script edited to read the new
  form; files nobody asked for. It is not a transcript and is not shown as
  one.
- **What the slides show:** the real run that changed the most files, with
  its date and tool. If no run touched `data/raw`, the slides show that
  run: the list, the check, and the check passing in `--ok`.
- **The check:** `git status --short -- data/raw` must print nothing. It
  lists changed files and new files alike; `git diff --stat -- data/raw`
  would pass a run that wrote a new file there, because Git has no version
  of it to compare. If the status prints: `git restore data/raw` for a
  changed file; for a new file `git clean -n -- data/raw`, then `-f` (or
  the file moved to `data/processed` by hand); then the status again, and
  `python scripts/mean_co2.py` must still print `12 424.6`. A mean that
  still prints 424.6 does not show the table is
  unchanged; the empty status does. All five commands were run in the dry
  run on a hand-made change of the expected kind (computed).
- **Lecture page:** under "Lecture notes", a block "Machine check" with
  both prompts, the tool, the date, the saved `git status` and `git diff`
  of every run in a folded box, and how many of the runs changed or added
  a file under `data/raw`.
- **Position:** two slides, as design 6.1 row 10 has it: slide 28, the
  machine's answer beside the hand number ("one file, `README.md`"), at
  minutes 60 to 63 of 117.5, inside 50 to 80; slide 30, `part="check"`,
  where the checking number exists (0 lines under `data/raw`), ending at
  minute 68.5, 49 min before the end. Slide 29 between them is the demo
  that reads the list (3 min).

### 4.2 CERN link (slide 43, and the pull request of slides 38 to 42)

- The lecture's second example is the link: pull request #24588 of ROOT,
  `github.com/root-project/root/pull/24588`.
- Slide 43: `gitlab.cern.ch/lhcb/Moore/-/merge_requests` (public; 5725
  merged on 17 Dec 2026, project made 4 May 2015; Moore is LHCb's trigger
  application, wording *verify* against the project's own description) and
  `gitlab.cern.ch/atlas/athena` (public; 3007 forks; GitLab gives no
  total above 10 000 merge requests). Both pages answered on 17 Dec 2026;
  open them again on the day and print the date of the count.
- Practice named: review before a change enters the collaboration's
  software.

## 5. Recap, For the Curious, Check Yourself, glossary

**Recap:** the table of slide 50; its row labels are the four section
keywords.

**For the Curious** (`layout: section`, `# For the **Curious**`, 0 min), in
this order, from L06 unless marked, with the practice repository's names
and ids:

1. The Year 2038: Where a 32-Bit Count of Seconds **Ends** (NEW). The
   ladder row of section 2, every rung in `<FormulaSteps>`: 3 bits hold 0
   to 7 = 2³ − 1 (a table of the eight patterns); `Int_t` has 32 bits, one
   of them the sign, so 31 count: up to 2³¹ − 1 = 2 147 483 647 s;
   2 147 483 647 ÷ 86 400 s a day = 24 855 days, remainder 11 647 s;
   11 647 s = 3 h 14 min 7 s; 1 January 1970, 00:00:00 UTC plus 24 855
   days 3 h 14 min 7 s = 19 January 2038, 03:14:07 UTC. Check: one second
   later the count reads −2 147 483 648 s, 13 December 1901, 20:45:52 UTC.
2. Find the Commit That Broke a Result by **Halving** (NEW; `git bisect`
   from Seminar 6, section 11). First the small case, figure
   `viz_git_halving_16`: 16 numbered commits (a drawing, not the practice
   repository; the note says so), the script right before them and wrong
   after them, the fault entering at commit 11; four clicks: test 8
   (right), 12 (wrong), 10 (right), 11 (wrong): 16 → 8 → 4 → 2 → 1, 4
   tests. Then ROOT, figure `viz_git_halving_bar`: one bar scaled to
   99 811 commits with the 17 cuts drawn to scale (no dot per commit), and
   the chain 99 811 → 49 906 → … → 2 → 1: 17 tests. The bound in words: "2
   to the 16th is 65 536, fewer than 99 811; 2 to the 17th is 131 072,
   more." Then `git bisect start`, `bad`, `good` and its line "roughly N
   steps", *to record*.
3. What Drive, Dropbox and Word **Keep** (L06's table cut to four rows and
   three columns; Drive: 30 days or 100 versions, Dropbox: by plan, both
   *verify* on the help pages; the lecturer, 20 Oct 2026: "compare with
   proprietary tools").
4. The Commit **Message** (L06: "Vague:" `update`, `fixed stuff`, `final
   version`; "Clear:" `Add the README`, `Give the mean of 2024 in the
   README`, `Correct June to 429,61`).
5. The History as a Line of **Commits** (NEW: `<CommitGraph
   stage="alone">` with the text of `git log --oneline` beside the dots;
   the revert as a fourth and fifth press). Then Two Pushes and a Merge
   on the Commit **Graph** (NEW: `<CommitGraph stage="together"
   scene="shared">`, three presses: "commit" (Tomas, `983a52e`), "commit"
   (Smiltė, `2e9914a`), two dots from `2bf681e`; "merge": `027d3e9`, "2
   parents"; the text of `git log --oneline --graph` beside it). It left
   slide 42 in the coherence pass to keep that demo at four presses.
6. Where the Change Is After Each **Step** (`<GitPlaces stage="github">`:
   the push of slide 23 as one press; the recall slide of a block that
   starts at section 3). What `git status --short` Says in Each State.
   Choose the Undo by How Far the Change Got. Common Git Errors and Their
   Fixes.
7. Where Git Comes From (BitKeeper, April 2005; Git's first commit
   `e83c516`), with ROOT's first commit of 16 May 2000 as a second card
   (NEW).
8. Correct the Last Commit: amend. A Tag Names a Version.
9. The object model, unchanged in order: What Has to Be Kept; A Name Made
   from the Content; What Git Hashes; The Data File Has an Id (the two ids
   of slide 17); A Folder Is a List; The Tree of the Whole Project; A
   Commit; The Objects of One Commit; The Id of a Commit; History Is a
   Graph; A Branch Is a Name for a Commit.
10. Which Data Files Fit in a Repository (with ROOT's 1.6 GB); The Same
    Bytes on Every Laptop: `.gitattributes`.

The squash merge has no slide here: it is on slide 41 and in its note.

**Check Yourself** (`layout: section`, `# Check **Yourself**`, `<MCQ>`,
0 min; answers on the workbook page):

1. `git commit` printed a new id, but a colleague sees nothing new on
   GitHub. Why? (the commit is on the laptop; `git push` sends it) L06.
2. A diff shows one line with `-` and one with `+` in a table of twelve
   rows. What changed? (one row; a changed line is one removed and one
   added) NEW.
3. `git push` answers `! [rejected] main -> main (fetch first)`. What now?
   (pull, settle a conflict if there is one, push) L06.
4. You asked an agent to update the README. `git status --short` prints
   ` M README.md`, ` M data/raw/co2_2024.csv` and `??
   data/raw/co2_2024_clean.csv`. What do you do before committing? (read
   the changed lines of the raw table; `git restore data/raw`; move or
   remove the new file; the status under `data/raw` prints nothing) NEW.
5. A key was committed and pushed, then deleted in the next commit. Is it
   gone? (no: every clone holds the commit that added it; revoke the key)
   NEW.
6. A pull request with 7 commits is merged as a squash merge. How many
   commits does `master` gain, and how many parents has the new commit?
   (1 and 1) NEW.

**Glossary** (`lectures/content/glossary/05.md`, meanings from
`terms.json`; "First on" is the slide's title):

| Term | First on (slide) |
|--|--|
| history | A File as a Sequence of Changes (10) |
| diff | A Change Is Lines Removed and Lines Added (11) |
| working folder, staging area, repository, commit | Where a Change Goes: add, commit, push (13) |
| commit id | What a Commit Keeps (17) |
| remote | A Remote Is a Second Copy (22) |
| push, SSH key | Send the Commits to GitHub: push (23) |
| merge | Two Edits of One Printed Page, Merged by Hand (33) |
| clone, pull | Tomas Clones and Pushes, Smiltė Pulls (34) |
| conflict | A Merge Conflict (36) |
| branch, fork | Fork: a Copy on GitHub Under Your Own Name (38) |
| pull request | Pull Request #24588 of ROOT, as Opened (39) |
| review | The Review of Pull Request #24588 (40) |
| secret | A Key Committed and Deleted Is Still in the History (47) |
| `.gitignore` | Keep Files Out of the Repository: .gitignore (48) |

Twenty terms, the list of design 8 for P5. Three more words are set bold
where they are defined and are not in that list: untracked (14), squash
merge (41), parent (42); open question 8. Defined again here in the list's
words, each as a fragment of a caption written out in section 2: mark
(slides 3 and 7), script and mean (8), checksum (17); machine check by the
form of slide 28.

**Lecture page** `lectures/workbook/docs/lectures/lecture_5.md`: the plan
by slide numbers; "Uses" and "Used later in" (1.3); "Lecture notes" keyed
to the ranges 3–5, 7–12, 13–20, 21–23, 25–30, 32–37, 38–44, 46–49, with the
words the slides leave out (why the staging area exists, what "fetch
first" means, why a raw file changes only when its source does, what a
squash merge leaves on the request's page); the machine-check block; "For
the lecturer": the folder block, the room props, the three live slides
with minutes, the skip list.

## 6. The seminar

`lectures/workbook/docs/seminars/seminar_05.md`, `# Seminar 5 · Git and
GitHub`, `<!-- ~120 min -->`, built from the 2026 page `seminar_06.md` by
`docs/seminar-page-recipe.md`. Tool of the week: Git, with GitHub in the
browser. Every output on the page comes from a real run in zsh and in Git
Bash when the page is built, with two test accounts for Part 3.

**Today's question:** your partner proposes a change to your repository:
what exactly does it change, and do you take it?

**If time runs short:** leave out example 7 (the conflict in the editor);
the lecture settles one on a slide.

### Part 1 · Set up (27 min)

1. **Check Git, give it your name** (6 min): `git --version`; `git config
   --global user.name`, `user.email`, `init.defaultBranch main`,
   `pull.rebase false`, `core.autocrlf false`. From Seminar 6, section 1.
2. **A GitHub account, an SSH key, two-factor sign-in** (16 min): the
   account (GitHub sends a code by e-mail); `ssh-keygen -t ed25519`; the
   public half pasted under Settings, SSH and GPG keys; `ssh -T
   git@github.com`; two-factor sign-in with an authenticator app. New; the
   account step from Seminar 6, section 2. Sixteen minutes for a full room
   with e-mail codes and phone apps; if the accounts are made at the end
   of Seminar 4 (open question 4), this step is 11 min, Part 1 is 22 and
   example 7 gets its 8 min back.
3. **A new folder and the environment** (5 min): `mkdir ~/s05`, `cd
   ~/s05`; then the fixed Part 1 block of `docs/seminar-page-recipe.md`,
   copied as it stands there (its one tested form of making `analysis`,
   chosen on Windows and macOS before any page is built; this brief does
   not pick it): `-c conda-forge`, `python=3.14`, the week's library,
   `conda activate analysis`, and `conda env export --from-history >
   environment.yml`. The week's tool is Git, checked in step 1 and not
   installed into `analysis`; Part 3's script uses Python's standard
   library only, so the block installs no package beyond `python=3.14`,
   and the page says so in one line.

**Check:** `ssh -T git@github.com` greets you by your account's name.

### Part 2 · Showcase (33 min; the lecturer runs, the room watches or types along)

4. **A repository made from an empty folder and published** (10 min).
   Idea: add, commit, push, each one step. Outline: the thirteen lines of
   the table, the nine-line script and the README typed from the page
   (heredocs); `git init`; `git status --short`; `git add`; `git commit`;
   a new empty repository on GitHub; `git remote add origin
   git@github.com:NAME/co2-2024.git`; `git push -u origin main`. Output
   *to record*: the three status lines, `12 424.6`, the
   push. **Notice:** the id on GitHub's page is the id in the terminal.
   **Ask the room:** after `git commit` and before `git push`, who can see
   the commit?
5. **An LLM asked to "clean the data and update the README"** (8 min).
   Idea: the list of changed and new files is read beside what was asked.
   Outline: the prompt of 4.1 to a coding agent, or to a free chat with the
   three files pasted and its answer saved over them; `git status
   --short`; `git diff --stat`; `git status --short -- data/raw`; `git
   diff -- data/raw`; `git restore data/raw`; `git clean -n -- data/raw`,
   then `-f` if it lists a file; the status under `data/raw` again, empty;
   the prompt as a specification; `git add README.md`, `git commit`.
   Output *to record*. **Notice:** `git diff` lists the changed files Git
   knows; new files appear only in `git status`. **Ask the room:** the
   script still prints `12 424.6`: is the raw table unchanged?
6. **A real history read: the same year in four versions** (8 min). Idea:
   a history answers who, when, why. From Seminar 6, sections 4 and 5:
   `git clone https://github.com/datasets/global-temp.git` (data of NASA
   GISS and the Met Office packaged by datahub.io, CC BY 4.0; 76 commits
   on 17 Dec 2026, computed; 243 KiB in November, *verify*); `git
   rev-list --count HEAD`; `git log -- data/annual.csv`; `git grep
   "GISTEMP,1998," ID1 ID2 ID3 ID4 -- data/annual.csv` (0.61, 0.64, 0.605,
   0.6083 on the page of November 2026, *verify*); `git blame -L` (the
   2026 page's `git log -S` is left out to keep the 8 min). **Notice**
   and **Ask the room** as on the 2026 page.
7. **A conflict in the editor** (3 min). From Seminar 6, section 6, cut to
   a look: the conflict of the lecture's slide 36 made by four lines from
   the page, the markers in the editor, its Accept buttons, `git add`,
   `git commit --no-edit`. The lecturer runs it; nobody types along.
8. **A pull request read on GitHub** (4 min). Idea: a review is a diff
   read by someone else. In the browser:
   `github.com/root-project/root/pull/24588`, tabs Conversation (the three
   review notes), Commits (7), Checks, Files changed (4 files, +271 −35).
   **Ask the room:** which commit of the seven answers the reviewer's
   first note?
9. **Library card.** The table of Seminar 6, section 8, plus: `git init`,
   `git status --short`, `git add`, `git commit -m`, `git diff --stat`,
   `git restore`, `git clean -n`, `git remote add`, `git push -u origin
   BRANCH`, `git switch -c`, `ssh-keygen`, `ssh -T`.

### Part 3 · The problem (45 min, in pairs, any tools, LLMs included)

Data: NASA's GISTEMP monthly record in `data/monthly.csv` of
`datasets/global-temp`, at
`raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv`
(CC BY 4.0; 3883 lines on 17 Dec 2026, header `Source,Year,Mean`; its
size in bytes *to record*). The rows `GISTEMP,2024-01` to `2024-12` read
1.25, 1.43, 1.39, 1.32, 1.16, 1.23, 1.2, 1.3, 1.21, 1.34, 1.29, 1.26 °C
above the mean of 1951–1980; sum 15.38, mean 1.28 °C (computed on 17 Dec
2026; NASA recomputes the record every month, so the page is rerun when
built).

- **Each student first:** a new folder `temp-2024`; `curl -o
  data/raw/monthly.csv` saves the whole file as it arrived, header
  included (no `grep` into `data/raw`: a file cut by a command is not
  raw); a README with the source and the licence; `conda env export
  --from-history > environment.yml` run again in this folder (the
  `analysis` of Part 1); commit; publish as a public repository.
- **Predict.** Your partner will send a pull request titled "Give the mean
  of 2024 in the README". Write down how many files and how many lines it
  should change, and the mean you expect (one reason).
- **Solve.** Fork your partner's repository; clone the fork; `git switch
  -c mean`. Commit 1: a script that reads `data/raw/monthly.csv`, keeps
  the twelve rows that start with `GISTEMP,2024-` and prints their mean,
  and one line of the README with it. Commit 2: change one digit of one
  month of 2024 in `data/raw/monthly.csv` (the page says so openly: the
  review has to find it). Push the branch; open the pull request with the
  title above. As the owner: Files changed; a comment on the line that
  should not be there; Request changes. As the author: `git revert` the
  second commit, push. As the owner: Approve; in the merge button's menu
  choose "Create a merge commit", not "Squash and merge"; `git pull`. The
  page says why: a squash would write the digit and its revert as nothing,
  and the history the next check reads would not show that the raw file
  was ever touched.
- **Check the machine's work.** (1) The counts of Files changed beside
  your prediction. (2) `git log --oneline -- data/raw` after the merge:
  three commits, the one that added the file, the changed digit and its
  revert (one commit only if the request was squashed). (3) The mean by
  hand, 15.38 ÷ 12 = 1.28, against the script's line. (4) If an LLM wrote
  the script or the description: each sentence of the description against
  a line of the diff.
- **Hand in.** The fixed hand-in block of `docs/seminar-page-recipe.md`,
  as every seminar page has it: the script (the one written for the
  partner's repository, at its address in the pull request),
  `environment.yml` (committed in `temp-2024`), one result line, and the
  check log of three lines, "the prediction, the check, its number",
  added to the student's `AI_USE.md`, kept from Seminar 1 on. Here: the
  result line is the mean of 2024 the script printed (1.28 °C above the
  mean of 1951–1980 on 17 Dec 2026); the check log reads, for example,
  "predicted 2 files and a mean near 1.3; Files changed, then 15.38 ÷ 12
  by hand; 3 files, one under `data/raw`, and 1.28". This week adds the
  address of the pull request and the output of `git log --oneline
  --graph`; the two sentences of what was asked to be changed, and why,
  are the pull request's description.
- **Hints** (folded): the six commands from fork to push; where Review
  changes is; where the merge button's menu is; a revert pushed to the
  same branch joins the request. **One solution** (folded) with its real
  outputs, *to record*.
- **With project data:** the same on the student's own project
  repository: the partner proposes one change by pull request.

### Part 4 · Show and discuss (15 min)

Two pairs show their pull request. Questions with folded answers: the
title said one file and Files changed showed two: what do you do when an
agent's diff shows the same; after the revert the history holds the change
and its opposite: why not delete the commit; a key was in the reverted
commit: is it gone. The idea in one sentence: a change enters a shared
history after someone else has read its diff.

### Optional

`git bisect` on `global-temp` (Seminar 6, section 11). **The project
step** (design 3.2 names it "P5 seminar, project step": the week in which
a project's environment file and rebuild script first enter a
repository): the project's repository published, with `README.md`, the
project's `environment.yml`, and its `rebuild.sh` where it has one,
committed; a `.gitignore` for results, large data and keys; and
`AI_USE.md`, with the check logs kept since Seminar 1, committed.

## 7. Timing, gates, facts to verify, open questions

**Timing convention** (the shared brief's, one scale for all decks): a
demo slide 3 min plus 1 per predicted press beyond three (slide 11, one
press: 3; 19, four presses: 4; 29, three presses: 3; 42, four presses:
4); a `FormulaSteps` slide 2 to 3 (none on the main path); the room 5 to
8, stated (slide 33: 7); clips counted (none). Other slides keep the
minutes of their notes.

**Timing by the notes:** opening 9, History 44.5, Undoing 15, Together
38.5, Answers 10.5: 117.5 min on 50 slides (band 105–145; the shared aim
110 to 118; the skip list gives 111.5). Alone (opening, History, Undoing)
68.5, Together (Together, Answers) 49. Demos 14 min (3, 4, 3, 4), room 7,
live 10 (3, 3, 4), machine check 8.5 (3, 3, 2.5), quick checks 6, CERN 2.
Against the revision before the coherence pass (119.5): slide 29 −1 (three
presses), slide 42 −1 (the fork scene alone, opening where slide 38 ends;
both scenes would have cost 9 on the convention). Against the first
version of this brief: out of the main path went the arithmetic of 2038, the
table of
Drive, Dropbox and Word, the commit-message slide (its rule is the caption
of slide 16), the line-of-commits demo, the branch slide (folded into 38)
and halving; in came the clone and pull slide, the resolution of the
conflict and a fifth Quick check. The last new idea (`.gitignore`, slide
48) is followed only by the answer (2 min) and the recap (1 min). Seminar:
27 + 33 + 45 + 15 = 120 min (Part 1 gained the recipe's environment
block, 2 min; example 6 gave 2).

**Gates:** `pnpm qa --only 05-git-and-github` with `check-style.mjs`
failing on any finding; `pnpm timing:check`; `node scripts/slide-words.mjs
05-git-and-github --max 25` (the budgets of section 2 leave no slide over
23); `scripts/check-demos.mjs` on the three new components; `mkdocs build
--strict` without `-q`; screenshots read as contact sheets, the magic-move
slides (4, 14, 21, 25, 26, 30, 34, 36, 46, 47) at every click; heavy
renders under `flock /tmp/slidev-stage-shots.lock`. The build script is
run twice in two folders and its 13 ids compared. Before the deck is
handed back, every `# ` title is listed and put through the title test of
the skill `writing-lecture-slides`; every content title carries one bold
keyword, as in the brief of P6 and in Lecture 9.

**House rules that bind this deck:** no library call on a slide; no
question-first slide (questions are in `**Ask:**` or a Quick check); no
slogan; no other lecture named in visible text and no note that says what
a later lecture does; U+2212 in prose, the hyphen only inside diffs and
commands; every figure vector, and no screenshot of a web page (slide 39
is set as text); zsh and Git Bash in one card, tools both have (`git
rev-list --count` in place of `wc -l`, whose padding differs); nothing
sends the room to a file.

**Facts to verify when the deck is built:**

1. ROOT's commit count on a clone (`git rev-list --count master`; 99 811
   by the API on 17 Dec 2026) and the 17 halvings of the For the Curious
   slide that follow from it.
2. `git show --stat cc20cb7` on a clone: the date line and its zone, the
   width of the short id, the four stat lines.
3. `git blame -L 55,55 core/base/inc/TTimeStamp.h` still names `cc20cb7`
   (a later commit may touch the line); who wrote `Int_t fSec` before it;
   that "R. Hatcher 30/9/2001" in line 2 and the commit's author are one
   person (the same name; said only in a note).
4. The 14 commits of `TTimeStamp.h` at its path, and the count with
   `--follow`.
5. Pull request #24588 on the day: the quotes, the times, 7 commits (3
   when it was opened), the two parents of `2e0f1ad`, the merge base
   `e9d8214` and the 54 commits between it and `25e9e46`, the 205 lines of
   "add unit tests", 3869 tests and 75 886 runs, that it is still public
   and unchanged. Checked through GitHub's API on 17 Dec 2026.
6. 718 authors and 1645 forks of ROOT; the wording "the ROOT team at
   CERN and its contributors". The author count is not confirmed.
7. The licence and citation rows of the shared entry `co2-mlo` (P4's
   header quotation and the citation NOAA asks for, P4's verify item),
   and that the twelve rows of 2024 are unchanged (NOAA revises recent
   months); 824 rows grows by one a month.
8. The table as a real export of a spreadsheet set to Lithuanian: 13
   lines, 194 bytes, LF line endings; then the two checksums of slide 17.
9. The quote of *Pro Git*: wording, edition, licence. Not confirmed.
10. Drive's 30 days and its limit of 100 versions; Dropbox's days of
    version history by plan (For the Curious). Not confirmed.
11. GitHub Blog, 1 April 2025: 39 million leaked secrets in 2024. Not
    confirmed.
12. CERN GitLab: 5725 merged merge requests of `lhcb/Moore`, 3007 forks
    of `atlas/athena`; that the project's own page describes Moore as
    LHCb's trigger application; how each experiment's guide describes
    forks and branches.
13. The machine check: every run recorded; whether any changed or added a
    file under `data/raw`.
14. `datasets/global-temp`: the commit count (76), its size, the four
    values of 1998, the 3883 lines and the byte count of
    `data/monthly.csv`, the twelve GISTEMP rows of 2024 and their mean
    1.28.
15. Every Git output of the slides replayed with the Git version the room
    installs from conda-forge in autumn 2027 (the dry run of this brief:
    2.56.1), in zsh and Git Bash; the width of the id `git blame` prints;
    the wording of `git pull` on diverged branches without `pull.rebase`.
   Among them the script's line `12 424.6` (`12 424.83` with June at
   `429,61`), computed here with Python 3.14.4, and its 257 bytes with LF
   line ends on Windows as on macOS.
16. The time zone of the practice repository's dates on the lecture's
    date (+0300 until the last Sunday of October, then +0200).
17. That 2⁶³ − 1 s is about 292 billion years (computed with a year of
    365.25 days), if the note of slide 5 keeps the number.
18. GitHub's sign-up, SSH-key and two-factor screens, and the names in
    the merge button's menu ("Create a merge commit", "Squash and merge"),
    as they are in autumn 2027.

**Open questions for the lecturer** (the recommended option is the one
written above):

1. The pull request names real people by their public GitHub names
   (author, reviewer). Recommended: show them as the public page does, no
   e-mail address. Test for a replacement: merged, from a fork, one
   reviewer other than the author, at least one comment on a line, a
   change a first-year student can read.
2. The raw table as a Lithuanian spreadsheet export (`;`, decimal comma)
   or with decimal points.
3. The PhD Comics cartoon of L06's "Versions Kept as Copies" is left out:
   slide 9 now holds the listing and the two copies, and a bitmap would
   need twice its displayed size and a credit line. It can return on a
   slide of its own in For the Curious.
4. The account, the SSH key and two-factor sign-in take 16 min of
   Seminar 5. With the account made at the end of Seminar 4, the step is
   11 min and the conflict in the editor has 8 min, not 3.
5. Four sections in the deck for the design's two parts (pauses after 53.5
   and 68.5 min).
6. The main path is 117.5 min, inside the shared aim of 110 to 118 and
   2.5 over the design's 115. Alone is 68.5 against the design's 62;
   Together is 49 against its 50. The next cuts, if the lecturer wants
   115: slide 10 for good (2 min) and the Quick check of slide 37 (1 min),
   or the ROOT clicks of slide 21 (1.5 min); a cut of a slide stays inside
   the design's 50 to 62 slides only if another slide comes in.
7. Halving a history is in For the Curious, not on the main path as the
   design's P5 row has it ("halving a history in words"). P6 builds
   halving from nothing one week later. The brief of P6 lists a For the
   Curious slide "Halving a History of 60 000 Commits: 16 tests"; ROOT's
   count gives 99 811 and 17, and the two decks should print the same
   numbers.
8. The terms untracked, squash merge and parent are defined on slides 14,
   41 and 42 and are not in the design's list of twenty for P5. Add them
   to `terms.json` (23 rows, inside the glossary's 8 to 25) or leave them
   out of the glossary.

## 8. Critic notes

What was done with each of the 18 issues of the review of 17 December
2026. The issues cite the slide numbers and ids of the first version; the
two maps at the end translate them into those of the second dry run, and
the map at the end of section 9 takes those to the ids used above.

1. **Clone and pull missing.** Fixed: new slide 34, from L06's two slides,
   with Tomas's clone, his commit `3096c45` and push, and Smiltė's
   fast-forward pull, all computed. It is the glossary's first-on slide
   for clone and pull. The note says why Tomas may push (a collaborator).
   Slide 26 now pushes the revert, so that the clone has it.
2. **Slide 5.** Fixed with the critic's second option: the line as before
   and after in two boxes, the caption defines the count of seconds since
   1 January 1970 and gives the year 2038, the arithmetic is the first For
   the Curious slide with every rung and has its ladder row. The real
   block of the diff is the Quick check of slide 12.
3. **Slide 52.** Fixed with the critic's second option: the answer slide
   (49) holds the blame line and the table only; halving is in For the
   Curious with `git bisect`, built from 16 commits and 4 tests, with a
   scaled bar and the bound in words. The exit object is the search
   itself: one commit found among 99 811. "Where next week starts" is
   deleted; no note says what a later lecture does. This departs from the
   design's P5 row (open question 7).
4. **Squash merge.** Fixed: the line is in the table of slide 41, the
   explanation in its note, the button of the fork scene reads "squash
   merge" and prints "1 parent". One correction to the critic's text: "2
   parents only for the practice merge" does not hold for the picture,
   because the seventh commit of the real branch, `2e0f1ad`, is itself a
   merge with two parents (GitHub's API, 17 Dec). The scene draws the
   branch as it is; the readout prints the parent count for `bd44b95` and
   `cc20cb7` only, and the note of slide 42 has an "If asked".
5. **The machine check and new files.** Fixed: the check is `git status
   --short -- data/raw`, shown on slide 30 with `git clean -n` and `-f`;
   the note is rewritten; section 4.1, seminar example 5 and Check
   Yourself 4 follow. The five commands were run in the dry run.
6. **`GitPlaces` before its commands.** Fixed by a third arrangement,
   stricter than either option: the demo is slide 19, after `git init`,
   `add`, `commit` and `git diff` have been typed (14 to 18), and it opens
   in the state slide 18 leaves, so every id on screen is already on a
   slide or is made by the press. The GitHub column is drawn "not
   connected yet". Placed at old slide 16 with the state of slides 18 and
   19, as the critic's second option has it, the demo would still have
   shown a commit two slides early. The full stage with the push is a For
   the Curious slide and the fallback of the live push; it is not on the
   main path, to keep the time.
7. **`git init`.** Fixed: slide 14 opens with `git init` and its line;
   the note names `git config`; slide 23's note explains `-u`.
8. **What a commit keeps.** Fixed: row 1 reads "every file of the project
   as staged, a snapshot", and the table is that of the second commit,
   `2cf00e7`, which keeps three files though it added two (the first
   commit has one file and cannot show the difference). The two checksums
   of the table are computed and on the slide; checksum and hexadecimal
   are defined in the caption; "other content, another id" is deleted.
9. **The conflict left open.** Fixed: a third click on slide 36 with the
   resolved line, `git add`, `git commit --no-edit`, `git push`, all
   computed, and the "If asked" on `pull.rebase` (the stop was reproduced
   with Git 2.56.1).
10. **Word counts.** Fixed: every slide has a word budget counted as the
    script counts; the largest is 23. Old slide 15: three one-line cards
    (new 13, 14 words). Old 50: new 47, 23 words. Old 36: the numbers are
    labels of the diagram (new 33, 9 words). Old 42: two pipe tables (new
    39, 21 words). Old 9: merged with old 10, no cartoon, 0 words.
11. **Titles, captions, section lines.** Fixed as proposed, with three
    differences. Slide 5 keeps "The Line of `TTimeStamp.h` That
    **Changed**": after issue 2 it shows one line, so "The Two Lines"
    would now be the inaccurate title; the block with two pairs is on
    slide 12 under "Reading a **Diff** of ROOT". Old slide 22 is "Which
    Edits git commit **Stores**", because its task changed (below, 12).
    Old slide 21 left the main path; its caption, reworded as proposed, is
    the caption of slide 16. Every content title carries a bold keyword.
12. **Quick checks.** Fixed: slide 12 asks for the removed and added lines
    of the real block; slide 27 is the new Quick check of Undoing; five in
    all. Two additions: the Quick check after `GitPlaces` (20) now uses two
    files, because the demo has just shown the one-file case; and slide 37
    has other times than slide 35, so that it is a task and not a second
    reading of that slide.
13. **Factual risks.** (a) Fixed on slides 4, 41 and 49 and in 1.1. (b)
    Fixed: the note of slide 38 says only that he pushed his branch to his
    fork. (c) Fixed and checked through the API: four commits on 14
    December; "add unit tests" adds 205 lines in 2 files, 203 of them the
    test file. (d) Fixed: "3 days 13 hours" everywhere, the exact value
    once in 1.1. (e) Kept in the verify list as not confirmed; Moore is
    "LHCb's trigger application". (f) Fixed in the build script's
    settings. (g) Done for this revision with Git 2.56.1 from conda-forge:
    one difference from 2.47.3 (the width of the id `git blame` prints),
    recorded in 1.1 B. The version the 2027 room installs is still to be
    replayed (verify 15).
14. **Timing.** Fixed in part. The minutes are re-estimated as asked and
    the three slides moved; Together is at 50. The main path is 119.5 min,
    not 115. The cuts and additions the critic named bring the first
    version's 122 to 119. The re-estimates add 6.5 (the room activity +2,
    the push +1, the graph +1, the Quick check of slide 12 +1, slide 5 at
    2 min and not 1, slide 30 +0.5) and the fifth Quick check 1: 126.5.
    Further cuts take 7: the commit-message slide (2), halving off the
    answer slide (1), the two copies slides merged (1), the branch slide
    folded into the fork slide (1), the four section slides at half a
    minute (2). Cutting further would take from what the lecturer asked
    for on 27 October (add, commit and push one step at a time) or from
    the machine check; open question 6 names the next candidates.
15. **Two parts.** Fixed: the claim in the header is corrected (Alone by
    itself, or both), with the 5-minute recall a block starting at section
    3 would use; it is not on the main path. Slide 10 is drawn on the
    README's three versions, so the table's June value first changes on
    slide 34 and is settled on slide 46.
16. **Notation and glossary.** Fixed: the script's counter is `count`
    (the script is now 207 bytes and every id after the first changed);
    the readout prints Git's own summary line; "hunk" is not shown on a
    slide; the recall definitions are written into the captions of slides
    3, 7, 8 and 17.
17. **Seminar.** (a) Fixed: "Create a merge commit", with the reason. (b)
    Fixed with the first option: the whole file is saved as
    `data/raw/monthly.csv` and the script picks 2024. (c) Fixed: Part 1 is
    25 min, example 7 is 3 min; open question 4 keeps the alternative. (d)
    Fixed.
18. **Slides 40 and 42.** Fixed: the branch is defined on the fork slide
    (38) with `rhatcher/fix_year_2038` and the branch slide is gone; the
    request's header is two pipe tables set from the API's data.

Found while revising, outside the 18 issues: the merge message carries the
stand-in's local path, so the ids after the merge depended on the folder
(1.1 B, point 1); the branch of the real pull request left `master` 54
commits before the commit the squash sits on, and its last commit is a
merge (1.1 A; slides 38 and 42).

**Slides, first version → this version.** 1–8 unchanged; 9 and 10 → 9;
11 → 10; 12 → 11; 13 → 12; 14 → For the Curious 3; 15 → 13; 16 → 19;
17 → 14; 18 → 15; 19 → 16; 20 → 17; 21 → For the Curious 4; 22 → 20;
23 → 18; 24 → For the Curious 5; 25 → 21; 26 → 22; 27 → 23; 28 → 24;
29 → 25; 30 → 26; new → 27; 31 → 28; 32 → 29; 33 → 30; 34 → 31; 35 → 32;
36 → 33; new → 34; 37 → 35; 38 → 36; 39 → 37; 40 → folded into 38;
41 → 38; 42 → 39; 43 → 40; 44 → 41; 45 → 42; 46 → 43; 47 → 44; 48 → 45;
49 → 46; 50 → 47; 51 → 48; 52 → 49; 53 → 50.

**Ids of the practice repository, first dry run → this one.** The first
eight ids were reproduced exactly with the first version's script before
the rename. `aad8806` unchanged; `ca3bf39` → `2cf00e7`; `77fef7c` →
`4bacddf`; `846675c` → `1a6aa76`; `f2f3dab` → `80142cd`; `99a4ca9` →
`3096c45`; `2d809c8` → `f0db59a`; `6cb7ea8` → `b592aae`; `277367e` →
`bd44b95`; `22e7644` → `a208197`; `a605a0f` → `8dd2a0a`; `920dc12` →
`bac4d74`; `d12e06c` → `b57403b`.

## 9. Cross-course coherence fixes (17 Dec 2026)

What each of the ten fixes changed in this brief.

1. **Division.** No quantity is defined on this deck, so no stacked
   fraction; ÷ in captions, tables and notes; "/" only in code and paths.
   The README line of slide 19 is now `Checked by hand: 5095.25 ÷ 12.`
   (it is shown in `GitPlaces`; it is never committed, so no id moves).
   The For the Curious `FormulaSteps` keep to the stated subset; the
   division with a remainder keeps ÷ (section 2, "Division"; 3.6). The
   note of slide 5 reads "30 September 2001" aloud, where the file
   writes `30/9/2001`.
2. **Percent and thousands.** No % on the deck. Four-digit numbers
   closed: 1645 forks, 3869 tests, 5725 merge requests, 3007 forks, 3883
   lines, 9710 days, and 6239, 3120, 1560 in the halving chain; five
   digits and more keep the thin space (section 2, "Numbers").
3. **Data cards.** The card of slide 7 is the shared entry `co2-mlo`:
   its common rows read as P4's (maker, address, licence as the file's
   header words it, size, mark); this deck's per-deck fields are
   `columns_used` (the twelve rows of 2024 as a Lithuanian export, 13
   lines, 194 bytes) and `row_verbatim` (`2024-06;426,91`). The entry
   `co2-2024-table` is dropped; `root-history` stays this deck's own.
   Verify item 7 points at P4's citation check.
4. **The practice script.** `mean_co2.py` rewritten in P4's constructs
   (1.1 B): 9 lines, 257 bytes, prints `12 424.6`. `.replace` is the one
   new call, defined in slide 8's caption (23 words); slide 8 is a 3:2
   grid, its note reads `parts[1]` and the missing trailing zero. The
   dry run was replayed (Git 2.56.1): with the old script it gave the
   second run's 13 ids exactly, with the new one the ids below, the same
   in two folders. Every output that printed the old line now prints
   `12 424.6` or `12 424.83`; the second commit has 22 insertions; the
   snapshot of slide 17 has 30 lines. The table's checksums, the first
   commit `aad8806` and every diff of the README are unchanged.
5. **Registry.** Section 2, "Registry rows used": the merged
   `notation.json`; 2^k with k as bits and halvings (P8's "looks" not
   used here); "Python counts from 0" restated only in the note of slide
   8, where code shows a position; no "<", "≤", i, N, n on this deck.
6. **Hand-ons.** Unchanged hands on; the optional project step now names
   itself as design 3.2's "P5 seminar, project step" (the project's
   `environment.yml`, `rebuild.sh` where it has one, `AI_USE.md`).
7. **Seminar page.** Part 1 copies the recipe's fixed block (form decided
   there, `python=3.14`, standard library only, `conda activate
   analysis`, `environment.yml`), 5 min with the new folder; example 6 is
   8 min. The hand-in copies the recipe's fixed block (script,
   `environment.yml`, one result line, the check log of three lines in
   `AI_USE.md`), which this page lacked; the pull request's address and
   the graph stay as this week's additions.
8. **Timing.** On the shared convention: slide 29 3 min (three presses),
   slide 42 4 min (the fork scene alone, four presses; the scene
   "shared" moved to For the Curious). Main path 117.5 min on 50 slides
   (aim 110 to 118, design 50 to 62 slides); skip list 6 min, 111.5. The
   machine check is the two slides of design 6.1 row 10: slide 28 (the
   machine's answer beside the hand number, minutes 60 to 63) and slide
   30 (`part="check"`, ending at minute 68.5).
9. **Links in words.** The lecture page's "Uses" and "Used later in" name
   lectures by title as links with the notion in brackets; the two
   `**Say:**` lines already named the notion and no week; the rule is
   written into 1.3.
10. **Frame.** `aims`: `reproducibility`, `data-and-files`. Every title
    already carries one bold keyword; the data script is
    `figures/src/p05_data.py` writing `public/data/p05_*.json`; the
    figures keep the family prefix `viz_git_`; no `viz_p05_`.

**Ids of the practice repository, second dry run → third (coherence
pass; the script rewritten).** `aad8806` unchanged; `2cf00e7` →
`f89c96f`; `4bacddf` → `2e63716`; `1a6aa76` → `ad42fb5`; `80142cd` →
`007e2ba`; `3096c45` → `2bf681e`; `f0db59a` → `983a52e` (full id
`983a52ecd6c7c7e7661f32342bb7228138aa5bcb`); `b592aae` → `2e9914a`;
`bd44b95` → `027d3e9`; `a208197` → `19c1ff3`; `8dd2a0a` → `88d29a4`;
`bac4d74` → `099722d`; `b57403b` → `29b6ce8`; the merge without the
rewritten message, `448ec94` → `ce9d835`.
