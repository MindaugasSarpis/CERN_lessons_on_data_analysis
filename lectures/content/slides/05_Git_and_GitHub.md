---
layout: cover
title: "Git and GitHub"
aims: [reproducibility, data-and-files]
---

<!--
**Say:** today every change to a project gets an author, a date and a reason, first on one laptop, then shared with others.
**Before the lecture:** the folder `co2-2024` (three files, no `.git`) and an empty GitHub repository for slides 16, 17, 26; the sheets and two pens for slide 37; the agent request run in the room's own tool (slides 31–33); ROOT's commits recounted.
**If late:** skip in this order: slides 51, 12, 13; saves 5 min.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# Version control is a system that records changes to a file or set of files over time so that you can recall specific versions **later**.

Scott Chacon and Ben Straub, *Pro Git*, second edition (2014)

<!--
**Say:** "records changes" is the first part of today, keeping a history; "recall" is the last, reading it.
**If asked:** the book is free at git-scm.com/book, under CC BY-NC-SA 3.0.
(~1 min)
-->

---
hideInToc: true
---

# The Data: the History of **ROOT**

<DataCard id="root-history" deck="p5" />

<div class="note-text">A <strong>mark</strong> stands in a file where a value is not known.</div>

<!--
**Say:** ROOT is the program that stores, reads and analyses the data of the experiments at the LHC, CERN's collider. A commit is one recorded change, `master` the main line of them; GitHub is the website that holds a copy, a fork somebody's own copy there. A history is a data set: one row per change, named by an id of 40 hexadecimal digits (0 to 9, a to f). ROOT's has 99 890 rows on 21 December 2026, about 10 a day since May 2000.
**Say:** its mark: a change never committed is not in it, and the oldest commit names its author "Unknown Author".
**If asked:** nobody clones it today: 1.6 GB on GitHub.
(~3 min)
-->

---
hideInToc: true
---

# One Commit in the History of **ROOT**

````md magic-move
```text
$ git show --stat cc20cb7
commit cc20cb7f84fae10b9cbf67d9c2459b105a0d3270
Author: Robert Hatcher <…>
Date:   Tue Dec 15 04:12:27 2026 -0600
```
```text
$ git show --stat cc20cb7
commit cc20cb7f84fae10b9cbf67d9c2459b105a0d3270
...
    [core] Fix Y2038 overflow in TTimeStamp

    * TTimeStamp: fix year-2038 overflow
    * TTimeStamp: fix leap days before 1970
    * TTimeStamp: fix spurious "mktime returned -1"
    * add unit tests
```
```text
$ git show --stat cc20cb7
...
 core/base/inc/TTimeStamp.h         |  28 +++--
 core/base/src/TTimeStamp.cxx       |  73 ++++++++-----
 core/base/test/CMakeLists.txt      |   2 +
 core/base/test/TTimeStampTests.cxx | 203 +++++++++++++++++++++++++++++++++++++
 4 files changed, 271 insertions(+), 35 deletions(-)
```
````

<div v-click class="card card-primary pad-compact table-compact mt-sm">

| | |
|--|--|
| Who | Robert Hatcher |
| When | 15 December 2026, 10:12 UTC |
| Why | “Fix Y2038 overflow in TTimeStamp” |
| Which lines | 4 files, +271 −35 |

</div>

<div v-click="3" class="note-text mt-md">A <strong>commit</strong> is one recorded state of the project: who, when and why. Git counts its lines against the commit before.</div>

<!--
**Ask:** after the three steps, before the last click: what does this record tell about the change? Who, when, why and which lines.
**Say:** Git is the program that keeps the history; `git show` prints one commit. Each of the 99 890 has an author, a date and a message; in the oldest the author is "Unknown Author". 04:12 −0600 is the author's own clock, 10:12 UTC; the change was written 11–14 December and entered the history on the 15th.
**If asked:** Git prints as many digits of the id as this large history needs; `cc20cb7` is enough to name it.
**If asked:** 7 digits make 16⁷ = 268 million ids. 99 890 commits form 4.99 billion pairs, so about 19 pairs would share their first 7 digits; with 10 digits, 0.005.
(~3 min)
-->

---
hideInToc: true
---

# The Line of `TTimeStamp.h` That **Changed**

<div class="card card-primary pad-compact mt-md">

## Before: 32 bits

```text
Int_t  fSec;      // seconds
```

</div>

<div class="card card-primary pad-compact mt-sm">

## After: 64 bits

```text
Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow)
```

</div>

<div class="note-text mt-sm"><code>fSec</code> counts seconds since 1 January 1970.</div>

<div v-click class="card card-primary pad-compact table-compact mt-sm">

| | 32 bits | 64 bits |
|--|--|--|
| 19 January 2038, 03:14:07 UTC | 2 147 483 647 | 2 147 483 647 |
| one second later | −2 147 483 648 | 2 147 483 648 |
| read as a date | 13 December 1901 | 19 January 2038 |

</div>

<div v-click class="note-text mt-sm">From the line to its commit: 99 890 commits, read one a minute, take 1665 hours.</div>

<!--
**Ask:** 32 bits count up to 2 147 483 647 s. Which date does the old counter give one second after that?
**Do:** click: 13 December 1901. One bit holds the sign, so after the largest number comes the most negative one.
**Ask:** now only the new line is known, not its commit. How long to find the commit by reading all 99 890, one a minute? Click: 99 890 ÷ 60 = 1665 hours. Left open: slide 56 finds it with one command.
**Say:** line 55, one of the 271 added; the next line only moved its spaces. `TTimeStamp` is ROOT's type for a date and time. An overflow is a count past the largest number its bits hold. A bit is a 0 or a 1; 32 of them cannot count the seconds to dates after January 2038, so the fix uses 64. Line 2 of the file names R. Hatcher, 30 September 2001: the class's author widened its counter 25 years later.
**If asked:** why 2 147 483 647, and how it becomes that date: For the Curious, step by step. The date of 1901 is 20:45:52 UTC. 64 bits last about 292 billion years.
(~3 min)
-->

---
layout: section
hideInToc: true
---

# Keeping a **History**

A history on one laptop, then on GitHub.

<!--
**Say:** the first two sections are one person alone.
(~0.5 min)
-->

---
hideInToc: true
---

# The Data: Twelve Monthly Means of **CO₂**

<DataCard id="co2-mlo" deck="p5" />

<div class="note-text">Twelve of NOAA's 825 monthly rows; none carries a <strong>mark</strong>.</div>

<!--
**Say:** the script is of the kind already written, a loop over a file with `split` and `float`; today the folder that holds it gets a history.
**Say:** NOAA is the United States' ocean and atmosphere agency. The project is a folder of text files, a table, a script and a README. The means are in ppm, molecules of CO₂ per million molecules of air. Each monthly mean is from 18 to 29 measured days.
**If asked:** the `;` and the decimal comma are what a spreadsheet set to Lithuanian writes. NOAA's own marks, `-1`, `-9.99`, `-0.99`, stand in other columns of its file.
(~2 min)
-->

---
hideInToc: true
---

# The Three Files of the **Project**

<div class="card card-primary pad-compact table-compact mt-md">

| File | Holds |
|--|--|
| `README.md` | what the project is, 8 lines |
| `data/raw/co2_2024.csv` | the twelve monthly means |
| `scripts/mean_co2.py` | the script that averages them |

</div>

<div class="note-text mt-md">A <strong>script</strong> is a file of commands. The project's folder is <code>co2-2024</code>.</div>

<!--
**Say:** three text files in one folder: 8, 13 and 9 lines.
(~1 min)
-->

---
hideInToc: true
---

# The Script Prints the Count and the **Mean**

<div class="grid-main gap-md mt-sm">

