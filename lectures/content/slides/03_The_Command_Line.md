---
layout: cover
title: "The Command Line"
aims: [tool-agnosticism, automation, reproducibility]
---

<!--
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
**Say:** pipes appeared in Unix in 1972, at McIlroy's urging; the sign `|` for them came soon after. Today a dozen programs are joined that way.
(~1 min)
-->

---
hideInToc: true
---

# The Data: the Web Server Log of NASA Kennedy Space Center, July **1995**

<DataCard id="nasa-ksc-jul95" deck="p3" />

<!--
**Say:** a running program is a process, a file is bytes under a path. Today one program, the shell, starts the others, and they read this file.
**Do:** point at `-0400` and at the two `-` after the host.
**If asked:** the archive asks for traffic patterns only, so nothing today is counted per host.
(~3 min)
-->

---
hideInToc: true
---

# The Busiest Hour in the Log of July **1995**

<div class="card card-primary pad-balanced mt-lg">

## **14 926 requests**

13 July 1995, 09:00–10:00 on the server's clock: the most of the 662 hours in the file.

</div>

<div class="note-text mt-md">The hour as the file writes it: <code>13/Jul/1995:09</code>.</div>

<!--
**Ask:** which hour, on whose clock, and how many lines were read to find it? Take two answers, leave them open.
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

| Field | On line 1 | Meaning |
|--|--|--|
| host | `199.72.81.55` | the computer that asked |
| two fields | `- -` | not recorded |
| time | `[01/Jul/1995:00:00:01 -0400]` | `day/month/year:hour:minute:second` and the zone |
| request | `"GET /history/apollo/ HTTP/1.0"` | what was asked for |
| status | `200` | sent |
| bytes | `6245` | the size of the reply |

</div>

<!--
**Say:** spaces separate the fields, but the request holds spaces too; the quotes keep it together for a reader, not for every program.
**If asked:** 304 means not changed since the browser's copy, 404 no such page.
(~2 min)
-->

---
hideInToc: true
---

# Eight Steps to the Count of 13 July, **09:00**

<div class="card card-primary pad-compact table-compact mt-md">

| | |
|--|--|
| 1 | Name the file and its path |
| 2 | Read one line, field by field |
| 3 | Count the lines and read both ends |
| 4 | Check the copy against its source |
| 5 | Count that hour alone |
| 6 | Count every hour and take the largest |
| 7 | Read the clock the times are written on |
| 8 | Write one command that makes the count again |

</div>

<!--
**Say:** step 2 is done. Each of the others is one or two small programs; the four parts of today go through them in this order.
(~1.5 min)
-->

---
layout: section
hideInToc: true
---

# The **Shell**

A program that reads a typed line and starts other programs.

<!--
(~1 min)
-->

---
hideInToc: true
---

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **Terminal**

The window.

</div>

<div class="card card-primary pad-compact">

## **Shell**

Reads a line, runs what it names, waits for the next: zsh, bash.

</div>

<div class="card card-primary pad-compact">

## **Program**

A file the computer can run: `head`, `grep`, `wc`.

</div>

</div>

<div class="card card-primary pad-compact table-compact mt-md">

| System | Shell |
|--|--|
| macOS | zsh, in the app Terminal or in VS Code |
| Windows | Git Bash: bash and the Unix programs, installed with Git |

</div>

<!--
**Say:** the terminal is only the window; the shell inside it does the work. Almost every line of today is the same in both.
**If asked:** Windows PowerShell is another family of shell; the course does not use it.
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

<div class="note-text mt-md">The folder in the prompt is the working directory. On the slides a typed line starts with <code>$</code>.</div>

<!--
**Ask:** read the two prompts aloud, part by part: user and computer, the folder, `%` or `$`.
**Say:** Git Bash marks folders with `/` in `ls`; `~` is the home folder.
(~1.5 min)
-->

---
hideInToc: true
---

# What the Shell Does with a **Line**

```text
$ wc -l data/raw/jul95.log
```

<div class="card card-primary pad-compact table-compact mt-md">

| | The shell | On this line |
|--|--|--|
| 1 | waits for `Enter` | the whole line |
| 2 | splits it into words at the spaces | 3 words: `wc`, `-l`, the path |
| 3 | replaces `~` and `*` | nothing here |
| 4 | finds the program the first word names | the file `/usr/bin/wc` |
| 5 | starts it with the other words, shows its output | `1891714 data/raw/jul95.log` |
| 6 | keeps the number the program ends with, prints the prompt | `$` again |

</div>

<!--
**Say:** every typed line takes these six steps.
**If asked:** the list of folders searched in step 4 is called `PATH`; `cd` is done by the shell itself, not by a program.
(~2 min)
-->

