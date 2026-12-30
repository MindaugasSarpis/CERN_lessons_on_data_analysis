---
layout: cover
title: "Git and GitHub"
aims: [reproducibility, data-and-files]
---

<!--
**Say:** a project changes every day. Today every change gets an author, a date and a reason, first on one laptop, then shared with others.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# Version control is a system that records changes to a file or set of files over time so that you can recall specific versions **later**.

Scott Chacon and Ben Straub, *Pro Git*, second edition (2014)

<!--
**Say:** "records changes" and "recall" are the two halves of today: keeping a history, then reading it.
**If asked:** the book is free at git-scm.com/book, under CC BY-NC-SA 3.0.
(~1 min)
-->

---
hideInToc: true
---

# The Data: the History of **ROOT**

<DataCard id="root-history" deck="p5" />

<div class="note-text">ROOT stores, reads and fits the data of the LHC experiments. A <strong>mark</strong>: how a file writes what it does not know.</div>

<!--
**Say:** a history is a data set: one row per change. ROOT's has 99 890 rows on 21 December 2026, about 10 a day since May 2000.
**Say:** its mark: a change never committed is not in it, and the oldest commit names its author "Unknown Author".
**If asked:** nobody clones it today: 1.6 GB on GitHub.
(~3 min)
-->

---
hideInToc: true
---

# One Commit of ROOT: Who, When and **Why**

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

<div class="card card-primary pad-compact table-compact mt-sm">

| | |
|--|--|
| Who | Robert Hatcher |
| When | in ROOT's history since 15 December 2026, 10:12 UTC; written 11–14 December |
| Why | “Fix Y2038 overflow in TTimeStamp” |
| Which lines | 4 files, +271 −35 |

</div>

<!--
**Ask:** who changed one line of a file, and when? How would you find out in a folder of copies?
**Say:** every commit of the 99 890 carries these four. 04:12 −0600 is the author's own clock, 10:12 UTC.
**If asked:** Git prints as many digits of the id as this large history needs; `cc20cb7` is enough to name it.
(~3 min)
-->

---
hideInToc: true
---

# The Line of `TTimeStamp.h` That **Changed**

<div class="card card-primary pad-compact mt-md">

## Before: 32 bits

```text
Int_t  fSec;      // seconds
```

</div>

<div class="card card-primary pad-compact mt-sm">

## After: 64 bits

```text
Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow)
```

</div>

<div class="note-text mt-md"><code>fSec</code> counts seconds since 1 January 1970, 00:00 UTC. 32 bits end at 2 147 483 647 s: 19 January 2038.</div>

<!--
**Say:** line 55 of the file, one line of 271. The count of seconds ran in a box too small for dates after January 2038; the fix makes the box larger. Line 2 of the file names R. Hatcher, 30 September 2001: the class's author widened its counter 25 years later.
**If asked:** why 2 147 483 647, and how it becomes that date: For the Curious, step by step. One second later a 32-bit count reads 13 December 1901, 20:45:52 UTC. 64 bits last about 292 billion years.
(~2 min)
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

<div class="note-text">Twelve of NOAA's 825 monthly rows, each from 18 to 29 measured days. None carries a <strong>mark</strong> for “not known”.</div>

<!--
**Say:** the project is a folder of text files, a table and a script; today every change to them gets an author, a date and a reason.
**If asked:** the `;` and the decimal comma are what a spreadsheet set to Lithuanian writes. NOAA's own marks, `-1`, `-9.99`, `-0.99`, stand in other columns of its file.
(~2 min)
-->

---
hideInToc: true
---

# The Three Files of the **Project**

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

<div>

```text
co2-2024/
  README.md
  data/raw/co2_2024.csv
  scripts/mean_co2.py
```

<div class="card card-primary pad-compact table-compact mt-sm">

| | |
|--|--|
| `$ …` | typed |
| the other lines | the answer |

</div>

</div>

</div>

<div class="note-text mt-sm">A <strong>script</strong>: a file of commands. <strong>Mean</strong>: the sum ÷ how many, 5095.25 ÷ 12 = 424.60 ppm. <code>.replace</code>: a method of the text, like <code>split</code>.</div>

<!--
**Say:** every line but one is built as before: the loop over the file, the header line skipped, `split`, `float`, `round`. Line 7 turns `426,91` into the number 426.91: `.replace` swaps the comma for a point, `float` reads it. `parts[1]` is the second piece: Python counts from 0.
**Say:** `12 424.6`: 12 months, mean 424.6 ppm; `round` keeps two decimals and Python prints no trailing zero, so 424.60 shows as 424.6.
(~2 min)
-->

---
hideInToc: true
---

# Versions Kept as **Copies**

<div class="grid-2 gap-md mt-sm">

```text
$ ls
co2_2024_final.csv
co2_2024_final_v2.csv
co2_2024_final_v2_corrected.csv
```

<div>

<div class="card card-primary pad-compact">

