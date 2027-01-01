---
layout: cover
title: "The Command Line"
aims: [tool-agnosticism, automation, reproducibility]
---

<!--
**Before the lecture:** the terminal open in `nasa-log` with the files of slide 9; `rebuild.sh` in the home folder; the 24 slips of slide 33, shuffled.
**If late:** skip in this order: slide 53, slide 35, the "UTC" button of slide 40, the `-v GET` button of slide 30 (about 4 min).
**Say:** one file of 205 million bytes, and a dozen small programs that read it.
(~0.5 min)
-->

---
layout: quote
hideInToc: true
---

# We should have some ways of coupling programs like garden hose—screw in another segment when it becomes necessary to massage data in another **way**.

M. D. McIlroy, a memo at Bell Labs, 11 October 1964

<!--
**Say:** a pipe hands one program's output to the next. Pipes appeared in Unix, Bell Labs' operating system, in 1972, at McIlroy's urging; the sign `|` for them came soon after. Today a dozen programs are joined that way.
(~1 min)
-->

---
hideInToc: true
---

# The Data: the Web Server Log of NASA Kennedy Space Center, July **1995**

<DataCard id="nasa-ksc-jul95" deck="p3" />

<!--
**Say:** last week ended with processes and files: a running program is a process, a file is bytes under a path. Today one program, the shell, starts the others, and they read this file.
**Say:** a web server is the program that sends a site's pages; its log keeps one line for each request. A byte is eight bits, here one character of text.
**If asked:** the archive asks for traffic patterns only, so nothing today is counted per host.
(~2 min)
-->

---
hideInToc: true
---

# Requests from 09:00 to 10:00, on 13 July and on Other **Weekdays**

<div class="card card-primary pad-balanced mt-lg">

| 09:00–10:00 on the server's clock | Requests |
|--|--|
| Thursday, 13 July 1995 | 14 926 |
| The other 19 weekdays of 1–28 July, on average | 3860 |

</div>

<FormulaSteps class="mt-lg" steps="
  \frac{14\,926}{3860}
  = 3.9
" />

<!--
**Say:** the web server of a space centre, on a Thursday morning: 3.9 times the requests of the same hour on the other weekdays of the file, where it has 2275 to 5406.
**Ask:** what could have happened that morning? And was any other hour of the month busier still? Take two or three answers, write them on the board, leave them open.
**Say:** the file is too long to read by eye. Today's programs count it.
(~1.5 min)
-->

---
hideInToc: true
---

# One Line of the Log, Field by **Field**

```text
199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] "GET /history/apollo/ HTTP/1.0" 200 6245
```

<div class="card card-primary pad-compact table-compact mt-md">

| Field | Meaning |
|--|--|
| host | the computer that asked |
| two `-` | not recorded |
| time | day/month/year:hour:minute:second, and the zone |
| request | what was asked for |
| status, bytes | `200`: sent; the size of the reply |

</div>

<!--
**Say:** spaces separate the fields, but the request holds spaces too; the quotes keep it together for a reader, not for every program. `GET` asks for a page; `HTTP/1.0` is the version of the rules a browser and a server follow.
**Say:** other statuses: 404 is no such page.
**If asked:** 304 means not changed since the browser's copy.
(~2 min)
-->

---
hideInToc: true
---

# Eight Steps to the Count of 13 July, **09:00**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | Steps | |
|--|--|--|
| The Shell | 1, 2 | find the file, and read one line (done) |
| One Filter at a Time | 3, 4, 5 | count the lines, check the copy, count one hour |
| A Tally by Key | 6, 7 | count every hour, and read the clock |
| Repeatable | 8 | make the count again with one command |

</div>

<!--
**Say:** eight steps: 1 name the file and its path; 2 read one line, field by field (done); 3 count the lines and read both ends; 4 check the copy against its source; 5 count that hour alone; 6 count every hour and take the largest; 7 read the clock the times are written on; 8 write one command that makes the count again. Each is one or two small programs.
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# The **Shell**

Step 1: find the file. A typed line starts a program.

<!--
(~1 min)
-->

---
hideInToc: true
---

# Terminal, Shell and **Program**

<div class="grid-3 gap-md mt-lg">

<div class="card card-primary pad-balanced">

## **Terminal**

The window.

</div>

<div class="card card-primary pad-balanced">

## **Shell**

Reads a line and runs it: zsh, bash.

</div>

<div class="card card-primary pad-balanced">

## **Program**

A file the computer runs: `head`, `wc`.

</div>

</div>

<!--
**Say:** the terminal is only the window; the shell inside it does the work: it reads a line, runs what it names and waits for the next. macOS: zsh, in the app Terminal or in VS Code. Windows: Git Bash, bash and the Unix programs, installed with Git, a program that keeps the history of files. Almost every line of today is the same in both.
**If asked:** Windows PowerShell is another family of shell, with other commands.
(~2 min)
-->

---
hideInToc: true
---

# Read the **Prompt**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## 🍎 **macOS · zsh**

```text
you@MacBook-Air nasa-log % ls
README.md  data  jul95.sha256  results
```

</div>

<div class="card card-primary pad-compact">

## 🪟 **Windows · Git Bash**

```text
you@LAPTOP MINGW64 ~/nasa-log
$ ls
README.md  data/  jul95.sha256  results/
```

</div>

</div>

<div class="note-text mt-md">The prompt shows the working directory. On the slides a typed line starts with <code>$</code>.</div>

<!--
**Ask:** read the two prompts aloud, part by part: user and computer, the folder, `%` or `$`. (`you`; `MacBook-Air` or `LAPTOP`; `nasa-log`; `%` in zsh, `$` in Git Bash.)
**Say:** Git Bash marks folders with `/` in `ls`; `~` is the home folder.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# What the Shell Does with a **Line**

<ShellLine src="p3_shell" class="fig-fill mt-sm" />

<!--
**Do:** opening: `wc -l data/raw/jul95.log` at step 1.
**Do:** "next step": 3 words.
**Do:** "next step": nothing replaced.
**Do:** "next step": the program `/usr/bin/wc`.
**Do:** "next step": it prints `1891714 data/raw/jul95.log`.
**Do:** "next step": `$?` 0 and the prompt.
**Do:** line `echo data/raw/*`, "all steps": the `*` becomes 2 words.
**Do:** line `wc -l nasa log.txt`, "all steps": 4 words, `$?` 1.
**Do:** line `hed -n 1 …`, "all steps": no program, `$?` 127.
**Ask:** on line 1, before each step: how many words, and what reaches the program? (3 words; `wc` gets `-l` and `data/raw/jul95.log`.)
**Say:** `wc -l` counts the lines of a file, `echo` prints the words it is given. Every typed line takes these six steps. `*` stands for any name in the folder; `$?` is the number a program ends with, 0 for success. `echo` and `cd` are done by the shell itself, with no program file. Quotes keep a space inside one word; the shell takes them off.
**If asked:** the folders searched in step 4 are the list `PATH`, `echo $PATH`. macOS's `wc` words its messages differently and pads the count.
(~5 min)
-->

---
hideInToc: true
class: fill
---

# The Shell Starts Each Program as a **Process**

<div class="note-text">The shell waits while <code>wc</code> runs, then gets its output and a number.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p03_process.svg">

<!--
**Say:** a program on the disk is a file; running, it is a process with its own memory. The shell is one, and each command is one more, for as long as it runs. A line of text ends in one byte, `0a` (the number 10); `wc -l` counts those bytes: 1 891 714.
**If asked:** `ps` lists them.
(~2 min)
-->

---
hideInToc: true
---