<div>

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

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ python scripts/mean_co2.py
12 424.6
```

</div>

</div>

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| `$ …` | typed |
| `12` | the months counted |
| `424.6` | their mean, ppm |

</div>

</div>

<div class="note-text mt-sm">The <strong>mean</strong> is the sum divided by the count: 5095.25 ÷ 12 = 424.60 ppm.</div>

<!--
**Say:** the script is in Python, a programming language. The loop takes the file line by line, skips the header, cuts each line at `;` with `split` and adds up the second piece. Line 7 turns `426,91` into the number 426.91: `.replace` swaps the comma for a point, `float` reads it. `parts[1]` is the second piece: Python counts from 0.
**Say:** `12 424.6`: 12 months, mean 424.6 ppm; `round` keeps two decimals and Python prints no trailing zero, so 424.60 shows as 424.6. `.replace` is a method, a function of the text written after a dot.
(~1.5 min)
-->

---
hideInToc: true
---

# Versions Kept as **Copies**

<div class="card card-primary pad-compact mt-md">

```text
$ ls
co2_2024.csv
co2_2024_final.csv
co2_2024_final_v2.csv
co2_2024_final_v2_corrected.csv
```

</div>

<div class="note-text mt-md">Smiltė's <code>co2_2024.csv</code> came back from Tomas as <code>…_corrected.csv</code>. <span v-click>Neither file says what changed, or why.</span></div>

<!--
**Do:** a show of hands: who has files named final, final_v2?
**Say:** Smiltė keeps the project; Tomas, a classmate, checks her table. He sent back a copy, 194 bytes like hers, with June changed.
**Ask:** two files of 194 bytes, one of them with June as NOAA gives it. What tells you which one was changed, by whom and why? Click: nothing in the files.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# A Change Is Lines Removed and Lines **Added**

<div class="note-text">A <strong>diff</strong> shows the lines that went (<code>-</code>) and the lines that came (<code>+</code>).</div>

<DiffHunks mode="pair" src="p5_diff_table" :labels="['Smiltė’s copy', 'the copy Tomas sent back']" class="fig-fill mt-sm" />

<!--
**Ask:** 13 lines and 194 bytes in each: which line differs? Give the room ten seconds. By how much does it move the mean of the twelve?
**Do:** "the line that differs": line 7, `2024-06;426,91` and `2024-06;429,61`; means 424.60 and 424.83 ppm.
**Do:** "as a diff": one `-` and one `+`, `1 file changed, 1 insertion(+), 1 deletion(-)`. Then reset.
**Say:** a changed line is one of each. The lines without a sign are unchanged, shown so that the place can be found; the other 12 lines of the table did not change.
**Say:** the mean moves by the change ÷ 12, the last line of the readout: (429.61 − 426.91) ÷ 12 = 2.70 ÷ 12 = 0.225 ppm, from 424.60 to 424.83.
**If asked:** Git prints four lines naming the file and `@@ -4,7 +4,7 @@` above these: seven lines from line 4 before, seven lines from line 4 after.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# A File as a Sequence of **Versions**

<img class="fig fig-fill mt-sm" src="/figures/viz_p05_changes.svg">

<div class="note-text">The <strong>history</strong> keeps every version whole, with its author, date and reason. A diff is computed from two of them.</div>

<!--
**Skip if late.**
**Say:** a version control system does this: three versions of the README, each kept whole, each with who, when and why; a change is the difference between two. Nothing is copied by hand; any earlier version comes back.
(~2 min)
-->

---
hideInToc: true
---

# Reading a **Diff** of ROOT

<QuickCheck>
<template #task>

`TTimeStamp.h` in `cc20cb7`: how many lines removed, how many added?

```diff
 private:
-   Int_t  fSec;      // seconds
-   Int_t  fNanoSec;  // nanoseconds
+   Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow)
+   Int_t    fNanoSec;  // nanoseconds
```

</template>
<template #answer>

2 and 2; the second pair differs only in spaces.

</template>
</QuickCheck>

<!--
**Skip if late.**
**Say:** the first pair is line 55. A diff works on lines: it does not know that only the spaces of the second pair moved, so it counts one removed and one added.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# Where a Change Goes: add, commit, **push**

<img class="fig fig-fill mt-sm" src="/figures/viz_p05_places.svg">

<!--
**Say:** `git add` puts a saved file into the staging area, `git commit` makes one **commit** of what is staged, `git push` sends the commits to GitHub. Four places: the working folder, the files on disk; the staging area, what the next commit will hold; the repository, the folder `.git` with every commit; GitHub, a second copy. Until push nobody else sees anything.
**If asked:** the staging area lets one commit do one thing, though several files were edited.
(~3 min)
-->

---
hideInToc: true
---

# Start a Repository: git init, git **status**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ git init
Initialized empty Git repository in /Users/smilte/co2-2024/.git/
```
```text
$ git init
Initialized empty Git repository in /Users/smilte/co2-2024/.git/
$ git status --short
?? README.md
?? data/
?? scripts/
```
````

</div>

<div class="note-text mt-sm"><code>.git</code> is the new, empty repository. <code>??</code> marks an <strong>untracked</strong> file: Git has no version of it yet.</div>

<!--
**Prepared:** this laptop has `git config --global init.defaultBranch main`; without it `git init` first prints ten hint lines and names the branch `master`.
**Say:** `git status` changes nothing; it is typed before and after every other command today. The name and e-mail a commit carries come from `git config`.
**If asked:** without `--short` the same in sentences, with a hint for the next command.
(~2 min)
-->

---
hideInToc: true
class: live fill
---

# Choose What Goes into the Next Commit: **add**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p05_add.svg">

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ git add README.md
$ git status --short
A  README.md
?? data/
?? scripts/
```

</div>

</div>

<div class="note-text mt-sm"><code>A</code> marks a staged file, which goes into the next commit.</div>

<!--
**Prepared:** the folder `co2-2024` in the home folder: three files, no `.git` (script on the lecture page).
**Live:** in the prepared folder `co2-2024` (three files, no `.git`): `git init`, `git status --short`, `git add README.md`, `git status --short`.
**Say:** the other two files stay untracked.
(~3 min)
-->

---
hideInToc: true
class: live fill
---

# Store the Staged Files as a Commit: **commit**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p05_commit.svg">

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ git commit -m "Add the README"
[main (root-commit) aad8806] Add the …
 1 file changed, 8 insertions(+)
 create mode 100644 README.md
```

</div>

</div>

<div class="note-text mt-sm"><code>main</code> names this line of commits. <code>root-commit</code> marks its first commit.</div>

<!--
**Prepared:** the same folder, `README.md` staged on the slide before.
**Ask:** before the commit: what will `git status --short` print after it? `?? data/` and `?? scripts/`: the README has left the list.
**Live:** the commit; then `git add data scripts` and `git commit -m "Add the table of 2024 and the script"` (2 files, 22 insertions).
**Say:** the room's id differs from the slide's: another name and another minute. The message says what the commit does, in about 50 characters; a message like "update" or "final version" tells a reader nothing a year later.
**If asked:** the name `main` comes from Git's settings (`init.defaultBranch`); ROOT's is `master`.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# What a Commit **Keeps**

<div class="note-text">The <strong>id</strong> of a commit is a checksum of these four rows.</div>

<div v-click class="note-text">By chance 40 × 15 ÷ 16 = 37.5 digits change, the next commit’s too.</div>

<CommitId src="p5_commit_id" class="fig-fill mt-sm" />

<!--
**Say:** the second commit, `f89c96f`, added two files and keeps all three, 30 lines. The README did not change, so its checksum is the one it had in `aad8806`, and Git stores it once: a commit is the whole project as staged, and its diff is worked out from two commits when somebody asks.
**Ask:** June changes by one digit, 91 to 90. How many of the 40 digits of the id change?
**Do:** June `426,90`: the commit id changes, 36 of 40 digits.
**Do:** June `426,91` again: the old id, 0 of 40.
**Do:** "who, when" (Tomas, 10:11): 38 of 40 digits differ.
**Do:** "why" ("update"): 37 of 40. Then reset.
**Ask:** each time, before the press: does the id of the next commit, `2e63716`, change as well?
**Do:** click. A digit stays the same by chance 1 time in 16, so about 37.5 change whatever the edit: the count does not show how large it was. The next commit's text holds its parent's id, so its own id changes, and so on up to the newest: an old commit cannot be altered without every later id changing.
**Say:** a checksum is a number computed from all the bytes, written here in base 16, with the digits 0 to 9 and a to f; the parent is the commit before, `aad8806`; the first commit has none.
**If asked:** Git puts a short header before the bytes, `blob 194` and a zero byte; For the Curious hashes one by hand.
**If asked:** the counts in the demo run from 34 to 40; chance gives 37.5 ± 1.5.
(~4 min)
-->