## Smiltė's copy

```text
2024-05;426,90
2024-06;426,91
2024-07;425,55
```

</div>

<div class="card card-primary pad-compact mt-sm">

## The copy Tomas sent back

```text
2024-05;426,90
2024-06;429,61
2024-07;425,55
```

</div>

</div>

</div>

<div class="card card-primary pad-compact table-compact mt-sm">

| | |
|--|--|
| Do they differ? | Line 7, June: mean 424.60 against 424.83 ppm; both files 194 bytes |
| Who, when, why? | Nothing in either file |

</div>

<!--
**Do:** a show of hands: who has files named final, final_v2?
**Ask:** which copy holds NOAA's value? Neither file can say.
(~3 min)
-->

---
hideInToc: true
class: fill
---

# A File as a Sequence of **Changes**

<img class="fig fig-fill mt-sm" src="/figures/viz_p05_changes.svg">

<div class="note-text">A version control system records each change with its author, date and reason. The record is the <strong>history</strong>.</div>

<!--
**Say:** three versions of the README, each with who, when and why. Nothing is copied by hand; any earlier version comes back.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# A Change Is Lines Removed and Lines **Added**

<div class="note-text">A <strong>diff</strong> lists the lines that went (<code>-</code>) and the lines that came (<code>+</code>). A changed line is one of each.</div>

<DiffHunks mode="pair" src="p5_diff_table" :labels="['Smiltė’s copy', 'the copy Tomas sent back']" class="fig-fill mt-sm" />

<!--
**Ask:** "two versions", 13 lines and 194 bytes in each: which line differs? Line 7, lit in both: `2024-06;426,91` and `2024-06;429,61`; means 424.60 and 424.83 ppm.
**Do:** "as a diff": the 8 lines Git prints, one `-`, one `+`; under them `1 file changed, 1 insertion(+), 1 deletion(-)`; unchanged 12 of 13 lines, mean 424.60 → 424.83 ppm. Then reset.
**Say:** the lines without a sign are unchanged, shown so that the place can be found; the other 12 lines of the table did not change.
**If asked:** Git prints four lines naming the file and `@@ -4,7 +4,7 @@` above these: seven lines from line 4 before, seven lines from line 4 after.
(~3 min)
-->

---
hideInToc: true
---

# Reading a **Diff** of ROOT

<QuickCheck>
<template #task>

The first changed block of `TTimeStamp.h` in `cc20cb7`: lines removed, lines added?

```diff
 private:
-   Int_t  fSec;      // seconds
-   Int_t  fNanoSec;  // nanoseconds
+   Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow)
+   Int_t    fNanoSec;  // nanoseconds
```

</template>
<template #answer>

2 removed, 2 added; the second pair differs only in its spaces.

</template>
</QuickCheck>

<!--
**Say:** the first pair is line 55. A diff works on lines: it does not know that only the spaces of the second pair moved, so it counts one removed and one added.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# Where a Change Goes: add, commit, **push**

<img class="fig fig-fill mt-sm" src="/figures/viz_p05_places.svg">

<div class="grid-3 gap-md mt-sm">

<div class="card card-primary pad-compact">

## git add

the saved file → the staging area

</div>

<div class="card card-primary pad-compact">

## git commit

what is staged → one **commit**

</div>

<div class="card card-primary pad-compact">

## git push

the commits → GitHub

</div>

</div>

<!--
**Say:** four places: the working folder, the files on disk; the staging area, what the next commit will hold; the repository, the folder `.git` with every commit; GitHub, a second copy. Until push nobody else sees anything.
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

<div class="note-text mt-sm"><code>git init</code> makes the folder <code>.git</code>: an empty repository. <code>??</code>: <strong>untracked</strong>, Git sees the file and has no version of it.</div>

<!--
**Say:** `git status` changes nothing; it is typed before and after every other command today. The name and e-mail a commit carries come from `git config`; the room sets its own in the seminar.
**If asked:** without `--short` the same in sentences, with a hint for the next command.
(~2 min)
-->

---
hideInToc: true
class: live
---

# Choose What Goes into the Next Commit: **add**

<div class="grid-side gap-md mt-sm">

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

<div class="note-text mt-sm"><code>A</code>: staged, in the next commit.</div>

<!--
**Live:** in the prepared folder `co2-2024` (three files, no `.git`): `git init`, `git status --short`, `git add README.md`, `git status --short`.
**Say:** the other two files wait.
(~3 min)
-->

---
hideInToc: true
class: live
---

# Store the Staged Files as a Commit: **commit**

<div class="grid-2 gap-md mt-sm">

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

<div class="note-text mt-sm"><code>main</code>: the name of this line of commits; <code>root-commit</code>: its first. The message says what the commit does, in about 50 characters.</div>

