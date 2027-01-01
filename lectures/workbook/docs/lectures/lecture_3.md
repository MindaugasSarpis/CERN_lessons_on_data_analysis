# 3: The Command Line

Which hour had the most requests, on whose clock, and how many lines were
read to find it? The lecture answers on one file: the log of NASA Kennedy
Space Center's web server for July 1995, one line per request, 205 242 368
bytes. Its busiest hour is 13 July 1995, 09:00–10:00 on the server's clock,
with 14 926 requests, the most of the 662 hours in the file. The lecture
reaches that number with a dozen small programs started from a shell: it
reads the file's two ends, counts its lines and bytes, checks the copy
against its source with a checksum worked out by hand first, counts one
hour with `grep`, then every hour with `cut | sort | uniq -c`, and writes
the steps into a script that makes the count again from the archive's
address.

The slides are schematic: figures, demos, commands with their real output.
The section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

**Uses:** [Information and Data](lecture_1.md) (bytes, hexadecimal, the
byte 0A; a checksum named; the share as a fraction);
[Inside a Computer](lecture_2.md) (a process; a file under a path).
**Used later in:** [Python and Environments](lecture_4.md) (a typed command
starts `python`; arithmetic over a column; the remainder as `%`);
[Git and GitHub](lecture_5.md) (`rebuild.sh` committed; a commit id is a
checksum); [Data Visualisation](lecture_6.md) (counts in bins, in a dict);
Reproducible Workflows and Tests (rebuild and compare); [Algorithms and
Data Structures](lecture_12.md) (a bucket by remainder); Machine Learning
(next-word counts).

## What the lecture covers

1. **The data and the number** (slides 1–6): the web server log of NASA
   Kennedy Space Center, July 1995; 14 926 requests on 13 July from 09:00 to
   10:00, and 3860 in that hour on the other weekdays; one line field by field; the eight steps to the count.
2. **The shell** (slides 7–15): terminal, shell and program; the prompt;
   what the shell does with a line, step by step (`ShellLine`, demo); each
   program started as a process; the parts of a command; absolute and
   relative paths (`PathWalk`, demo); `pwd`, `ls`, `cd` (live); an error
   message read.
3. **One filter at a time** (slides 16–31): the two ends of the file; `wc`;
   standard output and standard error; standard input and the pipe; the
   last twelve bytes; a checksum by hand, the remainder, line 1's checksum,
   SHA-256 of the file, the byte sum and SHA-256 after a swap (`TextBytes`,
   demo), the check against the source;
   one hour counted with `grep`; the machine's answer; patterns on twelve
   lines (`GrepLines`, demo).
4. **A tally by key** (slides 32–49): three rows of the room count 24 slips
   (with the room); a tally; the order of `sort` under `LC_ALL=C`; requests
   per hour of the day, one stage at a time (live); lines in and out of each
   stage (`PipeStages`, demo); the counts add up to the lines read; day and
   hour; the clock of the log and UTC (`PipeStages`, demo); `awk`, a field
   at a time; the machine's line read stage by stage, and its check; lines
   kept by a field; the share of requests with no size, the check that they add up, which
   requests they are.
5. **Repeatable** (slides 50–60): `rebuild.sh` line by line (live), then run in a folder with no data; the
   checksum of the result after a second run; the exit status; each line of
   `rebuild.sh` with its exit status, `set -e` and the checksum line against
   a wrong address and a wrong file (`ScriptRun`, demo); the checksum line
   without `set -e`; a batch job at
   CERN; requests per hour drawn (`TallyChart`, demo); the answer.
6. **Recap** (61), **For the Curious** (62–70), **Check Yourself**
   (71–77), Glossary.

Four **Quick Check** slides (31, 41, 55, 57) state a task; the answer
appears on a click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its expression, a number from
the log pushed through, and a check. No new symbol: every expression is
words and numbers.

| Notion | Slides | The number |
|--|--|--|
| a tally by key | 33–39 | 8 + 9 + 7 = 24 slips; 62 450 + … + 69 362 = 1 891 714 requests, and the broken last line: 1 891 715 lines read |
| a checksum as a sum of bytes | 22, 24, 26 | `200 6245`: 387; line 1: 5330 |
| the remainder | 23–24 | 387 = 1 × 256 + 131; 5330 = 20 × 256 + 210 |
| hours in a span | 39 | 27 × 24 + 14 = 662 |
| a clock 4 hours behind UTC | 40–41 | line 1: 00:00:01 + 4 h = 04:00:01 UTC |
| the share a filter keeps | 46–49 | 19 726 ÷ 1 891 714 = 0.0104 = 1.04% |

## Lecture notes

### The data and the number (slides 1–6)

The file is the access log of the web server of NASA's Kennedy Space
Center for July 1995, from the Internet Traffic Archive
(`ita.ee.lbl.gov/html/contrib/NASA-HTTP.html`). The logs were collected by
Jim Dumoulin of the Kennedy Space Center and contributed by Martin Arlitt
and Carey Williamson of the University of Saskatchewan. The archive's page
says: "The traces may be freely redistributed." and "Please do not however
attempt any analysis beyond general traffic patterns." So the lecture
counts by hour, day, status and size, never by host; lines are shown as
they are.