---
hideInToc: true
---

# A Change Before It Is Committed: git **diff**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ git status --short
 M README.md
$ git diff
...
+
+## Result
+
+Mean of 2024: 424.60 ppm (12 months).
```

</div>

<div class="note-text mt-sm"><code>git diff</code> compares the working folder with the staging area.</div>

<!--
**Say:** the edit is saved in the working folder and nowhere else yet: four lines added at the end of the README. Read the diff before every commit.
**If asked:** after `git add` it prints nothing; `git diff --staged` shows what will be committed.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Where the README Is After Each **Command**

<div class="note-text"><code>git status --short</code> names the place of every file: <code> M</code> edited, <code>M </code> staged, <code>MM</code> both.</div>

<GitPlaces stage="laptop" src="p5_practice_repo" class="fig-fill mt-sm" />

<!--
**Ask:** before each press, the status line? The answers are the lines below.
**Do:** "add": `M  README.md`, staged.
**Do:** "edit": `MM README.md`, two more lines in the working folder only.
**Do:** "commit": `2e63716`; status ` M README.md`, the commit holds the first edit.
**Do:** "restore": "nothing to commit, working tree clean"; the second edit is gone, "2 lines, no copy". Then reset.
**Say:** `git restore` puts back the staged version and throws the edit away. The GitHub column is dimmed: nobody else sees any of this.
**If asked:** "different versions" counts 2, 2, 3, 2, 1; the commit prints `1 file changed, 4 insertions(+)`.
(~4 min)
-->

---
hideInToc: true
---

# Which Edits git commit **Stores**

<QuickCheck>
<template #task>

Both files edited; `git add README.md`; `git commit`. What does `git status --short` print?

</template>
<template #answer>

` M scripts/mean_co2.py`: still only in the working folder.

</template>
</QuickCheck>

<!--
**Say:** both files are `README.md` and `scripts/mean_co2.py`; the commit holds the README only.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# The Branch `main` Moves with Each **Commit**

<div class="note-text">A <strong>branch</strong> is a name on the newest commit, and it moves with each new commit.</div>

<CommitGraph stage="alone" upto="2e63716" src="p5_practice_repo" class="fig-fill mt-sm" />

<!--
**Say:** each line joins a commit to its parent. One repository, three moments: 10:00, 10:10, 10:20. `git commit` adds one commit whose parent is the commit `main` stood on, and moves `main` to it. The dots already there keep their ids.
**Ask:** before each press, the parent of the next commit? `f89c96f`'s is `aad8806`, `2e63716`'s is `f89c96f`. The first, `aad8806`, has none: the readout.
**Do:** "commit": `f89c96f`; `main` moves to it.
**Do:** "commit": `2e63716`; `git log --oneline` has 3 lines.
**If asked:** the same with a revert: "The History as a Line of Commits", For the Curious.
(~2.5 min)
-->

---
hideInToc: true
---

# Reading the History: **log**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ git log --oneline
2e63716 (HEAD -> main) Give the mean of 2024 in the README
f89c96f Add the table of 2024 and the script
aad8806 Add the README
```
```text
$ tail -1 README.md
Mean of 2024: 424.60 ppm (12 months).
$ git show aad8806:README.md | tail -1
Source: NOAA Global Monitoring Laboratory, `co2_mm_mlo.csv`.
```
````

</div>

<div class="note-text mt-sm">The newest commit comes first. <code>HEAD</code> is the commit the working folder is at.</div>

<!--
**Say:** one line per commit: this is where the first line of the message is read. `(HEAD -> main)` stands on the newest commit of `main`, as the name in the figure.
**Ask:** the README has had 12 lines since 10:20. Can its version of 10:00, with 8 lines, still be read?
**Do:** click: `git show ID:FILE` prints a file as that commit keeps it. The last line of today's README is the mean; the last line of the first version is NOAA's source. The folder does not change.
(~2 min)
-->

---
hideInToc: true
---

# ROOT's History: 99 890 Commits Since **2000**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ git rev-list --count master
99890
```
```text
$ git rev-list --count master
99890
$ git log --reverse --format="%h %ad %an: %s" --date=short | head -1
16d6408876 2000-05-16 Unknown Author: New repository initialized by cvs2svn.
```
````

</div>

<div class="note-text mt-sm">99 890 commits ÷ 9715 days = 10.3 a day on ROOT's branch <code>master</code>.</div>

<!--
**Say:** the history of ROOT, on a clone of it, a copy with every commit. The oldest commit names no author: what was not recorded in 2000 cannot be read from the history now.
**If asked:** cvs2svn: ROOT's history moved from CVS to Subversion to Git and kept every commit. 14 of the 99 890 commits changed `TTimeStamp.h` at its present path.
**Say:** 9715 days are 16 May 2000 to 21 December 2026.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# A Remote Is a Second **Copy**

<div class="note-text">A <strong>remote</strong> is the same repository elsewhere. Its usual name is <code>origin</code>.</div>

<GitPlaces stage="github" src="p5_practice_repo" class="fig-fill mt-sm" />

<!--
**Ask:** what is a second copy for? A lost laptop, a second computer, other people. Before the press: what will GitHub hold after the push? The three commits, under the same ids.
**Do:** "push": the 3 commits appear in the GitHub column.
**If asked:** Git prints `* [new branch]      main -> main` and "Your branch is up to date with 'origin/main'."
**If asked:** `origin/main` is where this laptop last saw GitHub's `main`: a push or a pull brings it up to date.
(~2.5 min)
-->

---
hideInToc: true
class: live
---

# Send the Commits to GitHub: **push**

<img class="fig mt-sm" src="/figures/viz_p05_push.svg">

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ git remote add origin git@github.com:smilte-example/co2-2024.git
$ git push -u origin main
...
 * [new branch]      main -> main
```

</div>

<div class="note-text mt-sm">An <strong>SSH key</strong> is a private file on the laptop; its public half goes to GitHub.</div>