<!--
**Live:** the commit; then `git add data scripts` and `git commit -m "Add the table of 2024 and the script"` (2 files, 22 insertions).
**Say:** the room's id differs from the slide's: another name and another minute. A message like "update" or "final version" tells a reader nothing a year later.
**If asked:** the name `main` comes from Git's settings (`init.defaultBranch`, set in the seminar); ROOT's is `master`.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# What a Commit **Keeps**

<div class="note-text"><strong>commit id</strong>: a checksum (a number computed from all the bytes), 40 hexadecimal digits, 0–9 and a–f. <strong>parent</strong>: the commit before it.</div>

<CommitId src="p5_commit_id" class="fig-fill mt-sm" />

<!--
**Do:** June `426,90`: the file's checksum `6c0d1c06…` becomes `55d0bb81…`, the commit id `d5e09d096e…`, 36 of 40 digits differ; the script still prints `12 424.6`, the table still has 194 bytes. Back to `426,91`: `f89c96fc03…` again, 0 of 40. "who, when" (Tomas, 10:11): `64fb60e3…`, 38 of 40; with "why" ("update"): `3c2b5f11…`, 37. June `429,61`, the value Tomas sent back: file `28bc8988…`, the script prints `12 424.83`. Then reset.
**Say:** the second row is the parent, `aad8806`: a commit names the one it was made on, so the order of a history is in the commits themselves. The first commit has none.
**Say:** one digit of one month, and the file's checksum and the commit's id are other numbers; the old value gives the old id back. The same commit has the same id on every copy of the repository; the room's ids on the slide before differ because the name and the minute differ.
**If asked:** Git puts a short header before the bytes, `blob 194` and a zero byte; For the Curious hashes one by hand.
(~3.5 min)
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

<div class="note-text mt-sm"><code>git diff</code>: the working folder against the staging area. Read it before every commit.</div>

<!--
**Say:** the edit is saved in the working folder and nowhere else yet: four lines added at the end of the README.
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
**Do:** the room says the status line before each press. add (`M  README.md`, "Changes to be committed"); edit (`MM README.md`: v3, two more lines, in the working folder only); commit (`[main 2e63716] Give the mean of 2024 in the README`, `1 file changed, 4 insertions(+)`; status ` M README.md`: the commit holds the first edit); restore (the second edit is gone, crossed in the failure colour, "2 lines, no copy"; "nothing to commit, working tree clean"). Then reset.
**Say:** the GitHub column is dimmed, "not connected yet": nobody else sees any of this. Under the columns, the last line of each version; "different versions" counts 2, 2, 3, 2, 1.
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

` M scripts/mean_co2.py`: that edit is only in the working folder.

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

<div class="note-text">Each stroke joins a commit to its parent. <strong>branch</strong>: a name on the newest commit; it moves with each new commit.</div>

<CommitGraph stage="alone" upto="2e63716" src="p5_practice_repo" class="fig-fill mt-sm" />

<!--
**Say:** one repository, three moments: 10:00, 10:10, 10:20. `git commit` adds one commit whose parent is the commit `main` stood on, and moves `main` to it. The dots already there keep their ids.
**Ask:** before each press, the parent of the next commit? `f89c96f`'s is `aad8806`, `2e63716`'s is `f89c96f`; and of `aad8806`? None.
**Do:** "commit" twice: `f89c96f`, then `2e63716`; `main` moves to the new dot, and `git log --oneline` under the dots grows by one line.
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

<div class="note-text mt-sm">Newest first. <code>HEAD</code>: the commit the working folder is at, here the newest of <code>main</code>. ROOT's branch: <code>master</code>, 26 years, about 10 commits a day.</div>

<!--
**Say:** one line per commit: this is where the first line of the message is read. `(HEAD -> main)` stands on the newest commit, as the name in the figure. Clicks 1 and 2 are on a clone of ROOT. The oldest commit of ROOT names no author: what was not recorded in 2000 cannot be read from the history now.
**If asked:** cvs2svn: ROOT's history moved from CVS to Subversion to Git and kept every commit. 14 of the 99 890 commits changed `TTimeStamp.h` at its present path.
(~2.5 min)
-->

---
hideInToc: true
class: demo
---

# A Remote Is a Second **Copy**

<div class="note-text">A <strong>remote</strong>: the same repository on another computer, the same commits under the same ids. <code>origin</code>: the usual name of the first; <code>origin/main</code>: its <code>main</code>.</div>

<GitPlaces stage="github" src="p5_practice_repo" class="fig-fill mt-sm" />

<!--
**Ask:** what is a second copy for? A lost laptop, a second computer, other people. Before the press: what will GitHub hold after the push? The three commits, under the same ids.
**Do:** "push": `aad8806`, `f89c96f`, `2e63716` appear in the GitHub column; `* [new branch]      main -> main`; "Your branch is up to date with 'origin/main'."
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

<div class="note-text mt-sm">An <strong>SSH key</strong> tells GitHub which laptop is pushing: a private file on the laptop, its public half on GitHub.</div>