---
hideInToc: true
class: fill
---

# The Shell Is a Process That Starts **Processes**

<div class="note-text">A line of text ends in one byte, <code>0A</code> (the number 10). <code>wc -l</code> counts those bytes: 1 891 714.</div>

<img class="fig fig-fill mt-sm" src="/figures/viz_p03_process.svg">

<!--
**Say:** a program on the disk is a file; running, it is a process with its own memory. The shell is one, and each command is one more, alive for as long as it runs.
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
**Ask:** what will it print, before the click?
**Say:** options come before the arguments. `-n` and `-N` are different options: case counts.
(~2 min)
-->

---
hideInToc: true
---

# The **Words** of `wc -l nasa log.txt`

<QuickCheck>
<template #task>

`wc -l nasa log.txt`: the number of files `wc` looks for.

</template>
<template #answer>

Two: `nasa` and `log.txt`. Quoted, `"nasa log.txt"` is one argument.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
class: demo
---

# Absolute and Relative **Paths**

<div class="note-text">Absolute: from the root <code>/</code>. Relative: from the working directory; <code>pwd</code> prints it. <code>..</code> the folder above, <code>~</code> the home folder.</div>

<PathWalk src="p3_paths" :files="['nasa-log/README.md', 'nasa-log/jul95.sha256', 'nasa-log/data/raw/jul95.log.gz', 'nasa-log/data/raw/jul95.log', 'nasa-log/results/']" start="nasa-log" class="fig-fill mt-sm" />

<!--
**Do:** opening: `pwd` prints `/Users/you/nasa-log`. Three steps. 1. Type `data/row` (or press the button that fills the field), Enter: it names `/Users/you/nasa-log/data/row`; the shell prints `cd: no such file or directory: data/row`, in the warning colour, and the marker stays. 2. Press `cd data/raw`: `pwd` prints `/Users/you/nasa-log/data/raw`. 3. Type `../../results`, Enter: `/Users/you/nasa-log/results`, the empty folder.
**Ask:** before each Enter or press, what will `pwd` print?
**Say:** a relative path is the same on every laptop; an absolute one names one user on one computer. `jul95.log.gz` is the file as the archive sends it, packed.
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
**Live:** the three steps, typed; leave the terminal in `nasa-log`.
**Ask:** after `cd ../..`, where is the shell?
(~3 min)
-->

---
hideInToc: true
---