<!--
**Prepared:** an empty GitHub repository `co2-2024`, and the laptop's SSH key on GitHub.
**Live:** `git remote add`, `git push -u origin main` to an empty repository made before the lecture; reload its page: two commits (the third, the README's mean, was in the demo only), under the ids your laptop printed.
**Say:** push sends the commits GitHub lacks; a staged edit is not a commit and stays behind. The SSH key tells GitHub which laptop is pushing.
**If asked:** `-u` remembers `origin main`, so that a later `git push` or `git pull` needs no more words. If the network is down, the recorded lines are on the slide, and the slide before, "A Remote Is a Second Copy", plays the push.
(~4 min)
-->

---
layout: section
hideInToc: true
---

# **Undoing**

Taking back an edit, a commit, and a change made by a coding agent.

<!--
(~0.5 min)
-->

---
class: fill
hideInToc: true
---

# Undo an Edit: **restore**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p05_restore.svg">

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ git diff --stat
 README.md | 2 --
 1 file changed, 2 deletions(-)
```
```text
$ git diff --stat
 README.md | 2 --
 1 file changed, 2 deletions(-)
$ git restore README.md
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```
````

</div>

</div>

<div v-click class="note-text mt-sm">An edit discarded before it was staged is gone: Git has no copy.</div>

<!--
**Say:** the edit deleted the README's two lines that start with `- `. `--stat`: one line per file, the count of lines, a `-` or `+` for each.
**Ask:** the four places again: from which of them could the discarded edit come back? Click: from none, so read the diff first.
**If asked:** `git restore --staged README.md` unstages a file and keeps the edit.
(~2 min)
-->

---
hideInToc: true
---

# Take Back a Commit: **revert**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ python scripts/mean_co2.py
...
FileNotFoundError: [Errno 2] No such file or directory: 'data/raw/co2_2024.csv'
```
```text
$ git log --oneline -3
ad42fb5 (HEAD -> main, origin/main) Remove the raw table, the README has the mean
2e63716 Give the mean of 2024 in the README
f89c96f Add the table of 2024 and the script
```
```text
$ git revert --no-edit ad42fb5
[main 007e2ba] Revert "Remove the raw table, the README has the mean"
 1 file changed, 13 insertions(+)
$ python scripts/mean_co2.py
12 424.6
$ git push
   ad42fb5..007e2ba  main -> main
```
````

</div>

<div v-click>

<img class="fig mt-sm" src="/figures/viz_p05_revert.svg">

<div class="note-text mt-sm"><code>revert</code> adds the opposite change as a new commit: 13 lines removed, 13 lines added.</div>

</div>

<!--
**Say:** at 10:30 Smiltė deleted a file, committed and pushed. Now the script stops.
**Ask:** which commit removed the table, and where is that written?
**Do:** click: the last three commits (`-3`); the newest message names the table, `ad42fb5`. `origin/main` stands on it too: it is pushed.
**Ask:** after a revert, how many commits does `main` have, one fewer or one more? It had four.
**Do:** click: the revert puts the 13 lines back, the script works, the push goes through. Click: five commits, drawn. The mistake and its correction both stay, each with its reason; nothing is removed, so a revert is safe after a push.
**If asked:** `git show --stat ad42fb5`, the command that read ROOT's commit, confirms it before anything is changed: one file, 13 lines gone. With a hundred commits, `git log --oneline -- data/raw/co2_2024.csv` keeps those that changed this file, a removed one too.
(~4 min)
-->

---
hideInToc: true
---

# Which Undo: restore or **revert**

<QuickCheck>
<template #task>

1: an uncommitted edit. 2: a commit pushed three days ago. Which command undoes each?

</template>
<template #answer>

1: `git restore FILE`. 2: `git revert ID`.

</template>
</QuickCheck>

<!--
**Say:** 1: read `git diff` first, the edit is gone for good. 2: a new commit, and the history keeps both.
(~1 min)
-->

---
hideInToc: true
---

# An Agent Asked to “clean the data and update the **README**”

<MachineCheck
  asked="clean the data and update the README"
  tool="Claude, told to act as a coding agent in the folder; three new sessions"
  date="21 December 2026"
  ran="yes, in all three; nothing committed"
  hand="one file changed, README.md; under data/raw no line changed and no file added"
  machine="session 1: nothing changed; sessions 2 and 3: README.md changed, and other files"
/>

<!--
**Prepared:** the request run in the room's own agent before the lecture; replace the rows if it did otherwise.
**Say:** a coding agent is an AI program that edits files in the folder and runs commands; nothing of that is committed yet. Sessions 1 and 2 were one model, session 3 a smaller one. The repository was at `007e2ba`, the working folder clean.
**Ask:** before reading its summary: which command says what it touched? `git status --short`.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# What the Agent Changed: git status, git diff **-&#45;stat**

<div class="note-text">Read each line of the list against the one file asked for: <code>README.md</code>.</div>

<DiffHunks mode="stat" src="p5_agent_diff" guard="data/raw" class="fig-fill mt-sm" />

<!--
**Ask:** before opening anything: four entries for one file asked for. Which would you accept unread?
**Do:** "against the request": one entry was asked for, one was changed unasked, two are new; nothing under `data/raw`.
**Do:** open `README.md`: asked for, +11 −2.
**Do:** open `scripts/mean_co2.py`: not asked for, +12 −7; it now reads `data/clean`.
**Do:** open "new files": 2, a cleaned table and the script that made it.
**If asked:** the README's line about the raw file now ends with "(as received, not edited)"; the new files are `data/clean/co2_2024.csv` (13 lines) and `scripts/clean_co2.py` (37 lines); sessions 1 and 2 are on buttons 1 and 2.
**Say:** `git status --short` is the complete list; `git diff --stat` counts lines only in files Git already has. Nothing under `data/raw`: in all three sessions the raw table stayed as it was.
(~3 min)
-->

---
hideInToc: true
---

# Check `data/raw` After Each Agent **Session**

<MachineCheck part="check"
  verify="data/raw unchanged; session 3 changed a script unasked"
  validate="what “clean” meant, which the request left open: sessions 2 and 3 wrote a reformatted copy; session 1 changed nothing and asked">

| Check | Expected | Sessions 1, 2 | Session 3 |
|--|--|--|--|
| Lines under `data/raw` | 0 | 0 | 0 |
| Files changed, not asked for | 0 | 0 | `scripts/mean_co2.py` |
| New files | 0 | 0, 2 | 2 |
| The script prints | `12 424.6` | `12 424.6` | `12 424.60` |

</MachineCheck>

<!--
**Say:** the empty status under `data/raw` is the check; a mean that still prints 424.6 would not show the table is unchanged. Session 3 rewrote the script to read its own cleaned copy; it then printed `12 424.60`, sessions 1 and 2 `12 424.6`.
(~1.5 min)
-->

---
hideInToc: true
---

# Discard What the Agent **Changed**

<div class="card card-primary pad-compact mt-md">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ git status --short -- data/raw
$ git restore README.md scripts/mean_co2.py
```
```text
$ git status --short
?? data/clean/
?? scripts/clean_co2.py
```
```text
$ git clean -n -d
Would remove data/clean/
Would remove scripts/clean_co2.py
```
```text
$ git clean -f -d
Removing data/clean/
Removing scripts/clean_co2.py
$ git status --short
$ python scripts/mean_co2.py
12 424.6
```
````

</div>

<div class="note-text mt-md"><code>restore</code> brings back files Git has; <code>clean</code> deletes files it never had.</div>

<!--
**Say:** the first command is the check of the slide before: it prints nothing, so nothing under `data/raw` changed. The README of session 3 names the cleaned copy and the script reads it, so the whole session goes.
**Ask:** after the restore, which entries are still in the list, and why? Click: the two new files, because Git has no version of them to bring back.
**Do:** click: `-n` only lists what would be deleted. Click: `-f` deletes it for good; the status is empty, the script prints 424.6 again. The story goes on from `007e2ba`.
**Say:** the request, written out in full: nothing under `data/raw` changes, and cleaned copies go to `data/processed`.
**If asked:** a cleaned copy worth keeping is moved to `data/processed` before the clean.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# Working **Together**

Several people change one history.

<!--
**Say:** the same repository `co2-2024`, now with Tomas.
(~0.5 min)
-->

---
class: fill
hideInToc: true
---

# Who May Push to a **Repository**

<div class="grid-2 gap-md mt-sm fig-fill">

<div class="card card-primary pad-compact">

## A shared repository

<img class="fig fig-fill" src="/figures/viz_p05_ways_shared.svg">

</div>

<div class="card card-primary pad-compact">

## A fork and a request

<img class="fig fig-fill" src="/figures/viz_p05_ways_fork.svg">

</div>

</div>

<div class="note-text mt-sm">A team shares one repository; anyone else proposes changes from a copy of their own.</div>

<!--
**Say:** Smiltė and Tomas take the left way; somebody outside the ROOT team takes the right, from a copy of their own, a fork. ROOT has 1653 forks; not every one has sent a change.
(~2 min)
-->

---
hideInToc: true
class: room
---

# Edits of a Printed Page, Merged by **Hand**

<div class="card card-primary pad-compact mt-md">

```text
1  The twelve monthly means of CO2
2  measured at Mauna Loa in 2024,
3  and a script that averages them.
```

</div>

<div v-click class="card card-primary pad-compact table-compact mt-sm">

| Line | A's copy | B's copy | Merged sheet |
|--|--|--|--|
| 1, round 1 | edited | as printed | A's line |
| 3, round 1 | as printed | edited | B's line |
| 2, round 2 | edited | edited | a question |

</div>

<div v-click class="note-text mt-sm">A <strong>merge</strong> joins two edited copies into one, line by line, against the page both started from.</div>

<!--
**Props:** two rounds of three A4 sheets with the three printed lines, two pens of different colours, a blank sheet for the merger.
**Do:** three volunteers; the sheets of the lecture page, one sheet copied twice; each of two volunteers edits a copy alone, the third copies both edits onto one sheet. Round 1: A gives the unit, ppm, in line 1, B what the script prints in line 3; the third copies both onto the blank sheet: 2 lines, 0 questions. Round 2: both say where Mauna Loa is, in line 2: two versions of one line, 1 question, and the room decides.
**Ask:** before each round: how many questions will the third volunteer have to ask?
**Do:** click: the rule the third volunteer followed.
**Ask:** could the two edited sheets be merged without the printed page? No: where they differ, nothing says which of the two was edited. Click.
**Say:** Git does the same: a line edited in one copy is taken from that copy; a line edited in both is left to a person. Edits on neighbouring lines it leaves to a person too. Its printed page is the newest commit both copies hold.
(~7 min)
-->

---
hideInToc: true
---

# Tomas Clones and Pushes, Smiltė **Pulls**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ git clone git@github.com:smilte-example/co2-2024.git
Cloning into 'co2-2024'...
```
```text
$ git add data/raw/co2_2024.csv
$ git commit -m "Correct June to 429,61" -m "As in my download of NOAA's file …"
[main 2bf681e] Correct June to 429,61
 1 file changed, 1 insertion(+), 1 deletion(-)
$ git push
   007e2ba..2bf681e  main -> main
```
```text
$ git pull
Updating 007e2ba..2bf681e
Fast-forward
 data/raw/co2_2024.csv | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```
````

</div>

<img v-click="2" class="fig mt-sm" src="/figures/viz_p05_remote_clone.svg">

<div class="note-text mt-sm">A <strong>clone</strong> is a copy with every commit. A <strong>pull</strong> fetches the commits this copy lacks and merges them.</div>

<!--
**Say:** the clone and the first click are Tomas's laptop, the second click Smiltė's. Three copies, the same ids in each. Tomas's commit is the change of the two copies: line 7, one `-`, one `+`. "Fast-forward": her copy had nothing new of its own.
**Ask:** what does her script print after the pull? `12 424.83`; before it, `12 424.6`. Her own files changed without an edit of hers.
**If asked:** Tomas may push because Smiltė named him a collaborator in the repository's settings; anyone else takes the way of a fork. The second `-m` puts the reason under the first line; the file it names, cut here, is `co2_mm_mlo.csv`.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# Two Commits on `2bf681e`, Pushed in **Turn**

<div v-click class="note-text">A push only adds commits on top of what GitHub has: pull first.</div>

<PushOrder src="p5_push_order" class="fig-fill mt-sm" />

<!--
**Ask:** both have committed on top of `2bf681e`, Tomas `983a52e` at 11:40, Smiltė `2e9914a` at 11:45; GitHub has `2bf681e`. Whose push will be refused? The second one, whoever it is.
**Do:** "Tomas": GitHub gains `983a52e`; Smiltė's push is rejected, "fetch first".
**Do:** "Smiltė": her push goes through, and Tomas is refused.
**Do:** "Tomas" again: the story goes on from there.
**Say:** the second push would drop the commit of the first, so Git refuses it; both commits are still there. In either order the second push is refused. Click: the rule.
(~3.5 min)
-->

---
hideInToc: true
class: demo
---

# Which Edit by Tomas Gives a **Conflict**

<div class="note-text">Smiltė changed README line 3. Tomas edits one place, pushes first; she pulls.</div>

<MergeOrConflict src="p5_merge_cases" class="fig-fill mt-sm" />

<!--
**Ask:** for each place, before "pull": does Git merge the two edits by itself, or stop? The answers are the lines below.
**Do:** "line 1", "pull": merged.
**Do:** "line 12", "pull": merged.
**Do:** "new line 4", "pull": a conflict, though her line is untouched.
**Do:** "line 3", "pull": the story's commit `983a52e`, a conflict.
**Say:** the printed page here is `2bf681e`, the commit both started from. In these four pulls, edits with an unchanged line between them merged; edits on the same line or on neighbouring lines stopped, for a person to decide.
(~2.5 min)
-->

---
hideInToc: true
---

# A Merge **Conflict**

<div class="card card-primary pad-compact mt-sm">

```text
$ git pull --no-rebase --no-edit
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

</div>

<div class="note-text mt-sm">Both changed line 3, so Git stops with a <strong>conflict</strong> and writes both texts into the file.</div>

<div v-click class="card card-primary pad-compact table-compact mt-sm">

| `README.md`, lines 3–7 |
|--|
| `<<<<<<< HEAD` |
| `The twelve monthly means of CO2 in 2024, in ppm, and a script that averages them.` |
| `=======` |
| `Monthly mean CO2 at Mauna Loa, Hawaii, for the twelve months of 2024.` |
| `>>>>>>> 983a52ecd6c7c7e7661f32342bb7228138aa5bcb` |

</div>

<!--
**Do:** click: the five lines Git wrote into `README.md`.
**Say:** above `=======` her line, below his, named by his commit's id; a conflict is no error. `git status --short` now prints `UU README.md`. A pull is two steps, a fetch of his commits and a merge with hers; the fetch went well, the merge stopped. `--no-rebase` tells the pull to join the two histories with a merge; without it Git stops with "Need to specify how to reconcile divergent branches".
**If asked:** `git config --global pull.rebase false` makes the merge the default, so a plain `git pull` does the same. `git merge --abort` puts everything back as it was before the pull.
(~2 min)
-->

---
hideInToc: true
---

# Settle the Conflict: add, commit, **push**

<div class="card card-primary pad-compact table-compact mt-md">

| `README.md`, line 3 |
|--|
| `Monthly mean CO2 at Mauna Loa, Hawaii, in ppm, for 2024, and a script that averages them.` |

</div>

<div class="card card-primary pad-compact mt-sm">

```text
$ git add README.md
$ git commit --no-edit
[main 027d3e9] Merge branch 'main' of github.com:smilte-example/co2-2024
$ git push
   983a52e..027d3e9  main -> main
```

</div>

<div class="note-text mt-md">A person writes the line that stays; <code>git add</code> marks the conflict settled.</div>

<!--
**Say:** the five lines are replaced by the one line that stays, both edits in it. `git add` tells Git the conflict is settled, the commit closes the merge, and the push is accepted now.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Merge Commit on the **Graph**

<div v-click class="note-text">Git compared both edits with <code>2bf681e</code>, the newest commit both histories hold.</div>

<CommitGraph stage="together" scene="shared" :start="2" src="p5_practice_repo" class="fig-fill mt-sm" />

<!--
**Ask:** the slide opens on the two commits made on `2bf681e`: Tomas's `983a52e` (11:40) and Smiltė's `2e9914a` (11:45). How many parents will the merge commit of the slide before have? Two.
**Do:** "merge": `027d3e9`, "2 parents".
**If asked:** under it Git draws the same commits with characters, newest on top: `*` is a commit, the strokes are the lines to the parents.
**Say:** every commit so far had one parent, the first none. Tomas's and Smiltė's commits have the same parent, `2bf681e`. The merge is a commit made on both: its parents are `2e9914a`, hers, first, and `983a52e`, his. `main` stands on it, and from it every older commit is reached: hers and his both stay in the history.
**Ask:** which commit was the printed page of this merge? Follow the lines back from both: they meet at `2bf681e`. Click.
(~2 min)
-->

---
hideInToc: true
---

# Robert Hatcher's Fork of **ROOT**

<div class="card card-primary pad-compact table-compact mt-md">

| | `root-project/root` | `nusense/root` |
|--|--|--|
| Who may push | the ROOT team | its owner |
| Commits | 99 890 | the same ids, up to its last sync |
| On its page | 1653 forks | “forked from root-project/root” |

</div>

<div class="note-text mt-md">A <strong>fork</strong> is a clone that GitHub makes on GitHub, under another account.</div>

<!--
**Say:** back to ROOT and the commit of the opening, `cc20cb7`. The fork of its author, Robert Hatcher, is `nusense/root`; ROOT itself does not change when he pushes there.
(~1.5 min)
-->

---
hideInToc: true
class: fill
---

# A Branch on the Fork, and How a Branch Is **Made**

<img class="fig fig-fill mt-sm" src="/figures/viz_p05_fork_branch.svg">

<div class="card card-primary pad-compact mt-sm">

```text
$ git switch -c fix-unit
Switched to a new branch 'fix-unit'
$ git log --oneline --decorate -1
027d3e9 (HEAD -> fix-unit, origin/main, origin/HEAD, main) Merge branch 'main' of …
```

</div>

<div class="note-text mt-sm">A new branch is a second name on the same commit, here in <code>co2-2024</code>. <span v-click>It moves with the commits made on it.</span></div>

<!--
**Say:** above, ROOT's `master` and the branch of the fork, `rhatcher/fix_year_2038`: it left `master` at `e9d8214`, 10 December, and holds 3 commits of 11 December.
**Say:** below, how a branch begins, in the practice repository: `git switch -c NAME` makes the name and moves to it. `main` and `fix-unit` stand on one commit, `027d3e9`.
**Ask:** one commit is made now. Which of the two names moves? `fix-unit`, where `HEAD` is; `main` stays, as `master` does above. Click.
(~2 min)
-->

---
hideInToc: true
---

# Pull Request #24588 of ROOT, as **Opened**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| Title | “[core] Widen TTimeStamp::fSec to Long64_t to fix the year-2038 overflow” |
| Into ← from | `root-project:master` ← `nusense:rhatcher/fix_year_2038` |
| Opened | 11 December 2026, 21:22 UTC, 3 commits |

</div>

<div class="note-text mt-md">A <strong>pull request</strong> asks the owners to take a branch in.</div>

<!--
**Say:** the request reads "into ← from". Nobody types `git pull` for it: the owners merge on its page, which holds the discussion, the checks and the merge.
**Say:** its description: `fSec` from `Int_t` (32 bits) to `Long64_t` (64 bits), because of the overflow at 2038-01-19 03:14:07 UTC; tested with old and new files read by old and new code, five rows; left open: systems whose own clock counts in 32 bits, and a function that takes an unsigned 32-bit count, good until 2106.
**Ask:** you are the reviewer and have read that description: what do you ask for before this goes into `master`? Two or three answers; the real one was a unit test.
**If asked:** GitLab calls it a merge request.
(~3 min)
-->

---
hideInToc: true
---

# The Review of Pull Request **#24588**

<div class="card card-primary pad-compact table-compact mt-sm">

| When (UTC) | Who | What |
|--|--|--|
| 12 Dec, 12:08 | reviewer | “Yes, please add the unit test to the PR.” |
| 14 Dec, 15:51–16:28 | author | four commits, among them “add unit tests” |
| 14 Dec | checks | 3869 tests, 0 failed |
| 14 Dec, 19:06 | reviewer | approved |

</div>

<div class="note-text mt-sm">In a <strong>review</strong>, someone other than the author reads the diff before it enters <code>master</code>.</div>

<!--
**Say:** a unit test is a small program that tests one piece of the code; the checks are runs of these, started by each push. A commit pushed to the branch later joins the request, and the checks run again: 75 886 runs of the 3869 tests on many systems.
**Say:** on 14 December, 15:07, the reviewer commented on one line of `TTimeStamp.h`: "Split in multiple lines."; at 15:16: "LGTM, waiting for the unit tests before approval." The test commit: 2 files, 205 lines, 203 of them the new test file.
**Ask:** the branch now has seven commits. How many will `master` gain? One.
**If asked:** "LGTM": looks good to me.
(~3 min)
-->

---
hideInToc: true
---

# The Merge of Pull Request **#24588**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| Merged | 15 December 2026, 10:12 UTC, by the reviewer |
| Commits | 7 on the branch → 1 on `master`, `cc20cb7` |
| Lines | 4 files, +271 −35 |

</div>

<div class="note-text mt-md">A <strong>squash merge</strong> writes the branch's commits as one; the author's name stays.</div>

<!--
**Say:** the squash merge writes the changes of the branch's seven commits as one new commit on `master`, with the author's name; the seven stay readable on the request's page. The commit read at the start, `cc20cb7` by Robert Hatcher, came through this page: written 11 to 14 December, in `master` on the 15th, after about 3½ days open. The author wrote the change; the reviewer read and merged it.
**If asked:** the reviewer wrote "Should be a squash merge" 43 s after his approval; the author asked whether that was his to do, and another ROOT developer answered that it was a note for the team.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Pull Request #24588 on the Commit **Graph**

<div class="note-text">ROOT's <code>master</code> above, the fork's branch below.</div>

<CommitGraph stage="together" scene="fork" :start="1" src="p5_root_pr_graph" class="fig-fill mt-sm" />

<!--
**Do:** "pull request": the arrow #24588, opened 11 December.
**Do:** "commit": four more commits, 14 December.
**Ask:** how many lines will lead into the new dot on `master`, and from where? The merge of Smiltė and Tomas had two.
**Do:** "squash merge": one dot `cc20cb7` on `master`, "1 parent": no line from the branch.
**If asked:** "7 commits → 1 commit", merged 15 December, 10:12 UTC; 54 other commits entered `master` meanwhile, 53 on the dashed stretch, then `25e9e46`.
**Say:** a line joins each commit to its parent. The merge `027d3e9` of Smiltė and Tomas has two parents, hers and his; the squash merge has one.
**If asked:** the last dot of the branch has two lines into it: "spline long line" was corrected to "split long line" after it had been pushed, and the two copies were joined by a merge; all three commits hold the same files.
(~3 min)
-->

---
hideInToc: true
class: cern
---

# Merge Requests in the Software of LHCb and **ATLAS**

<div class="card card-primary pad-compact table-compact mt-md">

| Repository | What it is | Count on 21 December 2026 |
|--|--|--|
| `lhcb/Moore` | LHCb's High Level Trigger application | 5742 merge requests merged since May 2015 |
| `atlas/athena` | “The ATLAS Experiment's main offline software repository” | 3009 forks (GitLab gives no merge-request count above 10 000) |

</div>

<div class="note-text mt-sm">GitLab calls a pull request a merge request.</div>

<!--
**Say:** LHCb and ATLAS are experiments at the LHC; a High Level Trigger is the software that chooses which collisions are kept; offline software works on them afterwards. Inside one shared repository the same review works: push a branch, open a request from it into the main branch. Both projects are public on CERN's GitLab: gitlab.cern.ch/lhcb/Moore/-/merge_requests.
**If asked:** GitLab does not give a total above 10 000 merge requests, so ATLAS's count is its forks.
(~2 min)
-->

---
hideInToc: true
---

# A Wrong Unit in Someone Else's **README**

<QuickCheck>
<template #task>

A public package's README has a wrong unit; you cannot push there. The steps?

</template>
<template #answer>

Fork, branch, commit, push to the fork, pull request.

</template>
</QuickCheck>

<!--
**Skip if late.**
(~1 min)
-->

---
layout: section
hideInToc: true
---

# Reading a History for **Answers**

Who changed a line, and a file that was deleted.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Who Changed Line 7 of the Raw **Table**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ git log --oneline -- data/raw
2bf681e Correct June to 429,61
007e2ba Revert "Remove the raw table, the README has the mean"
ad42fb5 Remove the raw table, the README has the mean
f89c96f Add the table of 2024 and the script
```
```text
$ git blame -L 7,7 data/raw/co2_2024.csv
2bf681e (Tomas 2027-10-05 11:30:00 +0300 7) 2024-06;429,61
```
```text
$ git show 2bf681e
...
    As in my download of NOAA's file co2_mm_mlo.csv.
...
-2024-06;426,91
+2024-06;429,61
```
````

</div>

<div v-click class="note-text mt-sm">Commit <code>2bf681e</code> set June to <code>429,61</code>, but NOAA reads <code>426.91</code>. The revert, <code>29b6ce8</code>, brings back 424.60 ppm.</div>

<!--
**Do:** point back at the two copies of the table: the history now says which one is whose, when and why: line 7, June, Tomas, 5 October 2027, 11:30, "As in my download of NOAA's file".
**Say:** `-- data/raw` keeps the commits that changed files there: four, where a raw table should have one.
**Ask:** does the history say which value is right? No: it gives who, when and why; the value has to be looked up in NOAA's file. Click.
(~3 min)
-->

---
hideInToc: true
---

# A Key Committed, Then **Deleted**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ git log --oneline -- .env
88d29a4 Remove the key
19c1ff3 Save my settings
```
```text
$ git log --oneline -- .env
88d29a4 Remove the key
19c1ff3 Save my settings
$ git show 19c1ff3:.env
LLM_API_KEY=abc123-not-a-real-key
```
````

</div>

<div v-click class="note-text mt-sm">Everyone who can read the repository can read a pushed <strong>secret</strong>: revoke it. GitHub counted over 39 million leaked in 2024.</div>

<!--
**Say:** a secret is a key or a password; to revoke it is to have its provider cancel it. An API key lets a program use a service; this one is in `.env`, a file of settings. 
**Ask:** the newest commit has no `.env`. Is the key gone?
**Do:** click: the commit that deletes the file leaves the earlier commit, with the key, in the history.
**If asked:** GitHub Blog, 1 April 2025. GitHub's secret scanning finds some formats of key, not all.
(~2 min)
-->

---
hideInToc: true
---

# Keep Files Out of the Repository: **.gitignore**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact">

## .gitignore

```text
.env
results/
__pycache__/
.DS_Store
```

</div>

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ git status --short
?? .env
?? results/
```
```text
$ git status --short
?? .gitignore
```
````

</div>

</div>

<div class="note-text mt-sm">Git no longer offers to add keys, files a script makes, or system files.</div>

<!--
**Say:** it hides only files Git does not track now; the key of `19c1ff3` stays in the history all the same.
(~2 min)
-->

---
hideInToc: true
---

# Who Changed One Line of ROOT, and **When**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ head -55 core/base/inc/TTimeStamp.h | tail -1
   Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow)