<!--
**Live:** `git remote add`, `git push -u origin main` to an empty repository made before the lecture; reload its page: the commits, under the same ids.
**Say:** push sends the commits GitHub lacks; a staged edit is not a commit and stays behind.
**If asked:** `-u` remembers `origin main`, so that a later `git push` or `git pull` needs no more words. If the network is down, the recorded lines are on the slide, and the slide before, "A Remote Is a Second Copy", plays the push.
(~4 min)
-->

---
layout: section
hideInToc: true
---

# **Undoing**

An edit and a commit are taken back in different ways.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Undo an Edit: **restore**

<div class="grid-2 gap-md mt-sm">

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

<div class="note-text mt-sm">An edit that was never committed and is discarded is gone: Git has no copy of it. Read the diff first.</div>

<!--
**Say:** the edit deleted the README's two lines that start with `- `. `--stat`: one line per file, the count of lines, a `-` or `+` for each.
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
$ git log --oneline -3
ad42fb5 (HEAD -> main, origin/main) Remove the raw table, the README has the mean
2e63716 Give the mean of 2024 in the README
f89c96f Add the table of 2024 and the script
$ git show --stat ad42fb5
...
 data/raw/co2_2024.csv | 13 -------------
 1 file changed, 13 deletions(-)
```
```text
$ git log --oneline -3
ad42fb5 (HEAD -> main, origin/main) Remove the raw table, the README has the mean
2e63716 Give the mean of 2024 in the README
f89c96f Add the table of 2024 and the script
$ git revert --no-edit ad42fb5
[main 007e2ba] Revert "Remove the raw table, the README has the mean"
 1 file changed, 13 insertions(+)
 create mode 100644 data/raw/co2_2024.csv
```
```text
$ git revert --no-edit ad42fb5
[main 007e2ba] Revert "Remove the raw table, the README has the mean"
 1 file changed, 13 insertions(+)
 create mode 100644 data/raw/co2_2024.csv
$ python scripts/mean_co2.py
12 424.6
$ git push
   ad42fb5..007e2ba  main -> main