# The Parts of a **Command**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ head -n 1 data/raw/jul95.log
```

<v-click>

```text
199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] "GET /history/apollo/ HTTP/1.0" 200 6245
```

</v-click>

</div>

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **Program**

The first word: `head`.

</div>

<div class="card card-primary pad-compact">

## **Option**

How to work: `-n 1`.

</div>

<div class="card card-primary pad-compact">

## **Argument**

What to work on: the path.

</div>

</div>

<!--
**Ask:** what will it print, before the click? (The first line of the log.)
**Say:** options come before the arguments. `-n` and `-N` are different options: case counts. Nobody knows them all: `head --help` in Git Bash and `man head` on macOS list them.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Absolute and Relative **Paths**

<div class="note-text">An absolute path starts at <code>/</code>, a relative one at the working directory. <code>..</code> is the folder above.</div>

<PathWalk src="p3_paths" :files="['nasa-log/README.md', 'nasa-log/jul95.sha256', 'nasa-log/data/raw/jul95.log.gz', 'nasa-log/data/raw/jul95.log', 'nasa-log/results/']" start="nasa-log" class="fig-fill mt-sm" />

<!--
**Do:** opening: `pwd` prints `/Users/you/nasa-log`.
**Do:** type `data/row`, Enter: `cd: no such file or directory: data/row`; the marker stays.
**Do:** press `cd data/raw`: `/Users/you/nasa-log/data/raw`.
**Do:** type `../../results`, Enter: `/Users/you/nasa-log/results`, the empty folder.
**Ask:** before each Enter or press, what will `pwd` print? (The same folder after the typo, then `…/data/raw`, then `…/results`.)
**Say:** `pwd` prints the working directory, `cd` changes it; `~` is the home folder. A relative path is the same on every laptop; an absolute one names one user on one computer. `jul95.log.gz` is the file as the archive sends it, packed (made smaller by the program gzip).
**If asked:** Git Bash writes the disk C: as `/c/`: the home folder is `/c/Users/you`.
(~3 min)
-->

---
hideInToc: true
class: live
---

# Move **Around**: `pwd`, `ls`, `cd`

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ pwd
/Users/you/nasa-log
$ ls
README.md  data  jul95.sha256  results
```
```text
$ cd data/raw
$ pwd
/Users/you/nasa-log/data/raw
$ ls
jul95.log  jul95.log.gz
```
```text
$ cd ../..
$ pwd
/Users/you/nasa-log
```
````

</div>

<!--
**Prepared:** the terminal open in `nasa-log`.
**Live:** the three steps, typed; leave the terminal in `nasa-log`.
**Say:** `ls` lists the folder, `cd` changes to another one.
**Ask:** after `cd ../..`, where is the shell? (Back in `/Users/you/nasa-log`.)
(~3 min)
-->

---
hideInToc: true
---

# Read an Error **Message**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## 🍎 **macOS · zsh**

```text
% hed -n 1 data/raw/jul95.log
zsh: command not found: hed
% head -n 1 data/raw/jul96.log
head: data/raw/jul96.log: No such
file or directory
```

</div>

<div class="card card-primary pad-compact">

## 🪟 **Windows · Git Bash**

```text
$ hed -n 1 data/raw/jul95.log
bash: hed: command not found
$ head -n 1 data/raw/jul96.log
head: cannot open 'data/raw/jul96.log'
for reading: No such file or directory
```

</div>

</div>

<div class="note-text mt-md">The word before the first colon names who reports: the shell or the program.</div>

<!--
**Ask:** what went wrong on each line? Let the room read first. (A misspelt program; a file that does not exist.)
**Say:** the shell found no program `hed`; `head` found no file `jul96.log`. A space splits `nasa log.txt` into two names, as the shell demo showed. Step 1 of the eight: the file is `data/raw/jul95.log`.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# One **Filter** at a Time

Steps 3–5: read the file's ends, check the copy, count one hour.

<!--
(~1 min)
-->

---
hideInToc: true
---

# Read the Two Ends of a **File**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ head -n 1 data/raw/jul95.log
199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] "GET /history/apollo/ HTTP/1.0" 200 6245
```
```text
$ tail -n 1 data/raw/jul95.log
alyssa.p
```
```text
$ tail -n 2 data/raw/jul95.log
tornado.umd.edu - - [28/Jul/1995:13:32:25 -0400] "GET /shuttle/missions/sts-74/sts-74-patch-small.gif HTTP/1.0" 200 5494
alyssa.p
```
````

</div>

<div class="note-text mt-md">The description says 1–31 July, but the file stops mid-line on 28 July.</div>

<!--
**Ask:** before the second step: what will the last line of a log of July be? (One of 31 July; it is `alyssa.p`, of 28 July.)
**Say:** the last whole line is 28 July, 13:32:25. The two ends show how far the file goes; a gap in the middle would not show. zsh marks the missing line end after `alyssa.p` with an inverted `%`.
(~2 min)
-->

---
hideInToc: true
---

# Count the Lines and **Bytes**: `wc`

<div class="note-text">Line 1 is 86 characters and a line end, 87 bytes.</div>

<div v-click="1" class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ wc -c data/raw/jul95.log
205242368 data/raw/jul95.log
```

<FormulaSteps steps="
  \frac{205\,242\,368}{87} = 2\,359\,108 \; \text{lines, if all were like line 1}
" />

</div>

<div v-click="2" class="card card-primary pad-compact mt-sm">

```text
$ wc -l data/raw/jul95.log
1891714 data/raw/jul95.log
```

<FormulaSteps at="3" steps="
  \frac{205\,242\,368 \; \text{bytes}}{1\,891\,714 \; \text{lines}}
  = 108.5 \; \text{bytes a line}
" />

</div>

<!--
**Say:** the line end is the byte `0A`.
**Ask:** how many lines, before the second click? Before the third: how many bytes a line, more than 87 or fewer? (1 891 714; more, 108.5.)
**Say:** fewer lines than predicted, so a line is longer than line 1 on average: 108.5 bytes.
**If asked:** macOS pads the number with spaces.
(~3 min)
-->

---
hideInToc: true
---

# Output and Errors Are Two **Streams**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact">

## 🪟 **Windows · Git Bash**

```text
$ head -n 1 data/raw/jul95.log > results/first.txt
$ wc -c results/first.txt
87 results/first.txt
$ head -n 1 data/raw/jul96.log > results/none.txt
head: cannot open 'data/raw/jul96.log' for reading:
No such file or directory
$ wc -c results/none.txt
0 results/none.txt
```

</div>

<img class="fig" src="/figures/viz_p03_streams.svg">

</div>

<div class="note-text mt-md"><code>&gt;</code> writes standard output into a file. Standard error stays on the screen.</div>

<!--
**Say:** standard output is what a program prints; standard error, its messages. `>` empties the file first, then writes. The error went to the screen and the file stayed empty. The third way, in, is standard input. In zsh on macOS the commands and the sizes are the same; only the wording of the message differs, as on slide 15.
**If asked:** `2>` leads standard error into a file; `>>` adds at the end.
(~2 min)
-->

---
hideInToc: true
---

# Standard Input: `<` and the **Pipe**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ wc -l data/raw/jul95.log
1891714 data/raw/jul95.log
```
```text
$ wc -l data/raw/jul95.log
1891714 data/raw/jul95.log
$ wc -l < data/raw/jul95.log
1891714
```
```text
$ wc -l data/raw/jul95.log
1891714 data/raw/jul95.log
$ wc -l < data/raw/jul95.log
1891714
$ cat data/raw/jul95.log | wc -l
1891714
```
````

</div>

<img class="fig mt-sm" src="/figures/viz_p03_pipe.svg">

<div class="note-text mt-sm"><code>A | B</code> sends A's standard output to B's standard input. A filter reads lines and passes lines on.</div>

<!--
**Ask:** before the second step: why does the name disappear? (`wc` reads standard input and is never given a name.)
**Say:** `cat` prints a file, and the pipe hands its output to `wc`. Both programs run at once. A filter reads lines and passes on some of them, changed or not.
(~2.5 min)
-->

---
hideInToc: true
---

# The Last Twelve Bytes of the **File**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ tail -c 12 data/raw/jul95.log | xxd
00000000: 3439 340a 616c 7973 7361 2e70            494.alyssa.p
```