```
```text
$ git blame -L 55,55 core/base/inc/TTimeStamp.h
cc20cb7f84 (Robert Hatcher 2026-12-15 04:12:27 -0600 55)    Long64_t fSec; …
```
````

</div>

<div v-click class="card card-primary pad-compact table-compact mt-sm">

| | |
|--|--|
| Who | Robert Hatcher |
| When | in `master` since 15 December 2026 |
| Why | a 32-bit count of seconds ends on 19 January 2038 |
| Read first by | the reviewer of pull request #24588 |
| Found by | one command; 99 890 commits read one a minute take 1665 hours |

</div>

<!--
**Ask:** line 55 again, as at the start. Which command names its commit? The one used on line 7 of the table: `git blame`, now with `-L 55,55`.
**Do:** click: the commit. Click: the rest, from the commit and its pull request.
**Say:** the question of the start: one a minute, the 99 890 commits are 1665 hours of reading; one command names the commit, and the page of one pull request gives the rest; a folder of copies answers none of the rows. Line 55 of `core/base/inc/TTimeStamp.h`, written 11–14 December, 3869 tests, 0 failed; 99 890 commits searched, counted on 21 December 2026.
**Say:** the history is a list of 99 890 rows, one per change, and one command found the row that last changed line 55. What a table of that length holds as a whole is read by counting its rows and drawing the counts.
**If asked:** a commit can also be found by what it broke, not by a line: `git bisect`, For the Curious.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| History | say where `add`, `commit` and `push` put a change; read a diff and a log (one `-`, one `+`) |
| Undoing | take back an edit (`restore`) or a commit (`ad42fb5`, by `007e2ba`); check an agent's changes |
| Together | settle a conflict (`027d3e9`, 2 parents); propose a change by fork and pull request |
| Answers | find who changed a line, when and why (June: `2bf681e`, reverted, 424.60 ppm; line 55: `cc20cb7`); keep keys out |

</div>

<!--
(~1 min)
-->

---
layout: section
hideInToc: true
---

# For the **Curious**

Derivations and second examples, for after the lecture.

---
hideInToc: true
---

# The Largest 32-Bit Count of Seconds, in January **2038**

<div class="card card-primary pad-compact table-compact mt-sm">

| Bits | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|--|--|--|--|--|--|--|--|--|
| Number | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |

</div>

<FormulaSteps class="mt-sm" steps="
  2^3 − 1 = 7
  2^{31} − 1 = 2\,147\,483\,647
  2\,147\,483\,647 \text{ s} \div 86\,400 = 24\,855 \text{ days, remainder } 11\,647 \text{ s}
  11\,647 \text{ s} = \text{3 h 14 min 7 s}
" />

<div class="note-text mt-sm">The first of 8 patterns is 0, so the largest is 7; of 32 bits one is the sign. Counted from 1 January 1970, 00:00 UTC, the last second is 19 January 2038, 03:14:07. One second later: −2 147 483 648 s, 13 December 1901, 20:45:52 UTC.</div>

---
class: fill
hideInToc: true
---

# Find the Commit That Broke a Result by **Halving**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p05_halving_16.svg">

<img class="fig fig-fill" src="/figures/viz_p05_halving_bar.svg">

</div>

<div class="card card-primary pad-compact mt-sm">

```text
$ git bisect start master 16d6408876
Bisecting: 49991 revisions left to test after this (roughly 16 steps)
```

</div>

<div class="note-text mt-sm">16 commits: 16 → 8 → 4 → 2 → 1, 4 tests. ROOT: 99 890 → 49 945 → … → 2 → 1, 17 tests. 2¹⁶ = 65 536 is fewer than 99 890; 2¹⁷ = 131 072 is more.</div>

<!--
**Say:** the 16 commits are a drawing, not the practice repository: the result is right before commit 11 and wrong from it on. Test 8 (right), 12 (wrong), 10 (right), 11 (wrong). Git counts the first test apart: 1 + 16 = 17.
**If asked:** why 49991 and not half of 99 889 (all but the commit known to be right)? Git takes the first commit it finds within about 0.1% of the half. The one it tests has 49 897 commits up to it. If it is right, 99 889 − 49 897 = 49 992 remain; the newest is already known to be wrong, so 49 991 are left to test. If it is wrong, 49 897 − 1 = 49 896 are left. A commit at the half exists; with this many commits Git does not look for it.
**If asked:** `git bisect good` and `git bisect bad` answer each test; `git bisect reset` ends it.
-->

---
hideInToc: true
---

# What Drive, Dropbox and Word **Keep**

<div class="card card-primary pad-compact table-compact mt-md">

| | Old versions kept | Who, when | Why |
|--|--|--|--|
| Google Drive | 30 days, or until 100 newer versions | yes | no |
| Dropbox | 30, 180 or 365 days, by plan | yes | no |
| Word, track changes | inside the one file, until accepted | yes | a comment, if written |
| Git | every commit, for good | yes | the message |

</div>

<div class="note-text mt-sm">Google Drive Help and Dropbox Help, read on 21 December 2026.</div>

---
hideInToc: true
---

# The Commit **Message**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## Vague

```text
update
fixed stuff
final version
```

</div>

<div class="card card-primary pad-compact">

## Clear

```text
Add the README
Give the mean of 2024 in the README
Correct June to 429,61
```

</div>

</div>

<div class="note-text mt-sm">The first line: what the commit does, about 50 characters. A blank line, then why.</div>

---
hideInToc: true
class: demo
---

# The History as a Line of **Commits**

<CommitGraph stage="alone" :start="2" src="p5_practice_repo" class="fig-fill mt-sm" />

<!--
**Do:** it opens on `aad8806`, `f89c96f`, `2e63716`, as the branch slide ended. "commit" once (`ad42fb5`, the table removed), then "revert": `007e2ba`, drawn as a new dot with an arrow back to the commit it undoes. The name `main` moves to the new dot each time. Under the dots `git log --oneline` grows by one line each press, five at the end.
-->

---
hideInToc: true
---

# What `git status --short` Says in Each **State**

<div class="card card-primary pad-compact table-compact mt-md">

| Printed | Working folder | Staging area | Next step |
|--|--|--|--|
| `?? README.md` | a file Git has no version of | – | `git add` |
| `A  README.md` | the same as staged | a new file | `git commit` |
| ` M README.md` | edited | as last committed | `git add`, or `git restore` |
| `M  README.md` | the same as staged | edited | `git commit` |
| `MM README.md` | edited again | edited | `git diff`, then decide |
| `UU README.md` | a conflict | – | write the line, `git add` |
| (nothing) | clean | clean | – |

</div>

---
hideInToc: true
---

# The Undo for Each State of a **Change**

<div class="card card-primary pad-compact table-compact mt-md">

| The change is | Command | What is left |
|--|--|--|
| saved, not staged | `git restore FILE` | nothing of the edit |
| staged | `git restore --staged FILE` | the edit, unstaged |
| committed, not pushed | `git commit --amend` (the last one) | a new commit in its place |
| pushed | `git revert ID` | both commits in the history |

</div>

---
hideInToc: true
---

# Common Git Errors and Their **Fixes**

<div class="card card-primary pad-compact table-compact mt-md">

| Git prints | Means | Fix |
|--|--|--|
| `! [rejected] … (fetch first)` | GitHub has commits this copy lacks | `git pull`, then `git push` |
| `CONFLICT (content)` | both changed the same or neighbouring lines | write the line, `git add`, `git commit` |
| `Need to specify how to reconcile divergent branches` | no `pull.rebase` setting | `git config --global pull.rebase false` |
| `Permission denied (publickey)` | GitHub does not know this laptop's key | add the public key on GitHub |
| `nothing added to commit` | nothing was staged | `git add` first |

</div>

---
hideInToc: true
---

# Where Git Comes **From**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

## Git

| | |
|--|--|
| Why | in 2005 the Linux kernel lost its free licence of BitKeeper |
| First commit | `e83c516`, 7 April 2005, Linus Torvalds |

</div>

<div class="card card-primary pad-compact table-compact">

## ROOT

| | |
|--|--|
| First commit | `16d6408`, 16 May 2000 |
| Before Git | CVS, then Subversion; the history moved with every commit |

</div>

</div>

<div class="note-text mt-sm">Pro Git, “A Short History of Git”; GitHub's copy of Git's own history.</div>

---
hideInToc: true
---

# Correct the Last Commit: **amend**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ git log --oneline
f89c96f Add the table of 2024 and the script
aad8806 Add the README
$ git commit --amend -m "Add the table of 2024 and the script that averages it"
[main 63d8003] Add the table of 2024 and the script that averages it
 Date: Tue Oct 5 10:10:00 2027 +0300
$ git log --oneline
63d8003 Add the table of 2024 and the script that averages it
aad8806 Add the README
```