```
````

</div>

<div class="note-text mt-sm"><code>revert</code> adds a commit with the opposite change. Nothing leaves the history, so it is safe for commits already pushed.</div>

<!--
**Ask:** a file is missing: which commit removed it, and where is that written?
**Say:** the last three commits (`-3`): the newest message names the table. `git show --stat`, the command that read ROOT's commit, confirms it before anything is changed: one file, 13 lines gone. Then the revert puts the 13 lines back. `origin/main` stands on `ad42fb5` too: it was pushed at 10:30, so it is undone by a new commit. The history keeps the mistake and its correction, each with its reason.
**If asked:** with a hundred commits, `git log --oneline -- data/raw/co2_2024.csv` keeps those that changed this file, a removed one too.
(~4 min)
-->

---
hideInToc: true
---

# Which Undo: restore or **revert**

<QuickCheck>
<template #task>

1: an edit, not committed. 2: a commit pushed three days ago. Which command takes each back?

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
  machine="session 3: README.md and scripts/mean_co2.py changed, 2 new files; session 2: README.md, 2 new files; session 1: nothing changed"
/>

<!--
**Say:** an agent edits files in the folder and runs commands; nothing of that is committed yet. Sessions 1 and 2 were one model, session 3 a smaller one. The repository was at `007e2ba`, the working folder clean.
**Ask:** before reading its summary: which command says what it touched?
(~3 min)
-->

---
hideInToc: true
class: demo
---

# What the Agent Changed: git status, git diff **-&#45;stat**

<div class="note-text">The list is read beside the one file that was asked for.</div>

<DiffHunks mode="stat" src="p5_agent_diff" guard="data/raw" class="fig-fill mt-sm" />

<!--
**Do:** open `README.md` (asked for, +11 −2: the first 4 of its 13 changed lines, each whole; the line of the raw file came back with "(as received, not edited)" at its end), then `scripts/mean_co2.py` (not asked for, +12 −7: the first 8 of 19; it now reads `data/clean`), then "new files": `data/clean/co2_2024.csv`, 13 lines, and `scripts/clean_co2.py`, 37 lines. Git's summary: `2 files changed, 23 insertions(+), 9 deletions(-)`; the status lists four entries. Readout: changed, not asked for 1; new 2; under `data/raw` 0. Sessions 1 and 2 only if asked.
**Say:** `git status --short` is the complete list; `git diff --stat` counts lines only in files Git already has. Nothing under `data/raw`: in all three sessions the raw table stayed as it was.
(~3 min)
-->

---
hideInToc: true
---

# Check `data/raw`, Restore What Was Not **Asked**

<MachineCheck part="check"
  verify="git status --short -- data/raw prints nothing; one script changed unasked, in session 3"
  validate="what “clean” was to mean: two sessions wrote a copy in another format, one asked">

| Check | Expected | Session 1 | Session 2 | Session 3 |
|--|--|--|--|--|
| Lines under `data/raw` | 0 | 0 | 0 | 0 |
| Changed, not asked for | 0 | 0 | 0 | `scripts/mean_co2.py` |
| Script prints | `12 424.6` | `12 424.6` | `12 424.6` | `12 424.60` |

</MachineCheck>

````md magic-move
```text
$ git status --short -- data/raw
$ git restore scripts/mean_co2.py
```
```text
$ python scripts/mean_co2.py
12 424.6
```
````

<div class="note-text mt-sm">The prompt as a specification: change nothing under <code>data/raw</code>; write cleaned copies to <code>data/processed</code>.</div>

<!--
**Say:** the empty status under `data/raw` is the check; a mean that still prints 424.6 would not show the table is unchanged. Session 3 rewrote the script to read its own cleaned copy: `git restore` brings the committed script back.
**If asked:** a new file Git never had is listed by `git clean -n` and deleted by `git clean -f`; a cleaned copy worth keeping is moved to `data/processed`.
(~2.5 min)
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
hideInToc: true
---

# Two Ways to Work **Together**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact">

## A shared repository

<img class="fig fig-fill" src="/figures/viz_p05_ways_shared.svg">

</div>

<div class="card card-primary pad-compact">

## A fork and a request

<img class="fig fig-fill" src="/figures/viz_p05_ways_fork.svg">

</div>

</div>

<div class="note-text mt-sm">A group that works together every day shares one repository; anyone else proposes a change from a copy of their own.</div>

<!--
**Say:** Smiltė and Tomas take the left way; the contributors of ROOT, with its 1653 forks, take the right.
(~2 min)
-->

---
hideInToc: true
class: room
---

# Two Edits of One Printed Page, Merged by **Hand**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## 1. One sheet

Three numbered lines, copied twice.

</div>

<div class="card card-primary pad-compact">

## 2. Two edits

Each volunteer edits alone.

</div>

<div class="card card-primary pad-compact">

## 3. One merged sheet

A third copies both edits.

</div>

</div>

<div v-click class="card card-primary pad-compact table-compact mt-md">

| Round | Edited | Questions |
|--|--|--|
| 1 | lines 2 and 3 | 0 |
| 2 | line 1, twice | 1 |

</div>

<div class="note-text mt-sm">A <strong>merge</strong> joins two versions that started from one.</div>

<!--
**Do:** three volunteers; the sheets of the lecture page. Round 1: A says where Mauna Loa is (line 2), B what the script prints (line 3); the third copies both onto the blank sheet: 2 lines, 0 questions. Round 2: both give the unit, ppm, in line 1: two versions of one line, 1 question, and the room decides.
**Say:** Git does what the third volunteer did, line by line: edits to different lines are joined without a question.
(~7 min)
-->

---
hideInToc: true
---

# Tomas Clones and Pushes, Smiltė **Pulls**

<img class="fig mt-sm" src="/figures/viz_p05_remote_clone.svg">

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

<div class="note-text mt-sm"><strong>clone</strong>: a copy of a repository with every commit, on another computer. <strong>pull</strong>: fetch the commits GitHub has and this copy lacks.</div>

<!--
**Say:** clicks 1 and 2 are Tomas's laptop, click 3 Smiltė's. Three copies, the same ids in each. Tomas's commit is the change of the two copies: line 7, one `-`, one `+`. "Fast-forward": her copy had nothing new of its own. Her script now prints `12 424.83`.
**If asked:** Tomas may push because Smiltė named him a collaborator in the repository's settings; anyone else takes the way of a fork. The second `-m` puts the reason under the first line; the file it names, cut here, is `co2_mm_mlo.csv`.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# Both Commit, the Second Push Is **Refused**

<div class="note-text">A push may only add commits on top of what GitHub has. First <code>git pull</code>, then push.</div>

<PushOrder src="p5_push_order" class="fig-fill mt-sm" />

<!--
**Ask:** both have committed on top of `2bf681e`, Tomas `983a52e` at 11:40, Smiltė `2e9914a` at 11:45; GitHub has `2bf681e`. Whose push will be refused?
**Do:** "Tomas" (the order of the story): GitHub gains `983a52e`, `2bf681e..983a52e  main -> main`; Smiltė's push: `! [rejected]  main -> main (fetch first)`. Ask: and if Smiltė had pushed first? "Smiltė": `2bf681e..2e9914a  main -> main`, and Tomas is refused. Back to "Tomas": the story goes on from there.
**Say:** nothing is broken and nothing is lost: the second push would drop the commit of the first, so Git refuses. The order decides, not the person.
(~3.5 min)
-->

---
hideInToc: true
class: demo
---

# Which Edit by Tomas Gives a **Conflict**

<div class="note-text">Smiltė changed line 3 of the README (<code>2e9914a</code>). Tomas edits one place and pushes first; Smiltė pulls.</div>

<MergeOrConflict src="p5_merge_cases" class="fig-fill mt-sm" />

<!--
**Ask:** for each place, before "pull": does Git merge the two edits by itself, or stop?
**Do:** "line 1", "pull": merged, 2 parents. "line 12" (the mean with June corrected, 424.83): merged. "new line 4", a line added under hers: a conflict, though her line is untouched. Last "line 3", the story's commit `983a52e`: the conflict of the next slide.
**Say:** in these four pulls, edits with an unchanged line between them merged; edits on the same line or on neighbouring lines stopped, for a person to decide.
(~2.5 min)
-->

---
hideInToc: true
---

# A Merge **Conflict**

<div class="card card-primary pad-compact mt-sm">

````md magic-move
```text
$ git pull --no-edit
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```
```text
$ git status --short
UU README.md
```
```text
Monthly mean CO2 at Mauna Loa, Hawaii, in ppm, for 2024, and a script that averages them.
$ git add README.md
$ git commit --no-edit
[main 027d3e9] Merge branch 'main' of github.com:smilte-example/co2-2024
$ git push
   983a52e..027d3e9  main -> main