</div>

<div class="note-text mt-md"><code>0a</code> ends a line. The 8 bytes after the last one are the broken last line.</div>

<!--
**Say:** `xxd` shows each byte as two hexadecimal digits (0 to 9, then a to f for 10 to 15) and its characters on the right. `wc -l` counts the `0a` bytes, so it misses the broken last line. Step 3 of the eight: 1 891 714 whole lines, each one request, and a broken last line, from 1 July to 28 July.
**Ask:** was this copy cut on the way here, or does the archive's file end like this? (The archive's file ends like this; slide 27 shows the sizes agree.)
**If asked:** 205 242 368 is 50 108 blocks of 4096 bytes: the file seems to have been cut at the end of a block.
(~1.5 min)
-->

---
hideInToc: true
---

# A Checksum by Hand: Add the **Bytes**

<div class="card card-primary pad-compact table-compact mt-sm">

| Character | `2` | `0` | `0` | `␣` | `6` | `2` | `4` | `5` |
|--|--|--|--|--|--|--|--|--|
| Number | 50 | 48 | 48 | 32 | 54 | 50 | 52 | 53 |

</div>

<FormulaSteps class="mt-md" steps="
  50 + 48 + 48 + 32 + 54 + 50 + 52 + 53
  = 387
" />

<div class="note-text mt-md">A checksum is a short number computed from every byte. Equal bytes give an equal checksum.</div>

<!--
**Say:** was the copy cut on the way? One short number for each copy answers that.
**Say:** the last two fields of line 1, `200 6245`; in hexadecimal the bytes are `32 30 30 20 36 32 34 35`. Two copies of 205 million bytes cannot be compared by eye; two short numbers can. The simplest such number is the sum.
**Ask:** the sum for `404`? 52 + 48 + 52 = 152.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Remainder of the Sum Fits in One **Byte**

<img class="fig fig-fill mt-md" src="/figures/viz_p03_remainder_387.svg">

<FormulaSteps steps="
  387 = 1 \times 256 + 131
  \text{sum of the bytes mod } 256 = 131
" />

<div class="note-text mt-md">One byte holds 0 to 255. <code>mod 256</code> keeps what is left after every whole 256.</div>

<!--
**Say:** 8 bits: 2⁸ = 256 values. The remainder is what is left when every whole 256 is taken out. The sum grows with the text; the remainder always fits one byte.
**Ask:** the remainder of 152? 152: no whole 256 fits.
(~2 min)
-->

---
hideInToc: true
---

# The Checksum of Line 1, by **Hand**

```text
199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] "GET /history/apollo/ HTTP/1.0" 200 6245↵
```

<div class="grid-2 gap-md mt-md">

<img class="fig" src="/figures/viz_p03_remainder_5330.svg">

<FormulaSteps steps="
  \text{sum of the 87 bytes} = 5330
  5330 = 20 \times 256 + 210
  \text{sum of the bytes mod } 256 = 210
" />

</div>

<!--
**Say:** 86 characters and the line end, 87 bytes. The line end is a byte of the line and is added with the others. The checksum of a line is this last byte of its sum: 210, `d2` in hexadecimal.
(~2 min)
-->

---
hideInToc: true
---

# The Checksum of the Whole File: **SHA-256**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ shasum -a 256 data/raw/jul95.log
96551161b5bdcaacbc3c17fa108191c478fb35dfe87895c16e34a8f6552bf29a  data/raw/jul95.log
```

</div>

<FormulaSteps class="mt-md" steps="
  64 \; \text{digits} \times 4 \; \text{bits}
  = 256 \; \text{bits}
" />

<div class="note-text mt-md">One hexadecimal digit is 4 bits. The 64 digits come from all 205 242 368 bytes.</div>

<!--
**Say:** SHA-256 is a standard checksum of 256 bits: the same 64 digits on every computer that holds these bytes.
**If asked:** the plain sum of all the bytes mod 256 is 7.
**If asked:** two different files get the same 256 bits by chance once in 2²⁵⁶, about 10⁷⁷.
(~1.5 min)
-->

---
hideInToc: true
class: demo
---

# The Byte Sum and SHA-256 after a **Swap**

<div class="note-text">The 87 bytes of line 1 sum to 5330, kept as 210, beside their SHA-256.</div>

<TextBytes mode="sum" src="p3_line1" digest="sha256" checksum-label="sum of the bytes mod 256" class="fig-fill mt-sm" />

<!--
**Do:** opening: line 1, 210, SHA-256 `fbd3fe67…8b053600`.
**Do:** "6245 → 6246": 211; 61 of the 64 SHA-256 digits changed.
**Do:** reset, then "6245 → 6254": 210 again; 63 of 64 digits changed.
**Ask:** before the third press, two digits swapped: does the sum change? And the SHA-256? (The sum stays 210; 63 of the 64 digits change.) Then: which other changes would the sum miss? (Any that keeps the sum: a swap, +1 here and −1 there.)
**Say:** one byte has 256 values, so one changed file in 256 gets the old sum by chance. SHA-256 mixes in the order: a digit keeps its value by chance, one time in 16, and about half of the 256 bits change (128 and 139 here).
**If asked:** if each digit and bit is a separate draw, 60 ± 2 of the 64 digits and 128 ± 8 of the 256 bits should change: 61, 63, 128 and 139 are what chance gives.
(~3.5 min)
-->

---
hideInToc: true
---

# Check Against the **Source**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ gzip -tv data/raw/jul95.log.gz
data/raw/jul95.log.gz:	 OK
$ shasum -a 256 -c jul95.sha256
data/raw/jul95.log.gz: OK
```

</div>

<div class="card card-primary pad-compact table-compact mt-md">

| | From the source | Here |
|--|--|--|
| Packed | 20.7 MB | 20 676 672 bytes |
| Unpacked | 205.2 MB | 205 242 368 bytes |
| Requests, July and August | 3 461 612 | 1 891 714 + 1 569 898 |

</div>

<!--
**Say:** a `.gz` carries a checksum written by the program that packed it, in 1995; `gzip -t` computes it again. It agrees, and so do the sizes: the copy is whole, and the file ends in the middle of a line at the archive too. The archive publishes sizes and a count, no SHA-256, so `jul95.sha256` keeps ours from the day of the download. Step 4 of the eight.
**If asked:** a checksum sent together with a forged file proves nothing; it must come another way. August's count is `wc -l` on the August file, run beforehand.
**If asked:** the checksum in the `.gz` has 32 bits: a random error would pass it about once in 2³² = 4.3 billion.
(~2 min)
-->

---
hideInToc: true
---