</div>

<div class="note-text mt-sm">A new commit replaces the last one: a new id. Only before a push.</div>

---
hideInToc: true
---

# A Tag Names a **Version**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ git tag -a v1 -m "The mean of 2024: 424.60 ppm" 007e2ba
$ git describe 29b6ce8
v1-8-g29b6ce8
```

</div>

<div class="note-text mt-sm"><code>v1-8-g29b6ce8</code>: 8 commits after the tag <code>v1</code>, at commit <code>29b6ce8</code>.</div>

---
hideInToc: true
---

# The Data File Has an **Id**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ git hash-object data/raw/co2_2024.csv
6c0d1c063f734e0814164f4f620c219269867ec5
$ git cat-file -s 6c0d1c0
194
$ printf 'blob 194\0' | cat - data/raw/co2_2024.csv | sha1sum
6c0d1c063f734e0814164f4f620c219269867ec5  -
```

</div>

<div class="note-text mt-sm">Git hashes “blob”, the size, a zero byte, then the bytes. Equal bytes give an equal id on any laptop.</div>

---
hideInToc: true
---

# The Tree Git Keeps for a **Folder**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ git cat-file -p 'f89c96f^{tree}'
100644 blob f76f39b2dfde24dbfa8ae02dcfbb9674937c8f2f    README.md
040000 tree 3619d0dd01edd0a274d6f53225644423cc16bb93    data
040000 tree e784f007b81aaaaa6b160fdd639ad2e2a3a171e5    scripts
$ git cat-file -p 'f89c96f:data/raw'
100644 blob 6c0d1c063f734e0814164f4f620c219269867ec5    co2_2024.csv
```

</div>

<div class="note-text mt-sm">A tree: a list of names, each with the id of its content. The tree has an id too.</div>

---
hideInToc: true
---

# The Text of a **Commit**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ git cat-file -p f89c96f
tree 48e8ed238614d9a50508e7c09d4be801688155bb
parent aad8806800e2a1b5fe25169467524de67fa7058a
author Smiltė <smilte@example.org> 1822720200 +0300
committer Smiltė <smilte@example.org> 1822720200 +0300

Add the table of 2024 and the script
```