```
````

</div>

<div class="note-text mt-sm">Both changed line 3: a <strong>conflict</strong>. Git keeps both texts; a person writes the line that stays.</div>

<div v-click="[1, 2]" class="card card-primary pad-compact table-compact mt-sm">

| `README.md`, lines 3–7 |
|--|
| `<<<<<<< HEAD` |
| `The twelve monthly means of CO2 in 2024, in ppm, and a script that averages them.` |
| `=======` |
| `Monthly mean CO2 at Mauna Loa, Hawaii, for the twelve months of 2024.` |
| `>>>>>>> 983a52ecd6c7c7e7661f32342bb7228138aa5bcb` |

</div>

<!--
**Say:** above `=======` her line, below his, named by his commit's id; a conflict is no error. The five lines are replaced by the one line that stays. `git add` tells Git the conflict is settled, the commit closes the merge.
**If asked:** this laptop has `pull.rebase false`, set in the seminar; without it Git stops with "Need to specify how to reconcile divergent branches". `git merge --abort` puts everything back as it was before the pull.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# A Merge Has Two **Parents**

<div class="note-text"><code>027d3e9</code> joins two lines of commits: hers and his both stay in the history.</div>

<CommitGraph stage="together" scene="shared" src="p5_practice_repo" class="fig-fill mt-sm" />

<!--
**Ask:** before "merge": how many parents will the merge commit have?
**Do:** "commit" (Tomas, `983a52e`, 11:40), "commit" (Smiltė, `2e9914a`, 11:45): two dots from `2bf681e`; "merge": `027d3e9`, "2 parents". Under it Git draws the same commits with characters, newest on top: `*` is a commit, the strokes are the lines to the parents.
**Say:** every commit so far had one parent, the first none. Tomas's and Smiltė's commits have the same parent, `2bf681e`. The merge is a commit made on both: its parents are `2e9914a`, hers, first, and `983a52e`, his. `main` stands on it, and from it every older commit is reached.
(~2 min)
-->

---
hideInToc: true
---

# Fork: a Copy on GitHub Under Your Own **Name**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

## root-project/root

| | |
|--|--|
| Forks | 1653 |
| Who may push | the ROOT team |
| Branch | `master` |

</div>

<div class="card card-primary pad-compact table-compact">

## nusense/root

| | |
|--|--|
| Made | “forked from root-project/root” |
| Commits | the same, under the same ids |
| Who may push | its owner |
| Branch | `rhatcher/fix_year_2038`: 3 commits on 11 December |

</div>

</div>

<img class="fig mt-sm" src="/figures/viz_p05_fork_branch.svg">

<div class="note-text mt-sm">A <strong>fork</strong> is a clone that GitHub makes, on GitHub. Commits on the second branch do not move <code>master</code>.</div>

<!--
**Say:** Robert Hatcher pushed his branch to his fork `nusense/root`; ROOT itself did not change. A repository may hold many branches, each a name on its own newest commit; this one left `master` at `e9d8214`, 10 December.
**If asked:** `git switch -c NAME` makes a branch and moves to it; the room types it in the seminar.
(~2.5 min)
-->

---
hideInToc: true
---

# Pull Request #24588 of ROOT, as **Opened**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

## The request

| | |
|--|--|
| Title | “[core] Widen TTimeStamp::fSec to Long64_t to fix the year-2038 overflow” |
| Into | `root-project:master` |
| From | `nusense:rhatcher/fix_year_2038` |
| Opened | 11 December 2026, 21:22 UTC |
| Commits | 3 |

</div>

<div class="card card-primary pad-compact table-compact">

## Its description

| | |
|--|--|
| Changes | `fSec` from `Int_t` (32 bits) to `Long64_t` (64 bits) |
| Why | the overflow at 2038-01-19 03:14:07 UTC |
| Tested | old and new files read by old and new code: five rows |
| Left open | 32-bit `time_t` platforms; a `UInt_t` setter until 2106 |

</div>

</div>

<div class="note-text mt-sm">A <strong>pull request</strong> asks the owners to take a branch in. Its page holds the discussion, the checks and the merge.</div>

<!--
**Say:** the request reads "into ← from". Nobody types `git pull` for it: the owners merge on its page.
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
| 14 Dec, 15:07 | reviewer, on one line of `TTimeStamp.h` | “Split in multiple lines.” |
| 14 Dec, 15:16 | reviewer | “LGTM, waiting for the unit tests before approval.” |
| 14 Dec, 15:51–16:28 | author | four commits, among them “add unit tests”: 2 files, 205 lines, 203 the new test file |
| 14 Dec | checks | 3869 tests, 0 failed |
| 14 Dec, 19:06 | reviewer | approved |

</div>

<div class="note-text mt-sm">A <strong>review</strong>: someone other than the author reads the diff, line by line, before it enters <code>master</code>.</div>

<!--
**Say:** a commit pushed to the branch later joins the request, and the checks run again: 75 886 runs of the 3869 tests on many systems.
**If asked:** "LGTM": looks good to me.
(~3 min)
-->

---
hideInToc: true
---

# The Merge of Pull Request **#24588**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| Merged | 15 December 2026, 10:12 UTC, by the reviewer |
| Commits | 7 on the branch → 1 on `master`, `cc20cb7` |
| Parents | one, `25e9e46` |
| Lines | 4 files, +271 −35 |
| Open for | 3 days 13 hours |

</div>

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ git show --stat cc20cb7
commit cc20cb7f84fae10b9cbf67d9c2459b105a0d3270
Author: Robert Hatcher <…>
```