# Count the Lines of One **Hour**: `grep`

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ grep '13/Jul/1995:09' data/raw/jul95.log | head -n 1
163.205.16.100 - - [13/Jul/1995:09:00:00 -0400] "GET /images/USA-logosmall.gif ...
$ grep -c '13/Jul/1995:09' data/raw/jul95.log
14926
```

</div>

<div class="note-text mt-md"><code>grep</code> passes on the lines that hold the text; <code>-c</code> counts them.</div>

<!--
**Say:** step 5 of the eight: 14 926, as stated. This count does not show whether another hour had more. The pattern is in single quotes, so the shell hands it over unchanged.
(~2 min)
-->

---
hideInToc: true
---

# The Machine's Answer beside the Count by **Hand**

<MachineCheck
  asked="Which hour had the most requests? Give me one command for the terminal. (Lines 1 and 2 of the log in the question.)"
  tool="Claude, told to answer as a chat assistant that runs Python; .gz given; five new sessions"
  date="21 December 2026"
  ran="yes, in all five"
  hand="13/Jul/1995:09, one hour of one day, as written: 14 926, with grep -c"
  machine="13 July, 09:00–10:00: 14 926, in all five"
/>

<!--
**Say:** this is a machine check: the question as a student types it, put to the AI model Claude, with two lines of the log and the packed file, in five new sessions, four of one model and one of a smaller. All five ran code and gave the same hour as the hand count. `grep -c` counted the one hour it was told; the machine compared every hour.
**Ask:** what must be counted by hand to say that no other hour had more? (Every other hour.)
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Four Patterns on Twelve Lines of the **Log**

<div class="note-text">A pattern is text. It matches wherever that text stands on the line.</div>

<GrepLines src="p3_grep" class="fig-fill mt-sm" />

<!--
**Skip if late:** the button `-v GET`.
**Ask:** before each press: how many of the twelve lines will light? Take a number, then press. (2, then 1, then 3.)
**Do:** `404`: 2 of 12 lines lit; `16045`.
**Do:** `" 404 `: 1 of 12; `10845`.
**Do:** `-v GET`: 3 of 12; `4069`.
**If asked:** the lit lines: `404` lights 51 (status 404) and 281 (status 200, size 4045); `" 404 ` only 51; `-v GET` lights 1079 (a `HEAD` request), 1 421 675 (no method, status 400) and 1 891 715 (the broken last line `alyssa.p`).
**Say:** each request is cut in the middle to fit the row; host, time, status and size are whole. On the whole file the three counts are 16 045, 10 845 and 4069.
**If asked:** the button not pressed, `13/Jul/1995:09`: 3 of 12, `14926` on the file. Two of the twelve paths, `launch-small.gif` and `liftoff.html`, hint at the answer to the opening question; if a student reads them out, write it on the board as a guess.
(~3 min)
-->

---
hideInToc: true
---

# The Hours That `13/Jul/1995:1` **Matches**

<QuickCheck>
<template #task>

`grep -c '13/Jul/1995:1'` prints `68153`. Which hours does it count?

</template>
<template #answer>

Ten hours, 10:00 to 19:59: each starts with `1`.

</template>
</QuickCheck>

<!--
**Say:** a pattern is text, so `:1` is the start of `:10` and of `:19`. 01:00 is written `:01` and does not match.
**If asked:** the ten hours are 10 214 + 9748 + 8533 + 7327 + 7478 + 7298 + 7150 + 3585 + 4551 + 2269 = 68 153.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# A **Tally** by Key

Steps 6–7: count every hour and read the clock. Then keep lines by a field.

<!--
(~1 min)
-->

---
hideInToc: true
class: room
---

# Three Rows of the Room Count 24 Slips by **Hour**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **1. Fold: `cut`**

Fold so only the hour shows.

</div>

<div class="card card-primary pad-compact">

## **2. Pile: `sort`**

One pile, smallest hour on top.

</div>

<div class="card card-primary pad-compact">

## **3. Count: `uniq -c`**

Count equal hours aloud.

</div>

</div>

<div v-click class="card card-primary pad-compact table-compact mt-md">

| 08 | 09 | 10 |
|--|--|--|
| 8 | 9 | 7 |

</div>

<!--
**Props:** the 24 printed slips, shuffled (lecture page, "Props for slide 33").
**Do:** hand the 24 shuffled slips to row 1, three to a student (about 1 min); row 1 folds and passes back (2 min); row 2 makes the pile (1.5 min); row 3 counts aloud, the counts go on the board (1 min).
**Ask:** before the count: which hour will win? (09, with 9 slips.)
**Say:** each row did one small thing and needed nothing but what the row before passed back (1.5 min with the click).
(~7 min)
-->

---
hideInToc: true
---

# A Tally: One Row per Key, with Its **Count**

<div class="grid-side gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

| Key | Lines |
|--|--|
| 08 | 8 |
| 09 | 9 |
| 10 | 7 |

</div>

<FormulaSteps steps="
  8 + 9 + 7
  = 24 \; \text{slips read}
" />

</div>

<div class="note-text mt-md">A key is what a line is counted by. A tally lists each key once, with its count.</div>

<!--
**Say:** the counts add up to the slips read. That sum is the check of a tally.
(~1 min)
-->

---
hideInToc: true
---

# `LC_ALL=C`: `sort` by the Number of Each **Byte**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact">

## **Linux, set to US English**

```text
$ printf 'b\nA\na\nB\n' | sort
a
A
b
B
```

</div>

<div v-click="2" class="card card-primary pad-compact">

## **The same, set to `C`**

```text
$ export LC_ALL=C
$ printf 'b\nA\na\nB\n' | sort
A
B
a
b
```

</div>

</div>

<div v-click="1" class="note-text mt-md">With <code>C</code>, <code>sort</code> orders the bytes by their numbers, from <code>A</code> 65 to <code>b</code> 98.</div>

<!--
**Skip if late:** type `export LC_ALL=C` and go on.
**Do:** type `export LC_ALL=C` in the terminal now: it holds until the window is closed.
**Say:** row 2 of the room put the smallest hour on top; `sort` needs a rule for what comes first.
**Say:** `LC_ALL` names the language whose order `sort` follows; `C` means no language.
**Ask:** with the numbers on the screen, before the second click: the four letters sorted by their numbers, in which order? (`A B a b`.)
**Say:** `printf` prints the text, `\n` is a line end. A dictionary puts `a` beside `A`; the numbers put every capital letter first. The same command on two computers can give two orders; with `C` it gives one. In the log's list of pages `/images/ksclogosmall.gif` comes before `/images/KSC-logosmall.gif` in US English and after it in `C`.
**If asked:** both orders were recorded on Linux. The tally of the hours is the same in both; `C` makes it about three times faster. 8 lines of the log hold bytes above 127; under `C` they too are sorted by their numbers.
(~1.5 min)
-->

---
hideInToc: true
class: live
---