</div>

<div class="note-text mt-sm">The tree of the whole project, the parent, who and when (seconds since 1970), why. Its checksum is <code>f89c96f…</code>.</div>

---
hideInToc: true
---

# A Branch Is a Name for a **Commit**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ cat .git/HEAD
ref: refs/heads/main
$ git rev-parse main
29b6ce80e92744858a1bc14a65cc89ffb5c77195
```

</div>

<div class="note-text mt-sm">A commit names its parent, so the newest commit reaches every older one: the history is a graph.</div>

---
hideInToc: true
---

# Which Data Files Fit in a **Repository**

<div class="card card-primary pad-compact table-compact mt-md">

| File | Size | In Git? |
|--|--|--|
| `co2_2024.csv` | 194 bytes | yes |
| NOAA's `co2_mm_mlo.csv` | 38 894 bytes | yes |
| ROOT's whole history | 1.6 GB on GitHub | it is the repository |
| A data set of many GB | – | no: its address and checksum in the README |

</div>

<div class="note-text mt-sm">Git keeps every version of every file: a large file that changes is kept many times.</div>

---
hideInToc: true
---

# Line Ends Fixed to LF: **.gitattributes**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## .gitattributes

```text
*.csv text eol=lf
*.py  text eol=lf
```

</div>

<div class="card card-primary pad-compact table-compact">

| Line ends | Bytes of `co2_2024.csv` | Checksum |
|--|--|--|
| LF | 194 | `6c0d1c06…` |
| CRLF | 207 | another |

</div>

</div>

<div class="note-text mt-sm">Windows ends a line with two bytes, CR and LF. <code>eol=lf</code> keeps one, so every laptop hashes the same bytes.</div>

---
layout: section
hideInToc: true
---

# Check **Yourself**

Questions on this lecture, for after it.

---
hideInToc: true
---

<MCQ
  question="`git commit` printed a new id, but a colleague sees nothing new on GitHub. Why?"
  :options="['GitHub is slow to show commits', 'The commit failed', 'The commit is on the laptop; git push sends it', 'The file was not saved']"
  :correct="2"
  explanation="A commit is stored in the laptop's repository. Only git push sends it to GitHub."
/>

---
hideInToc: true
---

<MCQ
  question="A diff of a table of twelve rows shows one line with `-` and one with `+`. What changed?"
  :options="['Two rows', 'One row', 'One row removed, one row added at the end', 'Nothing: the lines cancel']"
  :correct="1"
  explanation="A changed line is shown as one line removed and one line added: one row changed."
/>

---
hideInToc: true
---

<MCQ
  question="`git push` answers `! [rejected] main -> main (fetch first)`. What now?"
  :options="['Delete the repository and clone it again', 'git push again until it works', 'git revert the last commit', 'git pull, settle a conflict if there is one, then git push']"
  :correct="3"
  explanation="GitHub has a commit this copy lacks. Pull it, merge, then push on top."
/>

---
hideInToc: true
---

<MCQ
  question="An agent asked to update the README leaves `git status --short` with ` M README.md`, ` M data/raw/co2_2024.csv` and `?? data/raw/co2_2024_clean.csv`. Before committing:"
  :options="['Commit everything: the agent checked it', 'Restore data/raw, move or remove the new file, until git status --short -- data/raw prints nothing', 'Commit README.md and the new file only', 'Run the script: if it prints a mean, the table is fine']"
  :correct="1"
  explanation="A raw table changes only when its source changes. git restore data/raw brings it back; git clean -n lists the new file."
/>

---
hideInToc: true
---

<MCQ
  question="A key was committed and pushed, then deleted in the next commit. Is it gone?"
  :options="['Yes: the file is deleted', 'Yes, after git push', 'No: every clone holds the commit that added it; revoke the key', 'Only if the repository is private']"
  :correct="2"
  explanation="git show of the old commit prints the key. Revoke it at its provider."
/>

---
hideInToc: true
---

<MCQ
  question="A pull request with 7 commits is merged as a squash merge. How many commits does `master` gain, and how many parents has the new commit?"
  :options="['1 and 1', '7 and 1', '8 and 2', '1 and 2']"
  :correct="0"
  explanation="A squash merge writes the branch's changes as one new commit whose one parent is the commit master ended on."
/>