</div>

</div>

<div class="note-text mt-sm">A <strong>squash merge</strong> writes a branch's commits as one. The author wrote the change; the reviewer read it and merged it.</div>

<!--
**Say:** the squash merge writes the changes of the branch's seven commits as one new commit on `master`, with one parent, the commit `master` ended on, and the author's name; the seven stay readable on the request's page. The commit read at the start came through this page: written 11 to 14 December, in `master` on the 15th.
**If asked:** the reviewer wrote "Should be a squash merge" 43 s after his approval; the author asked whether that was his to do, and another ROOT developer answered that it was a note for the team.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Pull Request #24588 on the Commit **Graph**

<div class="note-text"><code>master</code> of ROOT above, the branch of the fork below; a line joins each commit to its parent.</div>

<CommitGraph stage="together" scene="fork" src="p5_root_pr_graph" class="fig-fill mt-sm" />

<!--
**Do:** four presses: "commit" (three dots, 11 December), "pull request" (the arrow "#24588", opened 11 December, 21:22 UTC), "commit" (four more, 14 December), "squash merge": one dot `cc20cb7` on `master` after `25e9e46`, "1 parent", "7 commits → 1 commit", merged 15 December, 10:12 UTC; "54 other commits entered master meanwhile: 53 on the dashed stretch, then `25e9e46`".
**Say:** the merge `027d3e9` of Smiltė and Tomas has two parents, hers and his; the squash merge has one.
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
| `atlas/athena` | “The ATLAS Experiment's main offline software repository” | 3009 forks |

</div>

<div class="note-text mt-sm">A change to an experiment's software goes through a merge request: its checks, then a review. gitlab.cern.ch/lhcb/Moore/-/merge_requests</div>

<!--
**Say:** inside one shared repository the same review works: push a branch, open a request from it into the main branch. Both projects are public on CERN's GitLab.
**If asked:** GitLab does not give a total above 10 000 merge requests, so ATLAS's count is its forks.
(~2 min)
-->

---
hideInToc: true
---

# A Wrong Unit in Someone Else's **README**

<QuickCheck>
<template #task>

The README of a public package gives a wrong unit; you may not push there.

</template>
<template #answer>

Fork, branch, commit, push to the fork, pull request.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
layout: section
hideInToc: true
---

# Questions a History **Answers**

A history keeps every committed line, wanted or not.

<!--
(~0.5 min)
-->

---
hideInToc: true
---

# Who Changed Line 7 of the Raw **Table**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact">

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

<div class="card card-primary pad-compact table-compact">

| | |
|--|--|
| Which line | 7, June |
| Who | Tomas |
| When | 5 October 2027, 11:30 |
| Why | “As in my download of NOAA's file” |

</div>

</div>

<div class="note-text mt-sm">NOAA's file reads <code>426.91</code> for June 2024: <code>git revert 2bf681e</code>, and the mean is 424.60 ppm again.</div>

<!--
**Do:** point back at the two copies of the table: the history now says which one is whose, when and why.
**Say:** `-- data/raw` keeps the commits that changed files there: four, where a raw table should have one. The history says who, when and why; which value is right, only the source says.
(~3 min)
-->