# Requests per Hour of the Day, One Stage at a **Time**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ cut -d' ' -f4 data/raw/jul95.log | head -n 2
[01/Jul/1995:00:00:01
[01/Jul/1995:00:00:06
```
```text
$ cut -d' ' -f4 data/raw/jul95.log | cut -d: -f2 | head -n 2
00
00
```
```text
$ cut -d' ' -f4 data/raw/jul95.log | cut -d: -f2 | sort | tail -n 2
23
alyssa.p
```
```text
$ cut -d' ' -f4 data/raw/jul95.log | cut -d: -f2 | sort | uniq -c
  62450 00
  53066 01
...
  69362 23
      1 alyssa.p
```
```text
$ cut -d' ' -f4 data/raw/jul95.log | cut -d: -f2 | sort | uniq -c | sort -n | tail -n 3
 121200 15
 122085 12
 122479 14
```
````

</div>

<img class="fig mt-sm" src="/figures/viz_p03_time_ruler_hour.svg">

<div class="note-text mt-sm"><code>sort -n</code> orders the lines by the number each starts with.</div>

<!--
**Prepared:** the terminal in `nasa-log`, with `export LC_ALL=C` from slide 35.
**Live:** `↑` and one stage more each time.
**Say:** `-d' '` cuts at each space, `-f4` keeps field 4; `-d:` cuts at colons, `-f2` keeps field 2.
**Do:** on the figure, count the colons to field 2.
**Ask:** before the fourth step: how many rows? (25: 24 hours and `alyssa.p`.)
**Say:** the sort put the odd line at the end, where `tail` shows it. Over the month the busiest hour of the day is 14:00–15:00, 122 479 requests over the 27 days that reach 14:00: not yet one hour of one day. A plain `sort` compares text, character by character: as text, `99981` comes after `999424`.
**If asked:** `cut -d: -f2` on the whole line gives 29 rows: 40 lines, from 4 hosts, have a colon in the host name. A plain `sort` gives the same three lines here, because `uniq -c` pads its counts to one width.
(~4.5 min)
-->

---
hideInToc: true
class: demo
---

# Lines In and Out of Each **Stage**

<div class="note-text">1 891 715 lines enter <code>uniq -c</code> and 25 leave.</div>

<PipeStages src="p3_pipe" keyname="hour_of_day" stage="uniq -c" class="fig-fill mt-sm" />

<!--
**Do:** opening, no press: read under the boxes 1 891 715 lines out of `cut`, 25 out of `uniq -c`, 1 out of `tail -n 1`.
**Do:** the stage `sort`: `00` in, `00` out.
**Ask:** before "without sort": 25 rows again, fewer or more? (More, 663.)
**Do:** "without sort": 663 rows.
**Do:** "with sort": 25 rows again.
**If asked:** the file holds 1 891 714 requests and a broken last line of 8 bytes; the last row is `122479 14`; without `sort` the first row is `3565 00` and the last after `sort -n` is `14926 09`.
**Say:** only one stage makes the file small; the others change each line or the order. `uniq -c` counts equal lines that are neighbours, and the log is in time order: every hour of every day is a run of its own, 662 of them and the broken last line.
(~3 min)
-->

---
hideInToc: true
---

# The Counts Add Up to the Lines **Read**

<FormulaSteps class="mt-md" steps="
  62\,450 + 53\,066 + \text{…} + 69\,362
  = 1\,891\,714 \; \text{requests}
  1\,891\,714 + 1 \; \text{broken last line} = 1\,891\,715 \; \text{lines read}
" />

<div class="card card-primary pad-compact mt-md">

## 💻 **zsh · Git Bash**

```text
$ cut -d' ' -f4 data/raw/jul95.log | wc -l
1891715
```

</div>

<div class="note-text mt-md">Every line read is in exactly one row.</div>

<!--
**Say:** `cut` ended the broken last line with a `0A` of its own, so the pipe carries one line more than `wc -l` found in the file: 1 891 714 requests, 1 891 715 lines read.
(~2 min)
-->

---
hideInToc: true
---

# Count by Day and **Hour**: `cut -c2-15`

<img class="fig mt-sm" src="/figures/viz_p03_time_ruler_day_hour.svg">

<div class="grid-main gap-md mt-sm">

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

````md magic-move {at:3}
```text
$ ... | cut -c2-15 | sort | uniq -c | wc -l
```
```text
$ ... | cut -c2-15 | sort | uniq -c | wc -l
663
```
```text
$ ... | cut -c2-15 | sort | uniq -c | wc -l
663
$ ... | uniq -c | sort -n | tail -n 3
  10214 13/Jul/1995:10
  11567 13/Jul/1995:08
  14926 13/Jul/1995:09
```
````

</div>

<FormulaSteps at="1" steps="
  \text{rows} = \text{hours} + 1
  = 27 \times 24 + 14 + 1
  = 663
" />

</div>

<div v-click="4" class="note-text mt-sm">No hour of the 662 has more than 14 926, the count that <code>grep -c</code> gave.</div>

<!--
**Say:** `...` is `cut -d' ' -f4 data/raw/jul95.log`.
**Say:** one stage changed: `-c2-15` keeps characters 2 to 15, the day and the hour.
**Ask:** how many rows will it print? The file runs from 1 July 00:00 to 28 July 13:32. (The 1 is the row of the broken last line. Clicks 1 and 2: 27 whole days and 14 hours are 662 hours, so 663 rows.)
**Ask:** before the last click: will 13 July 09:00 be the largest row? (Yes, and the two next are its neighbours.)
**Say:** step 6 of the eight. The command gives the 663 that was worked out, so every hour has a row; two ways of counting give 14 926. A mean hour has 2858.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# The Clock of the Log: `-0400` and **UTC**

<div class="note-text"><code>-0400</code> is 4 hours behind UTC, so line 1 was written at 04:00:01 UTC.</div>

<PipeStages src="p3_pipe" keyname="day_hour" stage="$key" zone-switch zone-stage="+4 h" class="fig-fill mt-sm" />

<!--
**Skip if late:** the "UTC" button; read the caption only.
**Do:** opening, as written: 663 rows, the last `14926 13/Jul/1995:09`.
**Do:** "UTC": a box "+4 h" appears; 662 rows, the last `14926 13/Jul/1995:13`.
**Do:** "day": 28 rows, `137071 13`.
**Do:** "as written": 29 rows, `134203 13`.
**Ask:** before "UTC": the busiest hour on the UTC clock, and its count? (13 July 13:00 UTC, 14 926 again.)
**Say:** step 7 of the eight. UTC is the clock all zones are counted from. The "+4 h" box is a step written for this demo, not one of today's commands; the broken last line, with no time, does not pass it. The hour of the day: 14 as written, 18 in UTC, 122 479 requests in both.
(~3 min)
-->

---
hideInToc: true
---

# A Request at 21:30 on 12 **July**

<QuickCheck>
<template #task>

Which day is `[12/Jul/1995:21:30:00 -0400]` in UTC?

</template>
<template #answer>

13 July, 01:30 UTC.

</template>
</QuickCheck>

<!--
**Say:** counted per day, 13 July has 134 203 requests as written and 137 071 in UTC.
(~1 min)
-->

---
hideInToc: true
---

# `awk`: the Fields of a Line, Counted from Both **Ends**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ head -n 1 data/raw/jul95.log | awk '{print $1}'        # field 1
199.72.81.55
```
```text
$ head -n 1 data/raw/jul95.log | awk '{print NF}'        # number of fields
10
```
```text
$ head -n 1 data/raw/jul95.log | awk '{print $NF}'       # last field
6245
```
```text
$ head -n 1 data/raw/jul95.log | awk '{print $(NF-1)}'   # the one before it
200
```
```text
$ head -n 1421675 data/raw/jul95.log | tail -n 1 | awk '{print $(NF-1)}'
400
$ head -n 1421675 data/raw/jul95.log | tail -n 1 | cut -d' ' -f9   # a blank line

```
````

</div>

<img class="fig mt-sm" src="/figures/viz_p03_awk_fields.svg">

<div class="note-text mt-sm"><code>awk</code> splits every line at its spaces and does what stands between <code>{ }</code>.</div>

<!--
**Say:** the machine's command uses `awk`, a program that works on the fields of a line.
**Ask:** before each click, read the answer off the figure: `NF`? `$NF`? `$(NF-1)`? (10, `6245`, `200`.)
**Say:** `NF` is a number, 10; `$NF` is then `$10`, the text of field 10; `$(NF-1)` is `$9`. Last click, line 1 421 675: the request has no `GET` and no `HTTP/1.0`, so the status is field 7 and field 9 does not exist. Counted from the end, it is `$(NF-1)` on both.
**If asked:** a request has 8 to 56 fields, because a path may hold spaces.
(~3 min)
-->

---
hideInToc: true
---

# The Machine's Line, Stage by **Stage**

```text
$ awk '{print substr($4,2,14)}' NASA_access_log_Jul95 | sort | uniq -c | sort -rn | head -1
  14926 13/Jul/1995:09
```

<div class="card card-primary pad-compact table-compact mt-md">

| The machine | What it does | By hand |
|--|--|--|
| `awk '{print substr($4,2,14)}'` | 14 characters of field 4, from the 2nd | `cut -d' ' -f4`, `cut -c2-15` |
| `sort`, `uniq -c` | the tally | `sort`, `uniq -c` |
| `sort -rn` | by the count, the largest first | `sort -n` |
| `head -1` | the first line | `tail -n 1` |

</div>

<!--
**Say:** the line of one of the five answers. `$4` is `[01/Jul/1995:00:00:01`; `substr` takes a piece of a text: from character 2, 14 characters. `-r` turns the order round. On line 1 both give `01/Jul/1995:00`.
**Ask:** characters 2 to 15 are how many? (14.)
(~1.5 min)
-->

---
hideInToc: true
---

# The Check: Rows, Lines Read, the **Clock**

<MachineCheck part="check"
  verify="663 rows, or 662 without the broken last line; grep -c gives 14 926"
  validate="which hour was asked, and on which clock">

| Check | By hand | The machine's lines, in 5 sessions |
|--|--|--|
| Rows | 663 | 663 in 2, 662 in 3 |
| Counts added | 1 891 715 | 1 891 715 in 2, 1 891 714 in 3 |
| `grep -c` | 14 926 | 14 926 |
| The clock | `-0400`, as written | as written; `-0400` named in 4 of 5 |

</MachineCheck>

<!--
**Say:** the five sessions of the machine-check slide. All five gave 13 July 09:00 first and also named the hour of the day. Three of the five lines pick the time out with `grep -o`, which prints nothing for the broken last line: 662 rows, one line fewer, and no message. The largest row is the same. Two sessions said every line has a time, and `tail -n 1` shows one that has none. The question did not say which hour, on which clock, or what to do with the broken last line. At CERN every selection, the rule for which data are kept, is written in the analysis note, the document that describes an analysis.
**Ask:** which question did the line answer, the hour of the day or one hour of the month? (One hour of the month, 13 July 09:00.)
(~3 min)
-->

---
hideInToc: true
---

# Keep Lines by a **Field**: `awk`

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ awk '$(NF-1) == 404' data/raw/jul95.log | wc -l
10845
$ grep -c '" 404 ' data/raw/jul95.log
10845
```
```text
$ awk '$(NF-1) == 404' data/raw/jul95.log | wc -l
10845
$ grep -c '" 404 ' data/raw/jul95.log
10845
$ awk '$NF == "-"' data/raw/jul95.log | wc -l
19726
```
````

</div>

<div class="card card-primary pad-compact table-compact mt-md">

| Test | Keeps the lines |
|--|--|
| `$(NF-1) == 404` | whose status is 404 |
| `$NF == "-"` | whose size is `-`: not known |

</div>

<div class="note-text mt-md"><code>==</code> tests whether two values are equal. A test with no <code>{ }</code> passes the whole line on.</div>

<!--
**Say:** a second question to the same log: how many requests have no reply size, and which are they? `awk` runs the test on every line and passes on the lines for which it holds. Two ways of counting the status 404 agree: 10 845. Text in a test stands in double quotes, a number without.
(~1.5 min)
-->

---
hideInToc: true
---

# The Share of Requests with No **Size**

<FormulaSteps class="mt-md" steps="
  \text{share} = \frac{\text{part}}{\text{whole}}
  = \frac{\text{requests with no size}}{\text{requests}}
  \frac{2}{11} = 0.18
  \frac{19\,726}{1\,891\,714} = 0.0104
  = 1.04\%
" />

<div class="note-text mt-md">In the twelve lines of the pattern demo, 2 of 11 requests have no size.</div>

<!--
**Say:** share = part ÷ whole, written with the bar; 2 of 11: the twelve lines of the demo hold 11 requests, 2 of them with no size. On the whole file, 19 726 of 1 891 714.
**If asked:** 0.18 is no estimate of 0.0104: the twelve lines were picked by hand to show the patterns, not drawn at random.
(~1 min)
-->

---
hideInToc: true
---

# Requests with a Size and with No Size Add Up to All **Requests**

<div class="card card-primary pad-compact mt-md">

## 💻 **zsh · Git Bash**

```text
$ awk '$NF != "-"' data/raw/jul95.log | wc -l
1871989    # the broken last line is one of them
```

</div>

<FormulaSteps class="mt-md" steps="
  1\,871\,989 - 1 = 1\,871\,988 \; \text{with a size}
  19\,726 + 1\,871\,988
  = 1\,891\,714
" />

<div class="note-text mt-md"><code>!=</code> tests whether two values differ.</div>

<!--
**Say:** `awk` prints 1 871 989 lines: its last field is not `-` on the broken last line either, so 1 871 988 requests have a size. With a size and with no size together are the requests; the broken last line is in neither.
(~1 min)
-->

---
hideInToc: true
---

# Which Requests Have No **Size**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ awk '$NF == "-" {print $(NF-1)}' data/raw/jul95.log | sort | uniq -c | sort -n
      5 400
     14 501
     54 403
     83 200
   8726 302
  10844 404
```

</div>

<div v-click class="note-text mt-md">404 and 302 make up 99.2% of the 19 726 with no size.</div>

<!--
**Ask:** before the tally: which status will have the most? (404, 10 844.)
**Say:** a test and a print together: for the lines that pass, print the status. The six counts add up to 19 726. 19 570 of them are 404 or 302: the page asked for was not sent.
(~1 min)
-->

---
hideInToc: true
---

# Requests with No Size and All Requests, by **Status**

<div class="card card-primary pad-compact table-compact mt-md">

| Status | No size | All requests |
|--|--|--|
| 400, 501, 403 | 73 | 73 |
| 200 sent | 83 | 1 701 534 |
| 302 sent elsewhere | 8726 | 46 573 |
| 404 no such page | 10 844 | 10 845 |
| 304 not changed, 500 server error | 0 | 132 689 |

</div>

<!--
**Say:** 400 is a bad request, 403 forbidden, 501 a method the server does not know. The unknown sizes are not spread evenly: leaving them out leaves out nearly every 404 and a fifth of the 302s, and only 83 of the 1.7 million pages sent.
**If asked:** two means from one column: with `-` as 0, a request averages 20 456 bytes; a reply with a size, 20 671. The sum is 38 695 973 491 bytes; the `awk` line that adds it is in For the Curious. The 132 627 replies 304 are written with size 0, not `-`; over the replies 200 with a size the mean is 22 741.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# **Repeatable**

Step 8: make the count again with one command.

<!--
(~1 min)
-->

---
hideInToc: true
class: live
---

# `rebuild.sh`, Line by **Line**

<div class="card card-primary pad-compact mt-sm">

## **`rebuild.sh`**

````md magic-move
```bash
#!/usr/bin/env bash
export LC_ALL=C
```
```bash
#!/usr/bin/env bash
export LC_ALL=C
mkdir -p data/raw results
```
```bash
#!/usr/bin/env bash
export LC_ALL=C
mkdir -p data/raw results
curl -fsS -o data/raw/jul95.log.gz https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz
```
```bash
#!/usr/bin/env bash
export LC_ALL=C
mkdir -p data/raw results
curl -fsS -o data/raw/jul95.log.gz https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz
shasum -a 256 -c jul95.sha256
```
```bash
#!/usr/bin/env bash
export LC_ALL=C
mkdir -p data/raw results
curl -fsS -o data/raw/jul95.log.gz https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz
shasum -a 256 -c jul95.sha256
gzip -dc data/raw/jul95.log.gz > data/raw/jul95.log
```
```bash
#!/usr/bin/env bash
export LC_ALL=C
mkdir -p data/raw results
curl -fsS -o data/raw/jul95.log.gz https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz
shasum -a 256 -c jul95.sha256
gzip -dc data/raw/jul95.log.gz > data/raw/jul95.log
cut -d' ' -f4 data/raw/jul95.log | cut -c2-15 | sort | uniq -c |
  sort -n > results/per_hour.txt
tail -n 1 results/per_hour.txt
```
````

</div>

<div class="note-text mt-sm">A script is a file of commands. <code>bash rebuild.sh</code> runs them from the top.</div>

<!--
**Prepared:** `rebuild.sh` in the home folder, with `set -e` as its second line.
**Live:** copy the prepared `rebuild.sh` into the folder (`cp ~/rebuild.sh .`), open it in the editor and step through the six clicks; do not type it.
**Say:** line 1 names the program that runs the file. `mkdir` makes the folders, `curl` fetches the file from its address, `gzip -dc` unpacks it; the last lines are the tally by day and hour. The `shasum` line compares the file that came with the checksum kept from the first download, before anything is counted. A line that ends in `|` goes on in the next one. Step 8 of the eight.
**If asked:** `mkdir -p` does not complain when the folder is there; `curl -f` fails on an error page, `-sS` prints only errors, `-o` names the file; `gzip -dc` unpacks to standard output.
**If asked:** `chmod +x rebuild.sh` lets it run as `./rebuild.sh`.
**If asked:** line 2 in the editor, `set -e`, is not on the slide yet: it stops the script at the first program that fails.
(~2.5 min)
-->

---
hideInToc: true
---

# `rebuild.sh` in a Folder with No Data and No **Results**

<div class="card card-primary pad-compact mt-md">

## 💻 **zsh · Git Bash**

```text
$ rm -r data results
$ bash rebuild.sh
```

<v-click>

```text
data/raw/jul95.log.gz: OK
  14926 13/Jul/1995:09
```

</v-click>

</div>

<!--
**Do:** run the two lines in the terminal, still open from the script.
**Ask:** before the click: the folder is empty, so what will the last line print? (`14926 13/Jul/1995:09`.)
**Say:** from the address to the number, with nothing left from before. `rm -r` deletes the two folders and all files in them, with no question and no way back: read the line before Enter. Here the script makes both folders and the count again; `first.txt` and `none.txt` of slide 19 are gone for good.
**If asked:** with no network, show this slide as it is: `curl` needs the archive, 20.7 MB.
(~1 min)
-->

---
hideInToc: true
---

# The Checksum of the Result after a Second **Run**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ shasum -a 256 results/per_hour.txt
11f0a718…22a00b1e  results/per_hour.txt
$ bash rebuild.sh | tail -n 1
  14926 13/Jul/1995:09
```
```text
$ shasum -a 256 results/per_hour.txt
11f0a718…22a00b1e  results/per_hour.txt
$ bash rebuild.sh | tail -n 1
  14926 13/Jul/1995:09
$ shasum -a 256 results/per_hour.txt
11f0a718…22a00b1e  results/per_hour.txt
```
````

</div>

<div v-click="1" class="note-text mt-md">The digits match, so the second run wrote the same 15 242 bytes.</div>

<!--
**Skip if late:** this slide.
**Ask:** before the click: the checksum of the new file, the same digits? (Yes, `11f0a718…22a00b1e`.)
**Say:** two runs from the address give the same number and the same file: one line of the tally changed would give other digits.
**If asked:** macOS pads the counts of `uniq -c` with fewer spaces, so across systems compare the line, not the checksum.
(~1 min)
-->

---
hideInToc: true
---

# Exit **Status**: `$?`

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ grep -c '13/Jul/1995:09' data/raw/jul95.log
14926
$ echo $?
0
```

</div>

<div class="note-text mt-md">A program ends with a number, its exit status. 0 means success; <code>grep</code> gives 1 when nothing matched.</div>

<!--
**Say:** `rebuild.sh` printed a number. Whether each of its lines worked is a second answer, which every program gives when it ends.
**Say:** `$?` holds the last exit status. Each program says what its numbers mean. The program hands this number to the shell when it ends. Every program of today ended with such a number: 0, 1 and 127 stood in the shell demo.
(~1 min)
-->

---
hideInToc: true
---

# The Exit Status of a Count of **0**

<QuickCheck>
<template #task>

`grep -c '31/Jul/1995'` prints `0`. What is its exit status?

</template>
<template #answer>

1, because `grep` found no line of 31 July.

</template>
</QuickCheck>

<!--
**Say:** `grep` ends with 0 when a line matched, 1 when none did, 2 on an error such as a missing file. Under `set -e`, which stops a script at the first program that fails, a count of 0 stops it.
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Each Line of `rebuild.sh` and Its Exit **Status**

<div class="note-text"><code>set -e</code> stops the script at the first line that fails. A pipe counts by its last program.</div>

<ScriptRun src="p3_script" class="fig-fill mt-sm" />

<!--
**Do:** opening: the folder holds July's file from an earlier run.
**Do:** Jul96, `set -e` off, "run": `14926 13/Jul/1995:09`, `$?` 0.
**Do:** `set -e` on, "run": stops at `curl`, `$?` 22.
**Do:** Aug95, the `shasum` line off, "run": `6321 31/Aug/1995:11`, `$?` 0.
**Do:** the `shasum` line on, "run": FAILED, `$?` 1.
**Ask:** before each run: what will the last line print, and `$?`? (As in the four Do lines.)
**Say:** run 1: the count came from the old file, a result this run did not make. Run 3: every program succeeds and the number is August's, in a file named `jul95`. `set -e` stops at a program that failed; `shasum -c` fails when the file is whole but not the one meant.
**If asked:** `set -e` does not see a failure in the middle of a pipe, such as the tally's `cut`; `set -o pipefail` makes it that of the last stage that failed.
(~5 min)
-->

---
hideInToc: true
---

# A Script without `set -e` on August's **File**

<QuickCheck>
<template #task>

`Aug95`, the `shasum` line on, no `set -e`. What is printed last, and `$?`?

</template>
<template #answer>

`6321 31/Aug/1995:11` and 0.

</template>
</QuickCheck>

<!--
**Say:** `shasum` fails, and without `set -e` the script runs on. Both lines are needed: the checksum line finds the wrong file, `set -e` stops there.
(~1 min)
-->

---
hideInToc: true
class: cern
---

# A Batch Job at CERN Is a Shell **Script**

<div class="card card-primary pad-compact table-compact mt-md">

| Line of the submit file | In this lecture |
|--|--|
| `executable = hello_world.sh` | a script |
| `output = output/hello.$(ClusterId).$(ProcId).out` | standard output into a file |
| `error = error/hello.$(ClusterId).$(ProcId).err` | standard error into another |

</div>

<div class="note-text mt-md">A batch system runs each job, a script, with nobody watching.</div>

<!--
**Say:** source: batchdocs.web.cern.ch/local/quick.html. `$(ClusterId)` and `$(ProcId)` are the numbers of the job, filled in by the batch system, not by the shell. A batch system is a queue that runs the jobs on many computers as they become free. Jobs are sent from lxplus.cern.ch, CERN's login computers, at a shell prompt. Thousands of computers run such scripts; the exit status and the two streams are what comes back.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Requests per Hour, 1–28 July **1995**

<div class="note-text">One step or one bar for each row of the tally.</div>

<TallyChart src="p3_pipe" keyname="day_hour" class="fig-fill mt-sm" />

<!--
**Do:** opening: row 298, `13/Jul/1995:09`, 14 926.
**Do:** "smallest": `18/Jul/1995:04`, 316.
**Do:** "day": 29 rows, `13`, 134 203.
**Do:** "hour of the day": 25 rows, `14`, 122 479.
**Do:** "lift-off", last: the hours again, row 298, with a mark at 13 July, 09:41:55.
**Say:** back to the log: the tally that `rebuild.sh` writes, drawn.
**Ask:** before "hour of the day": which bar will be the tallest? (The hour 14, 122 479.)
**Say:** the same 1 891 715 lines, the requests and the broken last line, counted by three keys; the counts add up to it each time. Day and night; the Saturdays and Sundays of 8–9, 15–16 and 22–23 July are the six lowest whole days, 35 267 to 47 854 requests; one Thursday morning is 5.2 times a mean hour.
**Ask:** before "lift-off": the requests rise from 07:00 and fall after 10:00. Back to the board: what happened that morning? (Space Shuttle Discovery lifted off from Kennedy Space Center, 09:41:55 by NASA's page.)
**Say:** against the mean of the same hour on the other 19 weekdays: 2.8 times at 07:00, 3.5 at 08:00, 3.9 at 09:00, 2.4 at 10:00. People came before the lift-off too. The log shows when they came, not why; the time of the launch comes from NASA.
**If asked:** 14 926 is 5.2 times the mean hour of 2858; 663 rows, counts added 1 891 715; the shaded bars are the weekends. 1 and 2 July, also a Saturday and a Sunday, have 64 714 and 60 265, more than some weekdays; the log does not say why. 28 July is low because the file ends at 13:32.
(~3 min)
-->

---
hideInToc: true
---

# The Count of 13 July, 09:00, Rebuilt by One **Command**

<div class="card card-primary pad-compact mt-md">

| 13 July 1995, 09:00–10:00 | |
|--|--|
| Requests | 14 926 of 1 891 714 |
| Among the hours of the file | the largest of 662 |
| On the UTC clock | 13:00–14:00 |
| Same hour, other weekdays | 3860, so 3.9 times |
| Lift-off of Space Shuttle Discovery | 09:41:55 (NASA) |
| Made again by | `rebuild.sh` with `set -e`, `$?` 0 |

</div>

<!--
**Say:** the opening number, with what was added to it: that no other hour has more, on which clock it is, what else happened in that hour, and one command that fetches, checks and counts the log again. Arithmetic over a column is easier in a programming language.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Shell | run a command and name a file by its path |
| Filter | read the ends, count lines and bytes, check a checksum |
| Tally | count by a key, check that the counts add up, keep lines by a field |
| Repeatable | write a script that stops at a failure, and read its exit status |

</div>

<!--
(~1 min)
-->

---
layout: section
hideInToc: true
---

# For the **Curious**

Second examples, for after the lecture.

---
hideInToc: true
---

# A Pattern with **Signs**: Lines That End in ` -`

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ grep -c ' -$' data/raw/jul95.log
19726
```

</div>

<div class="card card-primary pad-compact table-compact mt-md">

| `.` | `^` | `$` | `*` |
|--|--|--|--|
| any one character | the start of the line | the end of the line | the sign before it, any number of times |

</div>

---
hideInToc: true
---

# The **Sum** of a Column: `awk` Counts `-` as 0

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ awk '{s += $NF} END {print s}' data/raw/jul95.log
38695973491
```

</div>

<div class="card card-primary pad-compact table-compact mt-md">

| | Bytes |
|--|--|
| Sent in all | 38 695 973 491 |
| ÷ 1 891 714 requests | 20 456 |
| ÷ 1 871 988 requests with a size | 20 671 |

</div>

<div class="note-text mt-md"><code>s += $NF</code> adds the last field to <code>s</code> on every line; <code>END</code> runs once, after the last line. Text that is no number is added as 0.</div>

---
hideInToc: true
---

# The Tally in One **Pass**: `awk` with a Table of Counts

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ awk '{n[substr($4, 2, 14)]++} END {for (k in n) print n[k], k}' data/raw/jul95.log | sort -n | tail -n 1
14926 13/Jul/1995:09
```

</div>

<div class="note-text mt-md"><code>n[key]++</code> adds 1 to the count of that key. No <code>sort</code> before the count: the table holds every key at once.</div>

---
hideInToc: true
---

# The Last Eight **Bytes** of the `.gz`

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ tail -c 8 data/raw/jul95.log.gz | xxd
00000000: d8c0 5666 00c0 3b0c                      ..Vf..;.
```

</div>

<div class="card card-primary pad-compact table-compact mt-md">

| Bytes | Lowest first | Read |
|--|--|--|
| `d8 c0 56 66` | `66 56 c0 d8` | the CRC-32 checksum, `6656c0d8` |
| `00 c0 3b 0c` | `0c 3b c0 00` | 205 242 368, the unpacked size |

</div>

---
hideInToc: true
---

# The File Is 50 108 Whole **Blocks** of 4096 Bytes

<FormulaSteps class="mt-md" steps="
  205\,242\,368 = 50\,108 \times 4096
" />

<div class="note-text mt-md">A copy cut at the end of a block would stop inside a line, as this file does. Other causes are possible.</div>

---
hideInToc: true
---

# The Busiest **Minutes** of 13 July

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ cut -d' ' -f4 data/raw/jul95.log | cut -c2-18 | sort | uniq -c | sort -n | tail -n 3
    337 13/Jul/1995:09:13
    342 13/Jul/1995:09:34
    405 13/Jul/1995:09:49
```

</div>

<div class="note-text mt-md">Lift-off at 09:41:55.</div>

---
hideInToc: true
---

# A Tally by **Status**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ awk '{print $(NF-1)}' data/raw/jul95.log | sort | uniq -c | sort -n
      1 alyssa.p
      5 400
     14 501
     54 403
     62 500
  10845 404
  46573 302
 132627 304
1701534 200
```

</div>

<div class="note-text mt-md">The broken last line is the smallest row.</div>

---
hideInToc: true
---

# The Largest **Reply**: `sort` and `sort -n`

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ awk '{print $NF}' data/raw/jul95.log | sort | tail -n 3
999424
99981
alyssa.p
$ awk '{print $NF}' data/raw/jul95.log | sort -n | tail -n 1
6823936
```

</div>

<div class="note-text mt-md">

As text, `99981` comes after `999424`: the fourth character decides, 8 after 4. As a number, the largest reply is 6 823 936 bytes.

</div>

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
  question="`wc -l` prints 1891714 for the log; a program that reads lines finds 1891715. Why?"
  :options="['The last 8 bytes have no byte 0A', 'wc skips empty lines', 'wc leaves out the first line', 'The two programs round differently']"
  :correct="0"
  explanation="wc -l counts the bytes 0A. The file ends in 8 bytes, alyssa.p, with no 0A after them: a line reader still receives them as a line."
/>

---
hideInToc: true
---

<MCQ
  question="`cut -d' ' -f4 data/raw/jul95.log | cut -d: -f2 | uniq -c | wc -l` prints 663; with `sort` before `uniq -c` it prints 25. Why?"
  :options="['sort removes repeated lines', 'uniq -c counts runs of equal neighbouring lines', 'uniq needs numbers', 'wc -l counts keys']"
  :correct="1"
  explanation="The log is in time order, so each hour of each day is its own run: 662 runs and the broken last line. After sort, equal hours are neighbours: 24 rows and the broken last line."
/>

---
hideInToc: true
---

<MCQ
  question="`grep -c 404` prints 16045; status 404 stands on 10845 requests. Why?"
  :options="['grep counts every match twice', 'Some lines have two statuses', 'The text 404 also stands in sizes and paths', '-c counts characters']"
  :correct="2"
  explanation="A pattern matches wherever the text stands: in a size such as 4045 or in a path. The status with the quote and spaces around it, as in grep -c on that text, stands on 10845 lines."
/>

---
hideInToc: true
---

<MCQ
  question="A line is stamped `[13/Jul/1995:09:41:55 -0400]`. Its time in UTC?"
  :options="['13:41:55', '05:41:55', '09:41:55', '09:01:55']"
  :correct="0"
  explanation="-0400: the clock is 4 hours behind UTC, so UTC is the time as written + 4 h."
/>

---
hideInToc: true
---

<MCQ
  question="A script has no `set -e`. Its second line fails, its last line succeeds. Its exit status?"
  :options="['The status of line 2', '1', '0', '22']"
  :correct="2"
  explanation="Without set -e the script runs every line and reports the status of the last one: 0."
/>

---
hideInToc: true
---

<MCQ
  question="A checksum is the sum of all bytes mod 256. Which change does it miss?"
  :options="['One digit raised by 1', 'Two characters swapped', 'One character removed', 'A space added']"
  :correct="1"
  explanation="A sum does not depend on the order of the bytes: 6245 and 6254 give the same sum, 5330, and the same remainder, 210."
/>