# What the Shell **Replaces**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ echo ~
/Users/you
$ echo data/raw/*
data/raw/jul95.log data/raw/jul95.log.gz
```
```text
$ echo ~
/Users/you
$ echo data/raw/*
data/raw/jul95.log data/raw/jul95.log.gz
$ echo 'data/raw/*'
data/raw/*
```
````

</div>

<div class="note-text mt-md">The shell replaces <code>~</code> and <code>*</code> before the program starts. Inside quotes nothing is replaced and a space stays.</div>

<!--
**Say:** `echo` only prints its arguments, so it shows what the program receives. The quotes are taken off by the shell; a space inside them reaches the program.
(~2 min)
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
% head -n 1 nasa log.txt
head: nasa: No such file or directory
head: log.txt: No such file or
directory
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
$ head -n 1 nasa log.txt
head: cannot open 'nasa' for reading:
No such file or directory
head: cannot open 'log.txt' for
reading: No such file or directory
```

</div>

</div>

<div class="note-text mt-md">The word before the first colon names who reports: the shell found no program, or the program found no file.</div>

<!--
**Ask:** what went wrong on each line? Let the room read first.
**Say:** step 1 of the eight: the file is `data/raw/jul95.log`.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# One **Filter** at a Time

Each program reads lines and passes some of them on.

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

<div class="note-text mt-md">The description says 1–31 July. The file stops on 28 July at 13:32:25, in the middle of a line.</div>

<!--
**Ask:** before the second step: what will the last line of a log of July be?
**Say:** the ends tell how far a file goes. They do not tell what is missing in the middle. zsh marks the missing line end after `alyssa.p` with an inverted `%`.
(~2 min)
-->

---
hideInToc: true
---

# Count the Lines and **Bytes**: `wc`

<div class="note-text">Line 1: 86 characters and the byte <code>0A</code>, 87 bytes.</div>

<div v-click="1" class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ wc -c data/raw/jul95.log
205242368 data/raw/jul95.log
```

205 242 368 ÷ 87 = 2 359 108 lines, if every line were like line 1.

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
**Ask:** how many lines, before the second click? Before the third: how many bytes a line, more than 87 or fewer?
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

## 💻 **zsh · Git Bash**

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

<div class="note-text mt-md">Standard output: what a program prints; <code>&gt;</code> writes it into a file. Standard error: its messages, still on the screen.</div>

<!--
**Say:** `>` empties the file first, then writes. The error went to the screen and the file stayed empty. The third way, in, is standard input.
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

<div class="note-text mt-sm"><code>A | B</code>: the standard output of A is the standard input of B. A filter reads lines and passes on some of them.</div>

<!--
**Ask:** before the second step: why does the name disappear?
**Say:** `wc` never learns a name; it reads what arrives. Both programs run at once.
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

<div class="note-text mt-md">Two hexadecimal digits are one byte: <code>61</code> is <code>a</code>, <code>0a</code> the line end. After the last <code>0a</code>: 8 bytes <code>wc -l</code> does not count.</div>

<!--
**Say:** `xxd` shows each byte in hexadecimal and its characters on the right. Step 3 of the eight: 1 891 714 whole lines, each one request, and a piece, from 1 July to 28 July.
**Ask:** was this copy cut on the way here, or does the archive's file end like this?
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
| Hexadecimal | `32` | `30` | `30` | `20` | `36` | `32` | `34` | `35` |
| Number | 50 | 48 | 48 | 32 | 54 | 50 | 52 | 53 |

</div>

<FormulaSteps class="mt-md" steps="
  50 + 48 + 48 + 32 + 54 + 50 + 52 + 53
  = 387
" />

<div class="note-text mt-md">Checksum: a short number computed from every byte. Equal bytes give an equal checksum.</div>

<!--
**Say:** the last two fields of line 1, `200 6245`. Two copies of 205 million bytes cannot be compared by eye; two short numbers can. The simplest such number is the sum.
**Ask:** the sum for `404`? 52 + 48 + 52 = 152.
(~2 min)
-->

---
hideInToc: true
---

# The Sum, Kept in One Byte: the **Remainder**

<div class="grid-2 gap-md mt-md">

<img class="fig" src="/figures/viz_p03_remainder_387.svg">

<FormulaSteps steps="
  387 = 1 \times 256 + 131
  \text{sum of the bytes mod } 256 = 131
" />

</div>

<div class="note-text mt-md">8 bits: 2⁸ = 256 values, 0 to 255. <code>mod 256</code>: what is left after every whole 256 is taken out, the remainder.</div>

<!--
**Say:** the sum grows with the text; the remainder always fits one byte.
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

<div class="note-text mt-md">The last byte of the sum is what is left after every whole 256: 210, <code>d2</code> in hexadecimal.</div>

<!--
**Say:** 86 characters and the line end, 87 bytes. The line end is a byte of the line and is added with the others. The checksum of a line is this last byte of its sum.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# What a Sum of Bytes Misses: a **Swap**

<div class="note-text">A sum does not see the order of the bytes.</div>

<TextBytes mode="sum" src="p3_line1" checksum-label="sum of the bytes mod 256" class="fig-fill mt-sm" />

<!--
**Do:** three presses. "6245 → 6246": the sum goes from 5330 to 5331, the readout from 210 to 211. Reset. "6245 → 6254": 5330 and 210 again.
**Ask:** which other changes would the sum miss?
**Say:** one byte has 256 values, so one changed file in 256 gets the old checksum by chance. Real checksums are longer and mix the order in.
(~3 min)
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

<div class="note-text mt-md">One hexadecimal digit is 4 bits. The 64 digits come from all 205 242 368 bytes; one byte changed, or two swapped, gives other digits.</div>

<!--
**Say:** the same 64 digits on every computer that holds these bytes.
**If asked:** the plain sum of all the bytes mod 256 is 7.
(~2 min)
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
**If asked:** a checksum sent together with a forged file proves nothing; it must come another way.
(~2 min)
-->

---
hideInToc: true
---

# Count the Lines of One **Hour**: `grep`

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

```text
$ grep '13/Jul/1995:09' data/raw/jul95.log | head -n 2
163.205.16.100 - - [13/Jul/1995:09:00:00 -0400] "GET /images/USA-logosmall.gif HTTP/1.0" 200 234
bocagate.bocaraton.ibm.com - - [13/Jul/1995:09:00:00 -0400] "GET /shuttle/countdown/video/livevideo.jpeg HTTP/1.0" 200 47086
$ grep -c '13/Jul/1995:09' data/raw/jul95.log
14926
```

</div>

<div class="note-text mt-md"><code>grep</code> passes on the lines that hold the text; <code>-c</code> counts them. Whether another hour had more, this count cannot say.</div>

<!--
**Say:** step 5 of the eight: 14 926, as stated. The pattern is in single quotes, so the shell hands it over unchanged.
(~2 min)
-->

---
hideInToc: true
---

# The Machine's Answer beside the Count by **Hand**

<MachineCheck
  asked="Which hour had the most requests? Give me one command for the terminal. (Lines 1 and 2 of the log in the prompt.)"
  tool="Claude, told to answer as a chat assistant that runs Python; .gz given; five new sessions"
  date="21 December 2026"
  ran="yes, in all five"
  hand="13/Jul/1995:09, one hour of one day, as written: 14 926, with grep -c"
  machine="13 July, 09:00–10:00: 14 926, in all five"
/>

<!--
**Say:** the question as a student types it, with two lines of the log and the packed file, in five new sessions, four of one model and one of a smaller. All five ran code and gave the same hour as the hand count. `grep -c` counted the one hour it was told; the machine compared every hour.
**Ask:** what must be counted by hand to say that no other hour had more?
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
**Do:** three of the four buttons; the room counts the lit lines before the number is read. `404`: 2 of 12 lit, lines 51 (status 404) and 281 (status 200, size 4045); the command prints `16045`. `" 404 `: 1 of 12, line 51; `10845`. `-v GET`: 3 of 12, lines 1079 (a `HEAD` request), 1 421 675 (no method, status 400) and 1 891 715 (the piece `alyssa.p`); `4069`.
**Say:** each request is cut in the middle to fit the row; host, time, status and size are whole. On the whole file the three counts are 16 045, 10 845 and 4069.
**If asked:** the button not pressed, `13/Jul/1995:09`: 3 of 12, `14926` on the file.
(~3 min)
-->

---
hideInToc: true
---

# `grep -c 404` Counts 16 045 **Lines**

<QuickCheck>
<template #task>

`grep -c 404` prints 16 045; status 404 is on 10 845 requests. Name the other 5200.

</template>
<template #answer>

`404` in sizes and paths: `200 4045`.

</template>
</QuickCheck>

<!--
**Say:** `grep -c '" 404 '`, the status with its quote and spaces, prints 10 845.
(~1 min)
-->

---
layout: section
hideInToc: true
---

# A **Tally** by Key

A count for every hour shows which hour is the largest.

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

Each slip folded so only its hour shows.

</div>

<div class="card card-primary pad-compact">

## **2. Pile: `sort`**

The folded slips in one pile, smallest hour on top.

</div>

<div class="card card-primary pad-compact">

## **3. Count: `uniq -c`**

Each run of equal hours, counted aloud.

</div>

</div>

<div v-click class="card card-primary pad-compact table-compact mt-md">

| 08 | 09 | 10 |
|--|--|--|
| 8 | 9 | 7 |

</div>

<!--
**Do:** hand the 24 shuffled slips to row 1, three to a student (about 1 min); row 1 folds and passes back (2 min); row 2 makes the pile (1.5 min); row 3 counts aloud, the counts go on the board (1 min).
**Ask:** before the count: which hour will win?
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

<div class="note-text mt-md">Key: the part of a line that is counted by. Tally: each key once, with the number of lines that carry it.</div>

<!--
**Say:** the counts add up to the slips read. That sum is the check of a tally.
(~2 min)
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

<div v-click="1" class="card card-primary pad-compact table-compact mt-md">

| Character | `A` | `B` | `a` | `b` |
|--|--|--|--|--|
| Number of its byte | 65 | 66 | 97 | 98 |

</div>

<div class="note-text mt-md"><code>LC_ALL</code> names the language whose order <code>sort</code> follows; <code>C</code>: no language, the bytes by their numbers.</div>

<!--
**Do:** type `export LC_ALL=C` in the terminal now: it holds until the window is closed.
**Ask:** with the table on the screen, before the second click: the four letters sorted by their numbers, in which order?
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
**Live:** `↑` and one stage more each time.
**Do:** on the figure, count the colons to field 2.
**Ask:** before the fourth step: how many rows?
**Say:** the sort pushed the odd line to the end; a sorted column shows its ends first, and a wrong value usually sits at an end. Over the month the busiest hour of the day is 14:00–15:00, 122 479 requests in 28 days: not yet one hour of one day. A plain `sort` compares text, character by character: as text, `99981` comes after `999424`.
**If asked:** `cut -d: -f2` on the whole line gives 29 rows: 40 lines, from 4 hosts, have a colon in the host name. A plain `sort` gives the same three lines here, because `uniq -c` pads its counts to one width.
(~4.5 min)
-->

---
hideInToc: true
class: demo
---

# Lines In and Out of Each **Stage**

<div class="note-text">1 891 715 lines enter <code>uniq -c</code>. 25 leave; without <code>sort</code>, 663.</div>

<PipeStages src="p3_pipe" keyname="hour_of_day" stage="uniq -c" class="fig-fill mt-sm" />

<!--
**Do:** read the counts under the boxes left to right, with no press: 1 891 714 requests and a piece of 8 bytes in the file; 1 891 715 lines out of the file, of each `cut` and of `sort`; 25 out of `uniq -c`; 25 out of `sort -n`; 1 out of `tail -n 1`, `122479 14`. Then three presses: the stage `sort`, `00` in and `00` out; "without sort": 663 rows, the first `3565 00`, the last row after `sort -n` `14926 09`; "with sort" again, 25 rows.
**Ask:** a day has 24 hours and the tally has 25 rows: name the 25th. (`1 alyssa.p`: the piece has no space, and `cut` passes such a line on whole.)
**Say:** only one stage makes the file small; the others change each line or the order. `uniq -c` counts equal lines that are neighbours, and the log is in time order: every hour of every day is a run of its own, 662 of them and the piece.
(~3 min)
-->

---
hideInToc: true
---

# The Counts Add Up to the Lines **Read**

<FormulaSteps class="mt-md" steps="
  62\,450 + 53\,066 + \text{…} + 69\,362
  = 1\,891\,714 \; \text{requests}
  1\,891\,714 + 1 \; \text{piece} = 1\,891\,715 \; \text{lines read}
" />

<div class="card card-primary pad-compact mt-md">

## 💻 **zsh · Git Bash**

```text
$ cut -d' ' -f4 data/raw/jul95.log | wc -l
1891715
```

</div>

<div class="note-text mt-md">Every line read is in exactly one row: none dropped, none counted twice.</div>

<!--
**Say:** `cut` ended the piece with a `0A` of its own, so the pipe carries one line more than `wc -l` found in the file: 1 891 714 requests, 1 891 715 lines read.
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

```text
$ ... | cut -c2-15 | sort | uniq -c | wc -l
663
$ ... | uniq -c | sort -n | tail -n 3
  10214 13/Jul/1995:10
  11567 13/Jul/1995:08
  14926 13/Jul/1995:09
```

</div>

<FormulaSteps steps="
  27 \times 24 + 14
  = 662 \; \text{hours}
" />

</div>

<div class="note-text mt-sm">One stage changed: <code>-c2-15</code> keeps characters 2 to 15. 662 hours and the piece; the largest row equals <code>grep -c</code>: 14 926.</div>

<!--
**Ask:** how many rows, before the first command?
**Say:** 1 July 00:00 to 28 July 13:32: 27 whole days and 14 hours. Step 6 of the eight. Every hour has a row, so no hour is missing from the count; two ways of counting give 14 926. A mean hour has 2858.
(~3 min)
-->

---
hideInToc: true
class: demo
---

# The Clock of the Log: `-0400` and **UTC**

<div class="note-text"><code>-0400</code>: the server's clock is 4 hours behind UTC: 09:41:55 + 4 h = 13:41:55 UTC.</div>

<PipeStages src="p3_pipe" keyname="day_hour" stage="sort -n" zone-switch class="fig-fill mt-sm" />

<!--
**Do:** opening, as written: 663 rows, the last row after `sort -n` `14926 13/Jul/1995:09`. Three presses. "UTC": a dashed box "+4 h" appears, 1 891 714 lines leave it, 662 rows, the last row `14926 13/Jul/1995:13`: the key moved by 4 hours, the count stayed. "day": 28 rows, `137071 13`. "as written": 29 rows, `134203 13`.
**Say:** step 7 of the eight. UTC is the clock all zones are counted from. The "+4 h" box is a program, not a filter: adding 4 hours across midnight is arithmetic the filters do not do, and the piece, with no time, does not pass it. The hour of the day: 14 as written, 18 in UTC, 122 479 requests in both.
(~3 min)
-->

---
hideInToc: true
---

# A Request at 21:30 on 12 **July**

<QuickCheck>
<template #task>

`[12/Jul/1995:21:30:00 -0400]`: its day in UTC.

</template>
<template #answer>

13 July, 01:30. Counted per day, 13 July has 134 203 requests or 137 071, by the clock chosen.

</template>
</QuickCheck>

<!--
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
$ head -n 1 data/raw/jul95.log | awk '{print $1}'         # for each line, print field 1
199.72.81.55
```
```text
$ head -n 1 data/raw/jul95.log | awk '{print NF}'         # print the number of fields
10
```
```text
$ head -n 1 data/raw/jul95.log | awk '{print $NF}'        # print the last field
6245
```
```text
$ head -n 1 data/raw/jul95.log | awk '{print $(NF-1)}'    # print the field before the last
200
```
```text
$ head -n 1421675 data/raw/jul95.log | tail -n 1 | awk '{print $(NF-1)}'
400
$ head -n 1421675 data/raw/jul95.log | tail -n 1 | cut -d' ' -f9   # prints an empty line

```
````

</div>

<img class="fig mt-sm" src="/figures/viz_p03_awk_fields.svg">

<div class="note-text mt-sm"><code>awk</code> splits every line at its spaces and does what stands between <code>{ }</code>.</div>

<!--
**Ask:** before each click, read the answer off the figure: `NF`? `$NF`? `$(NF-1)`?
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

<div v-click class="card card-primary pad-compact mt-md">

```text
$ head -n 1 data/raw/jul95.log | awk '{print substr($4,2,14)}'
01/Jul/1995:00
$ head -n 1 data/raw/jul95.log | cut -d' ' -f4 | cut -c2-15
01/Jul/1995:00
```

</div>

<!--
**Say:** the line of one of the five answers. `$4` is `[01/Jul/1995:00:00:01`; `substr` takes a piece of a text: from character 2, 14 characters. `-r` turns the order round.
**Ask:** before the click: characters 2 to 15 are how many?
(~1.5 min)
-->

---
hideInToc: true
---

# The Check: Rows, Lines Read, the **Clock**

<MachineCheck part="check"
  verify="663 rows in the tally; the counts add up to 1 891 715 lines; grep -c gives 14 926 again"
  validate="which hour: one hour of the month, on the clock as written, or the hour of the day">

| Check | By hand | The machine's line |
|--|--|--|
| Rows of the tally | 663: 662 hours and the piece | 663: 662 hours and one empty key |
| Counts added | 1 891 715 lines read | 1 891 715 |
| A second count | `grep -c`: 14 926 | 14 926 |
| The clock | as written, `-0400` | as written; `-0400` named in 4 of 5 answers |

</MachineCheck>

<div class="note-text mt-sm">All five also named another reading, the hour of the day; four gave its count, 122 479 at 14:00.</div>

<!--
**Say:** two of the five answers said every line has a time; `tail -n 1` shows one that has none. The prompt did not say which hour was meant, on which clock, or what to do with a line that is no line. All five answered one hour of the month and named the other reading; the piece `alyssa.p` was named in two of five answers. `awk` finds no field 4 in the piece and prints an empty key, `cut` passes the piece on: one row in both. At CERN every selection is written in the analysis note: which lines were read, which were left out.
**Ask:** which question did the line answer, the hour of the day or one hour of the month?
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

<div class="note-text mt-md"><code>==</code>: is equal to. A test with no <code>{ }</code> after it passes the whole line on.</div>

<!--
**Say:** `awk` runs the test on every line and passes on the lines for which it holds. Two ways of counting the status 404 agree: 10 845. Text in a test stands in double quotes, a number without.
(~1.5 min)
-->

---
hideInToc: true
---

# The Share of Requests with an Unknown **Size**

<div class="grid-2 gap-sm mt-sm" style="grid-template-columns: minmax(0, 0.93fr) minmax(0, 1.07fr)">

<FormulaSteps steps="
  \text{share} = \frac{\text{part}}{\text{whole}}
  = \frac{\text{requests with no size}}{\text{requests}}
  \frac{2}{11} = 0.18
  \frac{19\,726}{1\,891\,714} = 0.0104
  = 1.04\%
" />

<div>

<div class="card card-primary pad-compact">

## 💻 **zsh · Git Bash**

```text
$ awk '$NF != "-"' data/raw/jul95.log | wc -l
1871989    # the piece is one of them
```

</div>

<FormulaSteps class="mt-sm" steps="
  19\,726 + 1\,871\,988
  = 1\,891\,714
" />

</div>

</div>

<div class="note-text mt-sm"><code>!=</code>: is not equal to. The requests kept and the requests dropped add up to all of them.</div>

<!--
**Say:** share = part ÷ whole, written with the bar; 2 of 11 is the twelve lines of the demo. Kept and dropped together are the requests, and the piece is in neither.
(~1.5 min)
-->

---
hideInToc: true
---

# Which Requests Have No **Size**

<div class="card card-primary pad-compact mt-sm">

```text
$ awk '$NF == "-" {print $(NF-1)}' data/raw/jul95.log | sort | uniq -c | sort -n
```

</div>

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

```text
      5 400
     14 501
     54 403
     83 200
   8726 302
  10844 404
```

</div>

<div v-click class="card card-primary pad-compact table-compact">

| Status | No size | All requests |
|--|--|--|
| 400, 501, 403 | 73 | 73 |
| 200 sent | 83 | 1 701 534 |
| 302 sent elsewhere | 8726 | 46 573 |
| 404 no such page | 10 844 | 10 845 |

</div>

</div>

<div v-click class="note-text mt-md">404 and 302: 99.2% of the 19 726 with no size.</div>

<div v-click class="note-text mt-sm">Bytes per request, <code>-</code> as 0: 20 456; per reply with a size: 20 671.</div>

<!--
**Ask:** before the tally: which status will have the most?
**Say:** a test and a print together: for the lines that pass, print the status. The six counts add up to 19 726. 19 570 of them are 404 or 302: the page asked for was not sent. The unknown sizes are not spread evenly: leaving them out leaves out nearly every 404 and a fifth of the 302s, and only 83 of the 1.7 million pages sent. Two means from one column: the first counts a page not sent as 0 bytes, the second is the size of a reply that has one. Say which. Arithmetic over a column wants a programming language.
**If asked:** the sum is 38 695 973 491 bytes; the `awk` line that adds it is in For the Curious. The 132 627 replies 304 are written with size 0, not `-`; over the replies 200 with a size the mean is 22 741.
(~2 min)
-->

---
layout: section
hideInToc: true
---

# **Repeatable**

A result is repeatable when one command makes it again from the source.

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

<div v-click class="card card-primary pad-compact mt-sm">

```text
$ rm -r data results
$ bash rebuild.sh
data/raw/jul95.log.gz: OK
  14926 13/Jul/1995:09
```

</div>

<!--
**Live:** the script in the editor, then the lines in the terminal.
**Ask:** after `rm -r`, what will the last line print?
**Say:** line 1 names the program that runs the file. The rest are the lines of today, in order, pasted and not retyped: from the address to the number. The `shasum` line compares the file that came with the checksum kept from the first download, before anything is counted. A line that ends in `|` goes on in the next one. Step 8 of the eight.
**If asked:** `chmod +x rebuild.sh` lets it run as `./rebuild.sh`.
(~3.5 min)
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

<div v-click="1" class="note-text mt-md">The same digits: the second run wrote the same 15 242 bytes.</div>

<!--
**Ask:** before the click: the checksum of the new file, the same digits?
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

<div class="note-text mt-md">Exit status: the number a program hands the shell when it ends. 0 means success. <code>$?</code> holds the last one.</div>

<!--
**Say:** every program of today ended with such a number; the shell kept it and showed nothing.
(~2 min)
-->

---
hideInToc: true
---

# The Exit Status of a Count of **0**

<QuickCheck>
<template #task>

`grep -c '31/Jul/1995' data/raw/jul95.log` prints `0`. Its exit status.

</template>
<template #answer>

1: `grep` found no line. There is no request of 31 July in the file.

</template>
</QuickCheck>

<!--
(~1 min)
-->

---
hideInToc: true
---

# A Script Without `set -e` Runs On After a **Failure**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ bash rebuild.sh            # the address with Jul96
curl: (22) The requested URL returned error: 404
data/raw/jul95.log.gz: OK
  14926 13/Jul/1995:09
$ echo $?
0
```
```text
$ bash rebuild.sh            # with set -e as line 2
curl: (22) The requested URL returned error: 404
$ echo $?
22
```
````

</div>

<div class="note-text mt-md">Without <code>set -e</code> a script runs every line and reports the last one's status. With it, the script stops at the first failure.</div>

<!--
**Ask:** before step 1: `curl` fails; what will the script print?
**Say:** the count came from the old file: a result that looks right and was not made by this run. The checksum line says OK, because the old file is the July file.
**If asked:** the exit status of a pipe is that of its last program, so `set -e` does not see a failure in the middle of one; `set -o pipefail` makes the pipe's status that of the last stage that failed.
(~2.5 min)
-->

---
hideInToc: true
---

# The Checksum Line Stops at the Wrong **File**

<div class="card card-primary pad-compact mt-sm">

## 💻 **zsh · Git Bash**

````md magic-move
```text
$ bash rebuild.sh            # set -e, Aug95, no shasum line
   6321 31/Aug/1995:11
$ echo $?
0
```
```text
$ bash rebuild.sh            # set -e, Aug95, with the shasum line
data/raw/jul95.log.gz: FAILED
shasum: WARNING: 1 computed checksum did NOT match
$ echo $?
1
```
````

</div>

<div class="note-text mt-md"><code>set -e</code> stops at a program that failed. <code>shasum -c</code> fails when the file is whole but not the one meant.</div>

<!--
**Ask:** before step 1: `set -e` is in the script and August's log is at that address; what will it print?
**Say:** without the checksum line every program succeeds, the exit status is 0, and the number is the busiest hour of another month, in a file named `jul95`. The checksum line turns a wrong file into a failure, and `set -e` stops there: no count is printed.
**If asked:** after such a run `data/raw/jul95.log.gz` holds August's log; with the address put right, one more run brings July back.
(~1.5 min)
-->

---
hideInToc: true
class: cern
---

# A Batch Job at CERN Is a Shell **Script**

<div class="card card-primary pad-compact table-compact mt-md">

| Line of the submit file | Today's word |
|--|--|
| `executable = hello_world.sh` | a script |
| `output = output/hello.$(ClusterId).$(ProcId).out` | standard output into a file |
| `error = error/hello.$(ClusterId).$(ProcId).err` | standard error into another |

</div>

<div class="note-text mt-md">batchdocs.web.cern.ch/local/quick.html · <code>&#36;(ClusterId)</code> and <code>&#36;(ProcId)</code> are filled in by the batch system, not by the shell: the numbers of the job.</div>

<!--
**Say:** jobs are sent from lxplus.cern.ch, CERN's login computers, at a shell prompt. Thousands of computers run the script with nobody at the keyboard; its exit status and its two streams are all that comes back.
(~2 min)
-->

---
hideInToc: true
class: demo
---

# Requests per Hour, 1–28 July **1995**

<div class="note-text">Each step or bar is one row of the tally. Space Shuttle Discovery lifted off from Kennedy Space Center on 13 July at 09:41:55 (NASA).</div>

<TallyChart src="p3_pipe" keyname="day_hour" class="fig-fill mt-sm" />

<!--
**Do:** opening: the cursor on row 298, `13/Jul/1995:09`, 14 926 requests, 5.2 times the mean hour of 2858; 663 rows, counts added 1 891 715. Three presses. "smallest": row 413, `18/Jul/1995:04`, 316. "day": 29 rows, the cursor on `13`, 134 203; drag to the shaded bars. "hour of the day": 25 rows, `14`, 122 479.
**Ask:** before the third press: which bar will be the tallest?
**Say:** the same 1 891 714 requests counted by three keys; the counts add up to 1 891 715 each time. Day and night; the Saturdays and Sundays of 8–9, 15–16 and 22–23 July are the six lowest whole days, 35 267 to 47 854 requests; one Thursday morning is 5.2 times a mean hour.
**If asked:** 1 and 2 July, also a Saturday and a Sunday, have 64 714 and 60 265, more than some weekdays; the log does not say why. 28 July is low because the file ends at 13:32.
(~3 min)
-->

---
hideInToc: true
---

# The Count of 13 July, 09:00, and the Command That Makes It **Again**

<div class="card card-primary pad-balanced mt-md">

## **14 926 of 1 891 714 requests**

13 July 1995, 09:00–10:00 on the server's clock, 13:00–14:00 UTC: the most of the 662 hours in the file.

</div>

<div class="card card-primary pad-compact mt-md">

## 💻 **zsh · Git Bash**

```text
$ bash rebuild.sh
data/raw/jul95.log.gz: OK
  14926 13/Jul/1995:09
$ tail -n 3 results/per_hour.txt
  10214 13/Jul/1995:10
  11567 13/Jul/1995:08
  14926 13/Jul/1995:09
$ echo $?
0
```

</div>

<!--
**Say:** a count per key and a script that makes it again. Arithmetic over a column wants a programming language.
(~2 min)
-->

---
hideInToc: true
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| Shell | say what the shell does with a typed line, and name a file by an absolute or a relative path |
| Filter | read a file's two ends, count its lines and bytes, check a copy by its checksum, count the lines that hold a text |
| Tally | count the lines of a file by a key, check that the counts add up to the lines read, and keep the lines whose field has a given value |
| Repeatable | write the steps as a script that stops at a failure or a wrong file, read its exit status, and make the count again with one command |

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

<div class="note-text mt-md">A copy cut at the end of a block would stop in the middle of a line. The number fits that; it does not prove it.</div>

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

<div class="note-text mt-md">The piece is the smallest row.</div>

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
  question="`cut -d' ' -f4 jul95.log | cut -d: -f2 | uniq -c | wc -l` prints 663; with `sort` before `uniq -c` it prints 25. Why?"
  :options="['sort removes repeated lines', 'uniq -c counts runs of equal neighbouring lines', 'uniq needs numbers', 'wc -l counts keys']"
  :correct="1"
  explanation="The log is in time order, so each hour of each day is its own run: 662 runs and the piece. After sort, equal hours are neighbours: 24 rows and the piece."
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
  explanation="-0400: the clock is 4 hours behind UTC, so UTC is the time as written + 4 h."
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
  explanation="A sum does not see the order of the bytes: 6245 and 6254 give the same sum, 5330, and the same remainder, 210."
/>