---
hideInToc: true
---

# A Key Committed and Deleted Is Still in the **History**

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

<div class="note-text mt-sm">A pushed <strong>secret</strong> (a key, a password) is public: revoke it. GitHub: more than 39 million secrets leaked in 2024.</div>

<!--
**Say:** deleting the file removed nothing: the property that answered the question of line 7 is the one that keeps the key.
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

<div class="note-text mt-sm"><code>.gitignore</code> lists what Git does not offer to add: keys, files a script makes, files of the operating system.</div>

<!--
**Say:** it works only for files never committed: a file already in the history stays there.
(~2 min)
-->

---
hideInToc: true
---

# Who Changed One Line of ROOT, and **When**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ git blame -L 55,55 core/base/inc/TTimeStamp.h
cc20cb7f84 (Robert Hatcher 2026-12-15 04:12:27 -0600 55)    Long64_t fSec; …
```

</div>

<div class="card card-primary pad-compact table-compact mt-sm">

| | |
|--|--|
| Which line | 55 of `core/base/inc/TTimeStamp.h` |
| Who | Robert Hatcher |
| When | written 11–14 December 2026; in `master` since 15 December |
| Why | a 32-bit count of seconds ends on 19 January 2038 |
| Who read it first | the reviewer of pull request #24588; 3869 tests, 0 failed |
| Searched | 99 890 commits, counted on 21 December 2026 |

</div>

<!--
**Say:** the question of the start, answered by one command and the page of one pull request; a folder of copies answers none of the rows.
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
| History | say where `add`, `commit` and `push` put a change, and read a diff and a log |
| Undoing | take back an edit (`restore`) or a commit (`revert`), and check what an agent changed before committing |
| Together | share a repository, settle a conflict, and propose a change by fork and pull request |
| Answers | find who changed a line, when and why, and keep keys out of a repository |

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

# The Year 2038: Where a 32-Bit Count of Seconds **Ends**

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

<div class="note-text mt-sm">The first of 8 patterns is 0, so the largest is 7; of 32 bits one is the sign. Counted from 1 January 1970, 00:00 UTC, the last second is 19 January 2038, 03:14:07. One second later: −2 147 483 648 s, 13 December 1901, 20:45:52 UTC.</div>

---
hideInToc: true
---

# Find the Commit That Broke a Result by **Halving**

<div class="grid-2 gap-md mt-sm">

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

<CommitGraph stage="alone" src="p5_practice_repo" class="fig-fill mt-sm" />

<!--
**Do:** "commit" three times (`f89c96f`, `2e63716`, `ad42fb5`), then "revert": `007e2ba`, drawn as a new dot with an arrow back to the commit it undoes. The name `main` moves to the new dot each time. Under the dots the text of `git log --oneline` grows by one line each press, five at the end.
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

# Choose the Undo by How Far the Change **Got**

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
| `CONFLICT (content)` | both changed the same line | write the line, `git add`, `git commit` |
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

# A Folder Is a **List**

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

# A Commit Is a Short **Text**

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
  :options="['The commit is on the laptop; git push sends it', 'GitHub is slow to show commits', 'The commit failed', 'The file was not saved']"
  :correct="0"
  explanation="A commit is stored in the laptop's repository. Only git push sends it to GitHub."
/>

---
hideInToc: true
---

<MCQ
  question="A diff of a table of twelve rows shows one line with `-` and one with `+`. What changed?"
  :options="['One row', 'Two rows', 'One row removed, one row added at the end', 'Nothing: the lines cancel']"
  :correct="0"
  explanation="A changed line is shown as one line removed and one line added: one row changed."
/>

---
hideInToc: true
---

<MCQ
  question="`git push` answers `! [rejected] main -> main (fetch first)`. What now?"
  :options="['git pull, settle a conflict if there is one, then git push', 'Delete the repository and clone it again', 'git push again until it works', 'git revert the last commit']"
  :correct="0"
  explanation="GitHub has a commit this copy lacks. Pull it, merge, then push on top."
/>

---
hideInToc: true
---

<MCQ
  question="An agent asked to update the README leaves `git status --short` with ` M README.md`, ` M data/raw/co2_2024.csv` and `?? data/raw/co2_2024_clean.csv`. Before committing:"
  :options="['Restore data/raw, move or remove the new file, until git status --short -- data/raw prints nothing', 'Commit everything: the agent checked it', 'Commit README.md and the new file only', 'Run the script: if it prints a mean, the table is fine']"
  :correct="0"
  explanation="A raw table changes only when its source changes. git restore data/raw brings it back; git clean -n lists the new file."
/>

---
hideInToc: true
---

<MCQ
  question="A key was committed and pushed, then deleted in the next commit. Is it gone?"
  :options="['No: every clone holds the commit that added it; revoke the key', 'Yes: the file is deleted', 'Yes, after git push', 'Only if the repository is private']"
  :correct="0"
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