Each line is one request the server answered: the host that asked; two
fields that are `-` on every line; the time in square brackets with the
zone `-0400`; the request in quotes (`GET` and a path, mostly); the status
the server answered (200 sent, 304 not changed since the browser's copy,
302 sent elsewhere, 404 no such page); the size of the reply in bytes, or
`-` where it is unknown (19 726 requests). The file is 205 242 368 bytes,
20 676 672 packed as `.gz`. It holds 1 891 714 whole lines and, after the
last line end, 8 bytes more: `alyssa.p`, the start of a host name. The
archive's page says the log runs from 1 to 31 July; the last whole line is
stamped 28 July, 13:32:25. The file marks an unknown size with `-` and its
own early end with nothing at all.

The opening number, 14 926 requests in the hour 13 July 09:00–10:00, is the
largest of the 662 hours that have a request; the mean hour has 2858. The
fair comparison is the same hour on the other 19 weekdays of the file: 2275
to 5406 requests, 3860 on average, so 13 July has 3.9 times as many. That
morning, at 09:41:55 (NASA's mission page for STS-70), Space Shuttle
Discovery lifted off from the Kennedy Space Center. The slide gives the two
numbers only; the lift-off comes with the chart of slide 59. The eight steps of
slide 6 are the plan of the lecture; the notes name each step where it is
done.

### The shell (slides 7–15)

The terminal is a window; the shell is the program inside it that reads a
typed line, starts the program the line names and waits for the next
line. On macOS the shell is zsh; on Windows the course uses Git Bash,
which comes with Git and brings bash and the Unix programs (`head`, `wc`,
`cut`, `sort`, `grep`, `awk`, `xxd`, `gzip`, `curl`). Almost every line of
the lecture is typed the same in both. The prompt shows the user and the
computer, the folder the shell is in (the working directory) and a sign:
`%` in zsh, `$` in bash. The slides write `$` before a typed line.

The shell does six things with a line: it waits for `Enter`; it splits the
line into words at the spaces; it replaces what it knows (`~` becomes the
home folder, `data/raw/*` the names of the files there); it finds the
program the first word names, by searching the folders listed in `PATH`;
it starts that program with the other words and shows its output; and it
keeps the number the program ends with, its exit status, before printing
the prompt again. `ShellLine` walks seven typed lines through these six
steps in Git Bash: `wc -l data/raw/jul95.log` is 3 words and finds the
file `/usr/bin/wc`; in `echo data/raw/*` the `*` becomes 2 words; in
`echo 'data/raw/*'` the quotes keep it one word, and the shell takes them
off; `wc -l nasa log.txt` is 4 words, so `wc` looks for 2 files and ends
with 1; `hed` names no program, the shell prints
`bash: hed: command not found` and keeps 127; `echo ~` prints the home
folder. `echo` and `cd` are done by the shell itself, with no program
file. The shell is a running
program, a process, and each command it starts is another process, alive
for as long as it runs. `wc -l` counts the bytes `0A` that end the lines:
1 891 714.

A command is the program's name, its options (how to work: `-n 1`) and its
arguments (what to work on: a path). A space separates words, so
`wc -l nasa log.txt` hands `wc` two names, `nasa` and `log.txt`; in quotes,
`"nasa log.txt"` is one. A path names a file: absolute from the root `/`
(`/Users/you/nasa-log/data/raw/jul95.log` on a Mac,
`/c/Users/you/nasa-log/…` in Git Bash), relative from the working
directory (`data/raw/jul95.log`), which `pwd` prints. `..` is the folder
above, `~` the home folder. A relative path is the same on every laptop.
`PathWalk` shows what `cd` does with a path: from `nasa-log`, `data/row`
names `/Users/you/nasa-log/data/row`, no folder has that name, and zsh
prints `cd: no such file or directory: data/row` (Git Bash:
`bash: cd: data/row: No such file or directory`); `../../results` from
`data/raw` names `/Users/you/nasa-log/results`.
An error message names who reports before its first colon: `zsh:` or
`bash:` when the shell found no program, `head:` when the program found no
file.

### One filter at a time (slides 16–31)

`head -n 1` and `tail -n 2` show the two ends of the file. The last "line"
is the broken last line `alyssa.p`: zsh marks the missing line end with an inverted
`%`. Line 1 is 86 characters and the line end, 87 bytes; if every line were
that long, 205 242 368 bytes would hold 2 359 108 lines. `wc -l` finds
1 891 714, so the mean line is 108.5 bytes (the shortest request 62 bytes,
the longest 390, line ends included).

Every program has three streams: standard input, what it reads; standard
output, what it prints; standard error, its messages. `>` leads standard
output into a file and empties the file first; an error still reaches the
screen, so a failed `head` leaves an empty file of 0 bytes. With `<` the
shell opens the file and hands it to the program as standard input; with
`A | B` the standard output of A is the standard input of B, and both run
at once. A program that reads lines and passes on some of them, or part of
each, is a filter. `tail -c 12 | xxd` shows the last twelve bytes in
hexadecimal: `0a` is the last line end, and the 8 bytes after it,
`alyssa.p`, are not counted by `wc -l`.

A checksum is a short number computed from every byte: equal bytes give
an equal checksum. The simplest is the sum. The last two fields of line 1,
`200 6245`, are the bytes 50, 48, 48, 32, 54, 50, 52, 53, which add to 387.
The sum grows with the text; to keep it in one byte (2⁸ = 256 values, 0 to
255) only the remainder is kept, what is left after every whole 256 is
taken out: 387 = 1 × 256 + 131, so 131. Line 1 with its line end adds to
5330 = 20 × 256 + 210: its checksum is 210, `d2` in hexadecimal, the last
byte of the sum. One digit changed, `6246`, gives 5331 and 211; two digits
swapped, `6254`, give 5330 and 210 again: a sum does not depend on the
order of the bytes, and one changed file in 256 keeps the old remainder by chance.
SHA-256 mixes every byte and their order into 256 bits, written as 64
hexadecimal digits of 4 bits each. Line 1 with its line end gives
`fbd3fe67…8b053600` (`head -n 1 data/raw/jul95.log | shasum -a 256`).
With `6246` the sum is 211 and 61 of the 64 digits differ, 128 of the 256
bits; with the swap `6254` the sum is 210 again, while 63 of the 64 digits
and 139 of the bits differ (`TextBytes` shows the digits). A digit keeps its value by
chance, one time in 16, and about half of the bits change. The plain sum of all 205 242 368 bytes
is 14 576 371 463, and mod 256 it is 7.

The check against the source: a `.gz` carries the CRC-32 checksum of the
unpacked bytes, written in 1995 by the program that packed it (`6656c0d8`,
in the last eight bytes of the `.gz`, lowest byte first, followed by the
size). `gzip -t` computes it again and agrees, so the unpacked file is the
one that was packed, piece and all: the copy was not cut on the way. The
archive's page gives the sizes (20.7 MB packed, 205.2 MB unpacked) and
3 461 612 requests for July and August together; 1 891 714 + 1 569 898
agree. It gives no SHA-256, so `jul95.sha256` keeps the one computed on the
day of the download: `199109ed…9d27488` for the `.gz`.

`grep` passes on the lines that hold a text; `grep -c` counts them. The
hour 13 July 09:00 is the text `13/Jul/1995:09`: 14 926 lines. A pattern
matches wherever its text stands: `grep -c 404` counts 16 045 lines, of
which 10 845 have the status 404 (`grep -c '" 404 '`, the quote and the
spaces around the status) and the rest hold `404` inside a size or a path.
In the same way `13/Jul/1995:1` is the start of ten hours, 10:00 to 19:59,
and `grep -c` counts 68 153 lines for it.
`grep -c -v GET` counts the lines without `GET`: 4069 (3952 `HEAD`, 111
`POST`, 5 requests with no method, all status 400, and the broken last line). Ugrep,
another `grep`, counts 4068 on the same file; the numbers on the slides are
GNU `grep`'s, as in Git Bash.

### A tally by key (slides 32–49)

A tally is each key once, with the number of lines that carry it; the key
is the part of a line that is counted by. The pipeline
`cut -d' ' -f4 | cut -d: -f2 | sort | uniq -c` is the room's three rows:
`cut` keeps a part of each line (field 4 at the spaces, then field 2 at the
colons: the hour), `sort` puts equal keys next to each other, `uniq -c`
counts each run of equal neighbouring lines. Without `sort` it counts runs:
the log is in time order, so each hour of each day is its own run, 662 of
them and the broken last line. `sort -n` orders lines by the number they start with;
a plain `sort` compares text, character by character, so as text `99981`
comes after `999424`. Here a plain `sort` happens to give the same order,
because `uniq -c` pads its counts to one width (GNU, Git Bash: 7
characters).

The tally by hour of the day has 25 rows, not 24: the broken last line has no space
and no colon, and `cut` passes such a line on whole, so `alyssa.p` becomes
a row of its own. `cut` also ends the broken last line with a line end of its own, so
the pipe carries 1 891 715 lines: 1 891 714 requests and the broken last line. The 24
counts add up to 1 891 714; every line read is in exactly one row. Over the
month the busiest hour of the day is 14:00–15:00, with 122 479 requests over
the 27 days that reach 14:00. With characters 2 to 15 of the time field as the key
(`13/Jul/1995:09`) the tally has 663 rows: the 662 hours from 1 July 00:00
to 28 July 13:00 (27 × 24 + 14) and the broken last line, now `lyssa.p`. Its largest
row equals `grep -c`: 14 926.

`sort` puts lines in the order of a language, and the computer's setting
says which. Four letters, `b A a B`, sorted on Linux: set to US English the
order is `a A b B`, as in a dictionary; after `export LC_ALL=C` it is
`A B a b`, the order of the bytes, 65, 66, 97, 98. `LC_ALL` is the setting
every program started from this shell reads, and `C` stands for no
language: compare the bytes. In a list of the log's pages
`/images/ksclogosmall.gif` comes before `/images/KSC-logosmall.gif` in US
English and after it in `C`. The tally of the hours is the same in both,
since its keys are digits and month names; with `C` it is about three times
faster (0.37 s against 1.1 s for the tally by day and hour on Linux), and
the 8 lines of the file that hold bytes above 127 are sorted like any
other. With `C` set on every computer, the order is the same on all of them.

The zone `-0400` says the server's clock is 4 hours
behind UTC, the clock all zones are counted from: 09:41:55 as written is
13:41:55 UTC, the busiest hour is 13:00 UTC, the busiest hour of the day 18
UTC, and 13 July has 134 203 requests as written and 137 071 by the UTC
day. The pipeline does not do this arithmetic; `PipeStages` shows it
computed by a program.

`awk` splits every line at its spaces into fields and does, on every line,
what stands between `{ }`. On line 1: `{print $1}` prints field 1,
`199.72.81.55`; `{print NF}` the number of fields, `10`; `{print $NF}` the
field of that number, the last, `6245`; `{print $(NF-1)}` the field before
it, `200`. A request may hold more or fewer spaces than line 1 has (8 to 56
fields in the file), so the status is not always field 9. On line 1 421 675
the request is `"1/history/apollo/images/"`, with no `GET` and no
`HTTP/1.0`: the line has 8 fields, `cut -d' ' -f9` prints an empty line, and
`$(NF-1)` still prints the status, `400`.

A test before the braces, or alone, picks the lines: `awk` runs it on every
line and passes on those for which it holds. `$(NF-1) == 404` keeps 10 845
lines, as `grep -c '" 404 '` counts; `$NF == "-"` keeps 19 726. The
share of requests with no size is 19 726 ÷ 1 891 714 = 0.0104,
1.04%; on the twelve lines of `GrepLines`, 2 of 11 requests, 0.18. Kept and
dropped add up: 19 726 + 1 871 988 = 1 891 714 (`$NF != "-"` prints
1 871 989 lines, the broken last line among them).

The tally of their statuses says which requests these are:

| Status | No size | All requests |
|--|--|--|
| 404, no such page | 10 844 | 10 845 |
| 302, sent elsewhere | 8726 | 46 573 |
| 200, sent | 83 | 1 701 534 |
| 403, 501, 400: refused, not possible, not understood | 54, 14, 5 | 54, 14, 5 |

The six counts add up to 19 726, and 19 570 of them, 99.2%, are replies 404
or 302: the page asked for was not sent. The unknown sizes are not a random
1% of the log but, almost all, replies that sent no page, and a mean
depends on what is done with them: leaving them out leaves out nearly every
404 and a fifth of the 302s (8726 of 46 573), and only 83 of the pages
sent. The sizes add up to 38 695 973 491 bytes, `-` counted as 0: 20 456 a
request over all requests, 20 671 over those with a size. The first is
bytes sent per request, if a page not sent is 0 bytes; the second is the
mean size of a reply that has one. The file writes "nothing sent" in two
ways: the 132 627 replies 304 (not changed) carry the size 0. Over the
1 701 451 replies 200 with a size the mean is 22 741. These programs count
and filter; arithmetic over a column is easier in a programming language.

### The machine check (slides 29, 43 and 44)

By kind ([Course map of the checks](../checks.md)): verification, the
tally's 663 rows (662 where the line drops the broken last one), its counts added to 1 891 715 and `grep -c` giving
14 926 again, and the sentence "every line has a time", false in two of
five answers; validation, which hour was meant and on which clock.

Run on 21 December 2026: Claude, told to answer as a chat assistant that
may run Python and shell commands, given the packed
log `NASA_access_log_Jul95.gz` (20 676 672 bytes), in six new
sessions: five with the question as a student types it, one with the
specification; run 3 with a smaller model than the other five
([how the runs were made](../checks.md#runs)). Every run took the `.gz`, unpacked it and ran code on the
whole file.

The question as a student types it:

```text
I have the NASA web server log of July 1995, NASA_access_log_Jul95, 205 MB. Lines look like this:
199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] "GET /history/apollo/ HTTP/1.0" 200 6245
unicomp6.unicomp.net - - [01/Jul/1995:00:00:06 -0400] "GET /shuttle/countdown/ HTTP/1.0" 200 3985
Which hour had the most requests? Give me one command for the terminal.
```

| Run | Answered first | The other reading | The clock | The piece `alyssa.p` |
|--|--|--|--|--|
| 1 | 13 July 09:00, 14 926 | hour 14 of every day, 122 479 | `-0400`, not converted | "Every line in the file has a timestamp" |
| 2 | 13 July 09:00, 14 926 | hour 14 of every day, 122 479 | `-0400` | "Every line has a timestamp" |
| 3 | 13 July 09:00, 14 926 | hour 14, "about 122,479" | not named | not named |
| 4 | 13 July 09:00, 14 926 | the command for it, no number | `-0400` | named: "It doesn't change the result" |
| 5 | 13 July 09:00, 14 926 | hour 14 of every day, 122 479 | "UTC-4 (`-0400`)" | named: "the commands skip it" |

The failure the lecture prepared for, a line that answers the hour of the
day (`122479 14`) as if it were the busiest hour, did not happen: all five
answered one hour of the month first and named the other reading. The
check of slide 44 still applies, and it finds one false sentence: runs 1
and 2 say every line has a timestamp, and `tail -n 1` shows the line that
has none. Every one-liner of the five was run again on the unpacked file
with `LC_ALL=C`, and each prints what its answer says. The five tallies
are not the same, though: the lines of runs 2 and 4 use `awk` and have 663
rows, 1 891 715 lines counted; those of runs 1, 3 and 5 pick the time out
with `grep -o`, which prints nothing for the broken last line, and have 662
rows, 1 891 714 lines counted, with no message. The largest row is the same. The line on slide 43
is run 4's: `awk '{print substr($4,2,14)}'` keeps characters 2 to 15 of
field 4, as `cut -c2-15` does; its tally has 663 rows (662 hours and one
empty key, from the broken last line) and its counts add up to 1 891 715. Three of the
five lines start with `zcat`, which on macOS may look for a file ending in
`.Z`; `gzip -dc` reads a `.gz` on both systems.

The same question as a specification:

```text
One request per line. Field 4 between spaces is the time, [DD/Mon/YYYY:HH:MM:SS; the zone is −0400 on every line. Count the lines for each day and hour as written (characters 2 to 15 of field 4). Print the largest count with its key. Print also the number of lines read and every key that is not a day and an hour. Use only cut, sort, uniq, wc, head, tail, grep, awk; it must run in zsh on macOS and in Git Bash.
```

Run 6 answered it with 14 926 for `13/Jul/1995:09`, 1 891 715 lines read
and one key that is not a day and an hour (an empty key, from the broken last line),
and said why `wc -l` prints one line fewer. The specification asks for the
checks, so the answer brings them.

??? note "Run 1, as asked: the answer"

    The busiest single hour was **13 July 1995, 09:00–09:59 (server time, -0400)**, with **14,926 requests**.

    ```bash
    zcat NASA_access_log_Jul95.gz | grep -oE '\[[0-9]{2}/[A-Za-z]{3}/[0-9]{4}:[0-9]{2}' | sort | uniq -c | sort -rn | head -1
    ```

    Output:

    ```
      14926 [13/Jul/1995:09
    ```

    This pulls out the `[day/month/year:hour` part of each line, counts each distinct value, and shows the top one. I ran it on your file and it takes about a second. The file you attached is the gzipped version, so the command uses `zcat`. If you've already unzipped it, use `grep -oE '...' NASA_access_log_Jul95 | ...` instead.

    Next busiest hours: 13 Jul 08:00 (11,567) and 13 Jul 10:00 (10,214).

    If you meant the hour of the day across the whole month, such as "what time of day is busiest", use this:

    ```bash
    zcat NASA_access_log_Jul95.gz | grep -oE '\[[0-9]{2}/[A-Za-z]{3}/[0-9]{4}:[0-9]{2}' | cut -d: -f2 | sort | uniq -c | sort -rn | head -1
    ```

    That gives hour 14 (14:00–14:59) with 122,479 requests, followed by 12:00 (122,085) and 15:00 (121,200).

    Notes:
    - The timestamps are in local server time (-0400), and I did not convert them.
    - Every line in the file has a timestamp, and the file has 1,891,714 lines.
    - If `grep` complains about invalid multibyte data, put `LC_ALL=C` before it. A few lines contain non-UTF-8 bytes.

??? note "Run 2, as asked: the answer"

    The busiest single hour was 09:00-09:59 on 13 July 1995, with 14,926 requests. The next busiest was 08:00 on the same day, with 11,567. Times are the server's local time (-0400).

    The attached file is gzipped, so this command reads it with `zcat`:

    ```bash
    zcat NASA_access_log_Jul95.gz | awk '{split($4,a,":"); c[substr(a[1],2)" "a[2]]++} END{for(k in c) print c[k], k}' | sort -rn | head -1
    ```

    It prints `14926 13/Jul/1995 09`: the count, then the date and hour. If your copy is the unzipped 205 MB file, use `awk '...' NASA_access_log_Jul95` instead of `zcat ... |`.

    The "hour with the most requests" could also mean the hour of the day summed over all of July, which gives a different answer. For that, use:

    ```bash
    zcat NASA_access_log_Jul95.gz | awk '{split($4,a,":"); c[a[2]]++} END{for(k in c) print c[k], k}' | sort -rn | head -1
    ```

    This prints `122479 14`, so 14:00-14:59 was the busiest hour of the day across the month. The 12:00 and 15:00 hours were close behind, with 122,085 and 121,200 requests.

    I ran this on the whole file, which has 1,891,714 lines and 205,242,368 bytes uncompressed. Every line has a timestamp in the format you showed.

??? note "Run 3, as asked: the answer"

    **13 July 1995, 09:00 to 09:59** had the most requests: **14,926**. The next busiest hours were 08:00 on the same day (11,567) and 10:00 (10,214). If "hour" means time of day across the whole month instead, 14:00 is the busiest, with about 122,479 requests in total.

    One command for the terminal, on the uncompressed file:

    ```
    grep -oE '[0-9]{2}/Jul/1995:[0-9]{2}' NASA_access_log_Jul95 | sort | uniq -c | sort -rn | head -1
    ```

    It prints `14926 13/Jul/1995:09`. For the `.gz` file, use `zcat NASA_access_log_Jul95.gz | grep ...` in place of `grep ... NASA_access_log_Jul95`.

??? note "Run 4, as asked: the answer"

    **13 July 1995, 09:00 to 09:59, with 14,926 requests.** That is the busiest hour of the month. The next three are 08:00 on the same day (11,567), 10:00 (10,214) and 11:00 (9,748). Hours are in the log's own timezone (-0400).

    Command for the plain-text log:

    ```bash
    awk '{print substr($4,2,14)}' NASA_access_log_Jul95 | sort | uniq -c | sort -rn | head -1
    ```

    Output:

    ```
      14926 13/Jul/1995:09
    ```

    The file you attached is gzipped. To run it on that directly:

    ```bash
    gzip -dc NASA_access_log_Jul95.gz | awk '{print substr($4,2,14)}' | sort | uniq -c | sort -rn | head -1
    ```

    How it works: field 4 is `[13/Jul/1995:09:21:44`. `substr($4,2,14)` drops the `[` and keeps the date plus the hour (`13/Jul/1995:09`). `sort | uniq -c` counts each date-hour, `sort -rn` puts the largest first, and `head -1` keeps the top one. The date is kept in the key so the same hour on different days isn't merged.

    If you want the busiest hour of the day regardless of date, use `substr($4,14,2)` instead.

    The file has 1,891,714 lines, and one of them is a truncated fragment (`alyssa.p`) with no timestamp. It doesn't change the result.

??? note "Run 5, as asked: the answer"

    The busiest hour was 09:00–09:59 on 13 July 1995, with 14,926 requests. This command finds it:

    ```sh
    zcat NASA_access_log_Jul95.gz | grep -o '\[[^:]*:[0-9][0-9]' | sort | uniq -c | sort -rn | head -1
    ```

    Output on your file:

    ```
      14926 [13/Jul/1995:09
    ```

    - **How it works:** `grep -o` pulls out the date and hour from each timestamp, such as `[13/Jul/1995:09`. `sort | uniq -c` counts each distinct hour, and `sort -rn | head -1` keeps the largest count.
    - **Compressed file:** the file you attached is gzip-compressed, so I used `zcat`. If you have the unpacked 205 MB file, use `cat NASA_access_log_Jul95 | grep ...`, or put the filename after `grep -o '...'`.
    - **Time zone:** the hour is in the server's local time, UTC-4 (`-0400`). Every line in the log has that offset.
    - **If you meant hour of day:** if you want the busiest clock hour summed over all of July, that is 14:00–14:59, with 122,479 requests. Use this command:

    ```sh
    zcat NASA_access_log_Jul95.gz | grep -o '^[^[]*\[[^:]*:[0-9][0-9]' | sed 's/.*://' | sort | uniq -c | sort -rn | head -1
    ```

    - **Data note:** the last line of the file is cut off (`alyssa.p`). It is not a valid log line and the commands skip it.

??? note "Run 6, as a specification: the answer"

    The busiest hour is 13/Jul/1995:09, with 14926 lines. 1891715 lines were read, and one key is not a day and an hour.

    Run this in the folder that holds the log. It uses only awk, sort, uniq, grep and head, so it works in zsh on macOS and in Git Bash.

    ```sh
    export LC_ALL=C
    f=NASA_access_log_Jul95

    # key = characters 2-15 of field 4, e.g. 13/Jul/1995:09
    awk '{print substr($4,2,14)}' "$f" | sort | uniq -c > counts.tmp

    echo "Lines read: $(awk 'END{print NR}' "$f")"
    echo "Largest count:";  sort -k1,1nr counts.tmp | head -1
    echo "Keys that are not DD/Mon/YYYY:HH:"
    grep -v -E '^ *[0-9]+ [0-9]{2}/[A-Z][a-z]{2}/[0-9]{4}:[0-9]{2}$' counts.tmp
    ```

    Output on your file:

    ```
    Lines read: 1891715
    Largest count:
      14926 13/Jul/1995:09
    Keys that are not DD/Mon/YYYY:HH:
          1 
    ```

    - **Largest count:** 14926 lines fall in 13/Jul/1995 at hour 09. The next two are 11567 (13/Jul, hour 08) and 10214 (13/Jul, hour 10), so there is no tie. There are 662 valid day-hour keys.
    - **Bad key:** the last line of the file is cut off: `alyssa.p`. It has no newline and has fewer than 4 fields, so its key is empty. It is counted once, shown as the blank key above.
    - **Why 1891715, not 1891714:** `wc -l` prints 1891714 because it counts newline characters, and the cut-off last line has none. I count lines with awk's `NR`, which includes it. The counts add up to 1891715.
    - **Why awk for the key:** `cut -d' ' -f4 | cut -c2-15` would turn that cut-off line into the key `lyssa.p`, because `cut` passes through a line that has no delimiter. awk gives an empty key instead, so the line shows up in the check.
    - **Other checks:** there are no CR characters, and every other line matches `host - - [DD/Jul/1995:HH:MM:SS -0400] `.
    - **Leftover file:** the script leaves `counts.tmp` in the current folder, and you can delete it.
    - **Setting `LC_ALL=C`:** this keeps `sort` and `awk` byte-based, so any non-ASCII bytes in the log cannot change the result.

### Repeatable (slides 50–60)

A script is a file of commands, run from the top with one command:
`bash rebuild.sh`. Its first line, `#!/usr/bin/env bash`, names the
program that runs it; the rest are the lines of the lecture, pasted, from
the archive's address to the count: `curl -fsS -o` fetches the `.gz`
(`-f` fails on an error page, `-sS` prints only errors),
`shasum -a 256 -c jul95.sha256` compares it with the checksum kept from the
first download and prints `data/raw/jul95.log.gz: OK`, `gzip -dc` unpacks
it, the tally by day and hour goes into `results/per_hour.txt` and its last
line is printed. After `rm -r data results` one command makes everything
again; two runs give the same 15 242 bytes and the same SHA-256
(`11f0a718…22a00b1e`). macOS pads the counts of `uniq -c` with fewer spaces,
so across systems the line `14926 13/Jul/1995:09` is compared, not the
checksum of the file.

Every program ends by handing the shell a number, its exit status: 0 for
success, another number for "no" or a failure; `$?` holds the last one.
`grep -c` prints `0` and ends with 1 when it found no line, as for
`31/Jul/1995`. Without `set -e` a script runs every line and reports the
status of its last one: with the address wrong (`Jul96`), `curl` reports
error 22 (the server answered 404), the old file passes the checksum line
(it is the July file of the run before), is unpacked and counted, and the
script ends with 0, a result that looks right and was not made by this run.
With `set -e` as line 2 the script stops at `curl` and ends with 22. The
exit status of a pipe is that of its last program, so `set -e` does not see
a failure in the middle of one; `set -o pipefail` makes the pipe's status
that of the last stage that failed.

`set -e` stops at a program that says it failed. A download of the wrong
file is no failure: with `Aug95` in the address, `set -e` as line 2 and no
`shasum` line, every program ends with 0, and the script prints
`6321 31/Aug/1995:11`, the busiest hour of August, from a file named
`jul95.log`. With the `shasum` line it prints
`data/raw/jul95.log.gz: FAILED` and
`shasum: WARNING: 1 computed checksum did NOT match`, ends with 1, and no
count is printed. Both lines are needed: without `set -e` the same
script prints FAILED and then the August count, and ends with 0.
`ScriptRun` shows the twelve ways of the script (three addresses, with and
without `set -e`, with and without the `shasum` line), each line with its
exit status, from runs recorded on 31 December 2026 in a folder left by one
good run; the four of the lecture are Jul96 without and with `set -e`, then
Aug95 with `set -e`, without and with the `shasum` line.

At CERN a batch job is a shell script. The quick start of CERN's batch
service (`batchdocs.web.cern.ch/local/quick.html`, open without sign-in on
21 December 2026) starts from lxplus.cern.ch, CERN's login computers, and
a submit file whose lines `executable = hello_world.sh`,
`output = output/hello.$(ClusterId).$(ProcId).out` and
`error = error/hello.$(ClusterId).$(ProcId).err` name the script and send
its standard output and standard error into two files; `$(ClusterId)` and
`$(ProcId)` are filled in by the batch system with the numbers of the job.
A job is a script run with nobody watching; the batch system is a queue
that runs the jobs on many computers as they become free.
What comes back is its exit status and its two streams.

`TallyChart` on slide 59 draws the 662 hour rows of the tally by day and
hour, one row at a time under the cursor, and the same file counted by day
(28 days) and by hour of the day (24 hours); each tally has one row more,
the broken last line, and its counts add up to 1 891 715. By day and hour:
day and night; the weekends of 8–9, 15–16 and 22–23 July lowest, 35 267 to
47 854 requests a day; 13 July, a Thursday, the busiest day (134 203), its
09:00 hour 5.2 times the mean hour. Against the same hour on the other 19
weekdays, 13 July has 2.8 times the requests at 07:00, 3.5 at 08:00, 3.9 at
09:00 and 2.4 at 10:00: the rise starts before the lift-off of 09:41:55,
which the button "lift-off" marks. The log shows when people came, not why;
the time of the launch is NASA's. The answer: 14 926 of 1 891 714
requests, 13 July 1995, 09:00–10:00 on the server's clock (`-0400`),
13:00–14:00 UTC, found among 1 891 715 lines read, and made again by
`bash rebuild.sh`.

??? info "For the lecturer"

    **Before the lecture:** the terminal in `nasa-log`, with `README.md`,
    `jul95.sha256` and `data/raw/jul95.log.gz` and `jul95.log` in place
    (`results` empty). The prepared `rebuild.sh` (with `set -e` as its second
    line) waits in the home folder, outside `nasa-log`, because slides 9 and
    14 list the folder without it; slide 51 copies it in. Run it once in an
    empty scratch folder in the room to try the network: slides 52 and 53 download 20.7 MB each. If the network fails,
    read both from their recorded output and run the script with the `curl`
    line commented out. Run the student's prompt on the room's own chat
    tools (the recorded runs used no chat
    product, and another tool may answer otherwise)
    and replace the machine's rows of slides 29, 43 and 44 if the answers
    differ. Open `batchdocs.web.cern.ch/local/quick.html` and copy the
    three lines of slide 58 from it.

    **Props for slide 33:** the 24 slips, every 1529th line of the 36 707
    requests of 13 July 08:00–10:59 from the 765th (lines 915 229, 916 758,
    … 950 396 of the file; `lectures/content/data2027/p3_slips.json`),
    printed one whole line across each strip with the two digits of the
    hour in a box between two fold marks, and shuffled. Plain paper; nothing
    to buy. Row 1, about eight students, folds three strips each; if the
    row is shorter, the lecturer folds the strips left over. Expected:
    08: 8, 09: 9, 10: 7.

    **The machine check:** both prompts and all six answers are above, under
    slides 29 and 44; say so if a student asks for the specification.

    **Skip list, in this order** (also as **Skip if late:** in the notes): slide 53 (the second run and the two
    checksums); slide 35 (type `export LC_ALL=C` and go on);
    the "UTC" button of
    slide 40 (read its caption only); the button `-v GET` of `GrepLines`
    (slide 30).

    **Reserve, for an early finish,** shown before the answer slide: For
    the Curious 7 (a tally by status), 3 (the tally in one pass), 2 (the
    sum of a column).

    **A Business School block** can take slides 3–6 and 28–29 (the log,
    the count of one hour, the machine's answer) and the part "A Tally by
    Key" (32–49); slides 21–27 alone are a checksum.

    **Recorded on Linux, to record on both systems before the lecture:**
    the outputs on the slides are GNU coreutils 9.5, GNU grep 3.11 and
    gawk 5.3.0 under `LC_ALL=C`, the programs Git Bash also ships; the
    prompts (slide 9), the macOS error messages (slide 15) and the folder
    `/Users/you` follow the form recorded earlier on a Mac.
    To record in zsh on macOS and in Git Bash: the order of the four
    letters of slide 35 before and after `export LC_ALL=C` (the slide's
    output is GNU `sort` on Linux and says so; macOS may give the byte
    order in both cases, *to check*); the runs of slide 56
    with their messages (`shasum`'s warning line); the padding of `wc` and
    `uniq -c`; the line of `gzip -tv`; `xxd`'s offset column; whether a
    plain `sort` of the tally gives the same three lines; whether macOS
    `cut` ends the broken last line with a line end (`cut … | wc -l` = 1 891 715);
    what `grep`, `cut`, `sort` and `awk` do on the 8 lines with bytes
    above 127 without `LC_ALL=C`; how macOS `awk` prints 38 695 973 491;
    `shasum -a 256` in Git Bash (Git for Windows 2.56.1 ships
    `usr/bin/core_perl/shasum`, `perl.exe` and `etc/profile.d/perlbin.sh`,
    which puts that folder on `PATH`; not yet run on Windows); the seconds
    of the pipelines of slides 36, 39 and 51 (0.37 s on Linux, 16 cores,
    with `LC_ALL=C`; 1.1 s without).

## Check yourself

1. The last 8 bytes have no byte 0A.
2. `uniq -c` counts runs of equal neighbouring lines.
3. The text `404` also stands in sizes and paths.
4. 13:41:55.
5. 0.
6. Two characters swapped.

## Paired seminar

[Seminar 3 · Command Line](../seminars/seminar_03.md): a shell on every
laptop; the July and August logs fetched with `curl`; ten lines counted by
hand, by a tally and by a checksum; the whole log checked and read at both
ends; the busiest minute and the 404 replies per day, each a tally grown
stage by stage; one script with `set -e`; then a problem: for how long
was the server silent in August 1995?
