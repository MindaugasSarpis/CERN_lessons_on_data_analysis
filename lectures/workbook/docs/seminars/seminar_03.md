# Seminar 3 · Command Line

**Paired lecture:** 03 The Command Line · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** For how long was the server silent in August 1995, and how is a silence found in a file that only records what happened?

Everything is typed in the terminal of VS Code: zsh on macOS, Git Bash on
Windows (bash in WSL2); the lines are the same in all three. A line that
starts with `$` is typed without the `$` (a Mac shows `%`); every other
line is what comes back; `...` stands for lines left out.

**If time runs short:** leave out section 8 (status 404 per day); the script of section 9 then makes the count by minute only.

??? info "Before the session"
    - **Room:** internet for two downloads per laptop, 20.7 MB and 16.6 MB,
      and for Git (section 1; on a Mac without it, Apple's developer tools,
      a large download that runs in the background);
      about 400 MB of free disk per laptop. Test the address below from the
      room the day before. Each pair needs one chat tool for section 7 and
      Part 3, the one they use.
    - **No file is handed out.** Both logs are fetched in section 3 from the
      Internet Traffic Archive:
        - `https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz`, every
          request to the web server of NASA's Kennedy Space Center from 1 to
          28 July 1995;
        - `https://ita.ee.lbl.gov/traces/NASA_access_log_Aug95.gz`, August
          1995, for Part 3.
    - **Terms**, from the archive's page
      (`https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html`): "The traces
      may be freely redistributed." and "Please do not however attempt any
      analysis beyond general traffic patterns." This page counts by time
      and status only, never by host. Collected by Jim Dumoulin (Kennedy
      Space Center), contributed by Martin Arlitt and Carey Williamson
      (University of Saskatchewan).
    - **The numbers** come from runs on 21 and 22 December 2026 with the GNU tools
      (coreutils 9.5, grep 3.11, gawk 5.3) under `LC_ALL=C`, the tools Git
      Bash has. The tools of macOS pad the numbers of `wc` and `uniq -c` with
      other numbers of spaces. The archive's files have not changed since
      1995.
    - **Keys** are written for Windows, macOS in brackets.

??? note "For the lecturer"
    If the archive does not answer in the room, or thirty downloads at once
    stall: serve your own copies of the two `.gz` files on the room's
    network. In the folder that holds them, on your laptop:

    ```text
    $ python -m http.server 8000
    Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
    ```

    The room types the same `curl` line with `http://<your address>:8000/`
    in place of `https://ita.ee.lbl.gov/traces/`. A USB stick is the last
    resort. The traces may be freely redistributed; whatever the address,
    section 6 checks each copy against the SHA-256 on this page.

---

## Part 1 · Set up { #part-1 }

### 1. A shell on every laptop { #shell }

<!-- 0:00 · 5 min -->

The **terminal** is the window; the **shell** is the program in it that reads each typed line.

=== "macOS"

    zsh is built in. Git, for Seminar 5, comes with Apple's command line
    developer tools.

    1. Open VS Code, with no folder. Command Palette, `Cmd+Shift+P`:
       `Terminal: Select Default Profile`, **zsh**; then
       `Terminal: Create New Terminal`.
    2. Type `git --version`. A version: Git is there. If macOS offers to
       install the command line developer tools, press **Install**, agree to
       the licence and go on with the page: they download in the
       background, and today does not need them.

=== "Windows"

    Git Bash comes with Git.

    1. `Start`, type `PowerShell`, `Enter`, and install Git; answer **Yes**
       if Windows asks. Then close PowerShell.

        ```text
        $ winget install --id Git.Git -e
        ...
        Successfully installed
        ```

    2. Open VS Code, with no folder. Command Palette, `Ctrl+Shift+P`:
       `Terminal: Select Default Profile`, **Git Bash**; then
       `Terminal: Create New Terminal`.

```text
$ echo $SHELL
/bin/zsh
```

Git Bash prints `/usr/bin/bash`.

**Check:** `echo $SHELL` ends in `zsh` or `bash`.

!!! warning "No **Yes** from Windows, or no Git Bash in the list"
    A managed laptop: the student pairs with a neighbour today. The
    [Setup](../setup.md#shell) page has the same steps for later.

### 2. A folder for today { #folder }

<!-- 0:05 · 3 min -->

The shell works in one folder at a time; a new terminal starts in the home folder.

```text
$ mkdir -p log-seminar/data/raw log-seminar/results
$ cd log-seminar
$ export LC_ALL=C
$ pwd
/Users/.../log-seminar
$ ls
data  results
```

`export LC_ALL=C` makes `sort` and `grep` compare bytes, the same on every
system; it lasts until the terminal is closed. Git Bash shows the path as
`/c/Users/.../log-seminar`. Then **File > Open Folder...** > `log-seminar` >
**Open**, **Yes, I trust the authors**, and a new terminal; type
`export LC_ALL=C` again in it.

**Check:** `pwd` ends in `log-seminar`.

### 3. The two logs, fetched now { #fetch }

<!-- 0:08 · 4 min -->

`curl` downloads an address; `-o` names the file it writes; `-fsS` makes it quiet but for errors.

```text
$ curl -fsS -o data/raw/jul95.log.gz https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz
$ curl -fsS -o data/raw/aug95.log.gz https://ita.ee.lbl.gov/traces/NASA_access_log_Aug95.gz
$ wc -c data/raw/*.gz
16633316 data/raw/aug95.log.gz
20676672 data/raw/jul95.log.gz
37309988 total
```

**Check:** these two sizes. A failing network shows here, at minute 10: then "For the lecturer" above.

### 4. Ten lines in a file { #ten }

<!-- 0:12 · 3 min -->

The first ten lines of the July log, for counting by eye.

1. In VS Code, a new file `data/raw/ten.log` (Explorer, right-click `raw`,
   **New File...**). Paste the ten lines and end the last with `Enter`.

    ```text
    199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] "GET /history/apollo/ HTTP/1.0" 200 6245
    unicomp6.unicomp.net - - [01/Jul/1995:00:00:06 -0400] "GET /shuttle/countdown/ HTTP/1.0" 200 3985
    199.120.110.21 - - [01/Jul/1995:00:00:09 -0400] "GET /shuttle/missions/sts-73/mission-sts-73.html HTTP/1.0" 200 4085
    burger.letters.com - - [01/Jul/1995:00:00:11 -0400] "GET /shuttle/countdown/liftoff.html HTTP/1.0" 304 0
    199.120.110.21 - - [01/Jul/1995:00:00:11 -0400] "GET /shuttle/missions/sts-73/sts-73-patch-small.gif HTTP/1.0" 200 4179
    burger.letters.com - - [01/Jul/1995:00:00:12 -0400] "GET /images/NASA-logosmall.gif HTTP/1.0" 304 0
    burger.letters.com - - [01/Jul/1995:00:00:12 -0400] "GET /shuttle/countdown/video/livevideo.gif HTTP/1.0" 200 0
    205.212.115.106 - - [01/Jul/1995:00:00:12 -0400] "GET /shuttle/countdown/countdown.html HTTP/1.0" 200 3985
    d104.aa.net - - [01/Jul/1995:00:00:13 -0400] "GET /shuttle/countdown/ HTTP/1.0" 200 3985
    129.94.144.152 - - [01/Jul/1995:00:00:13 -0400] "GET / HTTP/1.0" 200 7074
    ```

2. Windows: the status bar at the bottom right must say `LF`; if it says
   `CRLF`, click it, choose `LF`, save.

```text
$ wc -l data/raw/ten.log
10 data/raw/ten.log
```

**Check:** 10 lines.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs sections 5 to 9 from this page; the room types along.

### 5. Ten lines counted by hand, by a tally and by a checksum { #by-hand }

<!-- 0:15 · 7 min -->

A small case that can be checked by eye comes before the whole file.

```text
$ wc -c data/raw/ten.log
1009 data/raw/ten.log
$ cut -d' ' -f9 data/raw/ten.log | sort | uniq -c
      8 200
      2 304
$ shasum -a 256 data/raw/ten.log
ea1a8daade33df6047298752bec719b3498f2a0b7988117412c45703b50aca74  data/raw/ten.log
```

Count the 200s and the 304s in the ten lines above by eye: 8 and 2.

**Notice:** whoever reads other digits has one character different among the 1009, or `CRLF` line ends (1019 bytes).

**Ask the room:** why field 9, and will it be the status on every line of the whole log?

??? note "Answer"
    `cut -d' '` splits at every space; the status is the ninth piece when
    the request in quotes has exactly two spaces (`GET /path HTTP/1.0`).
    A request with a space more, or none, moves it; the last line of the
    log has no status at all (section 6).

### 6. The whole log: check the copy, unpack it, read both ends, count { #whole }

<!-- 0:22 · 8 min -->

Before any result: the file's checksum, its size, its two ends and its number of lines.

1. Is the `.gz` whole, and is it the archive's file? The archive's July
   file has the SHA-256 `199109ed0f273e095da6ccd5fc9dc4cd8bb58daa06d62135e62090fea9d27488`.

    ```text
    $ gzip -tv data/raw/jul95.log.gz
    data/raw/jul95.log.gz:	 OK
    $ shasum -a 256 data/raw/jul95.log.gz
    199109ed0f273e095da6ccd5fc9dc4cd8bb58daa06d62135e62090fea9d27488  data/raw/jul95.log.gz
    ```

    The same digits: keep them in a file, which `-c` compares with the
    `.gz` from now on.

    ```text
    $ shasum -a 256 data/raw/jul95.log.gz > jul95.sha256
    $ shasum -a 256 -c jul95.sha256
    data/raw/jul95.log.gz: OK
    ```

2. Unpack it beside the `.gz`, which stays as it arrived.

    ```text
    $ gzip -dc data/raw/jul95.log.gz > data/raw/jul95.log
    $ wc -c data/raw/jul95.log
    205242368 data/raw/jul95.log
    $ wc -l data/raw/jul95.log
    1891714 data/raw/jul95.log
    ```

3. Both ends.

    ```text
    $ head -n 1 data/raw/jul95.log
    199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] "GET /history/apollo/ HTTP/1.0" 200 6245
    $ tail -n 2 data/raw/jul95.log
    tornado.umd.edu - - [28/Jul/1995:13:32:25 -0400] "GET /shuttle/missions/sts-74/sts-74-patch-small.gif HTTP/1.0" 200 5494
    alyssa.p
    $ tail -c 12 data/raw/jul95.log | xxd
    00000000: 3439 340a 616c 7973 7361 2e70            494.alyssa.p
    ```

    zsh marks the missing line end after `alyssa.p` with a `%`.

**Notice:** the archive says 31 days; the file has 27 days and 14 hours, and ends in the middle of a line: `wc -l` counts the `0a` bytes, 1 891 714, and not the piece after the last.

**Ask the room:** 205 242 368 ÷ 1 891 714: how long is a line on average?

??? note "Answer"
    108.5 bytes, the line end included. Line 1 above is 87 bytes with
    its `0a`.

### 7. The busiest minute of the month: a tally grown stage by stage { #minute }

<!-- 0:30 · 12 min -->

Count by a key; then check the counts against the lines read, and the rows against the calendar.

1. The key: field 4, characters 2 to 18, day and minute. One stage more each time.

    ```text
    $ cut -d' ' -f4 data/raw/jul95.log | head -n 3
    [01/Jul/1995:00:00:01
    [01/Jul/1995:00:00:06
    [01/Jul/1995:00:00:09
    $ cut -d' ' -f4 data/raw/jul95.log | cut -c2-18 | head -n 3
    01/Jul/1995:00:00
    01/Jul/1995:00:00
    01/Jul/1995:00:00
    $ cut -d' ' -f4 data/raw/jul95.log | cut -c2-18 | sort | uniq -c | head -n 3
         42 01/Jul/1995:00:00
         61 01/Jul/1995:00:01
         57 01/Jul/1995:00:02
    ```

2. Largest last, and the number of rows.

    ```text
    $ cut -d' ' -f4 data/raw/jul95.log | cut -c2-18 | sort | uniq -c | sort -n | tail -n 3
        337 13/Jul/1995:09:13
        342 13/Jul/1995:09:34
        405 13/Jul/1995:09:49
    $ cut -d' ' -f4 data/raw/jul95.log | cut -c2-18 | sort | uniq -c | wc -l
    39532
    $ cut -d' ' -f4 data/raw/jul95.log | cut -c2-18 | sort | uniq -c | grep -v Jul
          1 lyssa.p
    ```

3. A second count of the top row, by another tool.

    ```text
    $ grep -c '13/Jul/1995:09:49' data/raw/jul95.log
    405
    ```

4. **Live:** type into the chat tool "Which minute had the most requests?
   One command for the terminal." with lines 1 and 2 of the log
   pasted under it. Paste its line into the terminal and run it.

**Notice:** 39 532 rows: 39 531 minutes and one row that is no minute, `lyssa.p`. A line that answers with a minute of the day (`cut -c14-18`) prints `2347 14:21`: a different question, also right.

**Ask the room:** from 1 July 00:00 to 28 July 13:32 there are 27 × 1440 + 813 = 39 693 minutes. The tally has 39 531. Where are the other 162, and which row shows them?

??? note "Answer"
    No row shows them: a tally has a row only for a key that occurs. 162
    minutes had no request (the fewest that did: `1 01/Jul/1995:12:40`).
    A missing minute is found by comparing the rows with the calendar.

### 8. Status 404 per day: what a filter keeps { #filter }

<!-- 0:42 · 8 min -->

Every filter drops lines: count what it kept, and compare a count with the size of its day.

```text
$ grep -c '" 404 ' data/raw/jul95.log
10845
$ grep '" 404 ' data/raw/jul95.log | cut -d' ' -f4 | cut -c2-3 | sort | uniq -c | sort -n | tail -n 3
    570 07
    639 19
    640 06
$ grep '" 404 ' data/raw/jul95.log | cut -d' ' -f4 | cut -c2-3 | sort | uniq -c | wc -l
28
$ cut -d' ' -f4 data/raw/jul95.log | cut -c2-3 | sort | uniq -c | sort -n | tail -n 2
 100960 06
 134203 13
$ cut -d' ' -f4 data/raw/jul95.log | cut -c2-3 | sort | uniq -c | wc -l
29
$ awk 'BEGIN {print 640 / 100960}'
0.00633914
```

404 is the reply "not found". The quotes in `'" 404 '` keep it to the status, not a size or a path with 404 in it.

**Notice:** 28 rows where the tally of all lines by day has 29: `grep` passed on only lines with the text, and the piece (`ly`) is gone.

**Ask the room:** 6 July has the most 404 replies, 640 of 100 960 requests; 13 July, the busiest day, has 532 of 134 203. Which day has the larger share?

??? note "Answer"
    6 July: 0.63% against 0.40% (`awk 'BEGIN {print 532 / 134203}'`
    prints `0.00396414`). The largest count and the largest share are
    different questions.

### 9. One script from the address to the two counts { #script }

<!-- 0:50 · 11 min -->

The lines of sections 6 to 8 in one file; a run that fails must say so.

1. A new file `rebuild.sh` in `log-seminar` (Windows: `LF` in the status
   bar), with:

    ```bash
    #!/usr/bin/env bash
    set -e
    export LC_ALL=C
    mkdir -p data/raw results
    curl -fsS -o data/raw/jul95.log.gz https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz
    shasum -a 256 -c jul95.sha256
    gzip -dc data/raw/jul95.log.gz > data/raw/jul95.log
    cut -d' ' -f4 data/raw/jul95.log | cut -c2-18 | sort | uniq -c | sort -n > results/per_minute.txt
    grep '" 404 ' data/raw/jul95.log | cut -d' ' -f4 | cut -c2-3 | sort | uniq -c | sort -n > results/404_per_day.txt
    tail -n 1 results/per_minute.txt
    tail -n 1 results/404_per_day.txt
    ```

2. Run it, read its exit status, and the checksum of one result; then run
   it again and compare.

    ```text
    $ bash rebuild.sh
    data/raw/jul95.log.gz: OK
        405 13/Jul/1995:09:49
        640 06
    $ echo $?
    0
    $ shasum -a 256 results/per_minute.txt
    dd55ff842c79616b7867c3bab6bb9e6d70344b76dfcaf94172eb7b465a27b02b  results/per_minute.txt
    $ bash rebuild.sh
    ...
    $ shasum -a 256 results/per_minute.txt
    dd55ff842c79616b7867c3bab6bb9e6d70344b76dfcaf94172eb7b465a27b02b  results/per_minute.txt
    ```

**Notice:** the script downloads the file again; the numbers and the 64 digits do not change. On a Mac the digits differ from these (`uniq -c` pads with fewer spaces) and stay the same from run to run.

**Ask the room:** delete `set -e`, change `Jul95` in the address to `Jul96`, run. What is printed, and what is `$?`? Then with `set -e` back and `Aug95` in the address?

??? note "Answer"
    ```text
    $ bash rebuild.sh
    curl: (22) The requested URL returned error: 404
    data/raw/jul95.log.gz: OK
        405 13/Jul/1995:09:49
        640 06
    $ echo $?
    0
    ```

    The download failed, and the script counted the old file and said 0.
    With `set -e` it stops at `curl` and `echo $?` prints `22`. With
    `Aug95` the download succeeds, and the checksum line stops the script:

    ```text
    $ bash rebuild.sh
    data/raw/jul95.log.gz: FAILED
    shasum: WARNING: 1 computed checksum did NOT match
    $ echo $?
    1
    ```

    Put the address back and run once more: `jul95.log.gz` now holds August.

### 10. Library card { #card }

<!-- 1:01 · 2 min -->

| Call | What it does |
|--|--|
| `pwd`, `ls`, `cd log-seminar` | where am I; what is here; go into a folder |
| `mkdir -p data/raw results` | make folders, with the ones on the way |
| `export LC_ALL=C` | compare bytes, the same on every system, until the terminal closes |
| `curl -fsS -o FILE ADDRESS` | download; quiet but for errors; fail on a missing file |
| `gzip -tv FILE.gz`, `gzip -dc FILE.gz > FILE` | test a packed file; unpack it, keeping the `.gz` |
| `shasum -a 256 FILE`, `shasum -a 256 -c FILE.sha256` | the file's 64-digit checksum; compare files with the checksums kept in `FILE.sha256` |
| `head -n 3`, `tail -n 2`, `tail -c 12` | the first lines, the last lines, the last bytes |
| `wc -l`, `wc -c` | count the line ends; count the bytes |
| `xxd` | the bytes, two hexadecimal digits each |
| `cut -d' ' -f4`, `cut -c2-18` | the 4th piece between spaces; characters 2 to 18 |
| `sort`, `sort -n` | sort as text; sort as numbers |
| `uniq`, `uniq -c` | drop repeated neighbours; count them |
| `grep TEXT`, `grep -c`, `grep -v`, `grep -n` | lines with the text; their count; lines without it; with line numbers |
| `awk 'BEGIN {print 640 / 100960}'` | a division |
| <code>A &#124; B</code>, `> FILE` | the output of A into B; into a file |
| `bash rebuild.sh`, `set -e`, `echo $?` | run a script; stop at the first error; the last exit status |

---

## Part 3 · The problem { #part-3 }

### 11. For how long was the server silent in August 1995? { #problem }

<!-- 1:03 · 45 min -->

The August log, fetched in section 3: same archive, same terms,
`https://ita.ee.lbl.gov/traces/NASA_access_log_Aug95.gz`, 16 633 316 bytes
packed, SHA-256 `14995aed0ba4558ab832613ebea9a3ef2d87cb4297fc67f5694e0032bbb6b788`.
Work in pairs; any tools, an LLM too; the answer comes from the shell.

1. **Predict**, before any command: August has 31 days. How many rows will
   a tally by day have, and how many a tally by day and hour? One reason.
2. **Solve.** The first and the last hour without a line; the two lines on
   either side of the silence; its length.
3. **Check the machine's work.**
    - **Verify**, the result against its specification:
        - By hand: 31 × 24 = 744 hours. How many rows does the tally by day
          and hour have, and how many are missing?
        - The two lines: print them by their line numbers and read their
          times.
        - The counts of the tally added, against `wc -l`.
    - **Validate**, the specification against the question:
      do hours without a line mean a silent server? After solving, compare
      with the one sentence on the archive's page about this silence.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in**, in today's folder:
    - `rebuild.sh`, from the address to the answer, which it prints;
    - one result line, the two times and the number of hours without a
      line, on the board;
    - `AI_USE.md`, a new file, with the entry of step 3: four lines, which
      begin `- Tool:`, `- Predicted:`, `- Verified:`, `- Validated:`.

    No `environment.yml`: nothing is installed today.

??? tip "Hint 1"
    A tally shows the keys that are there. Count its rows (`wc -l`) and
    compare with the calendar.

??? tip "Hint 2"
    The hours of each day: tally by day and hour (`cut -c2-15`), keep the
    day, tally again. The log is in time order, so `uniq` works without
    `sort` here.

??? tip "Hint 3"
    `grep -n` prints a line with its number; `head -n N | tail -n 2`
    prints lines N − 1 and N.

??? note "One solution"
    Unpacked: 167 813 770 bytes, 1 569 898 lines, ending in `0a`; the
    first line on 1 August 00:00:01, the last on 31 August 23:59:53.

    ```text
    $ gzip -dc data/raw/aug95.log.gz > data/raw/aug95.log
    $ cut -d' ' -f4 data/raw/aug95.log | cut -c2-3 | sort | uniq -c | head -n 3
      33996 01
      41388 03
      59557 04
    $ cut -d' ' -f4 data/raw/aug95.log | cut -c2-3 | sort | uniq -c | wc -l
    30
    $ cut -d' ' -f4 data/raw/aug95.log | cut -c2-15 | sort | uniq -c | wc -l
    707
    $ cut -d' ' -f4 data/raw/aug95.log | cut -c2-15 | uniq | cut -c1-2 | uniq -c | grep -v ' 24 '
         15 01
         20 03
    $ grep -n '03/Aug/1995' data/raw/aug95.log | head -n 1
    33997:n1031657.ksc.nasa.gov - - [03/Aug/1995:04:36:13 -0400] "GET /ksc.html HTTP/1.0" 200 7280
    $ head -n 33997 data/raw/aug95.log | tail -n 2
    192.94.94.33 - - [01/Aug/1995:14:52:01 -0400] "GET /shuttle/countdown/video/livevideo.jpeg HTTP/1.0" 200 40960
    n1031657.ksc.nasa.gov - - [03/Aug/1995:04:36:13 -0400] "GET /ksc.html HTTP/1.0" 200 7280
    ```

    30 day rows: no 2 August. 744 − 707 = 37 hours without a line: 1 August
    has hours 00 to 14 (15), 3 August hours 04 to 23 (20). The first hour
    without a line is 1 August 15:00, the last 3 August 03:00. The silence:
    from 01/Aug/1995:14:52:01 to 03/Aug/1995:04:36:13, 37 hours, 44
    minutes and 12 seconds. The 707 counts add up to 1 569 898, every line.

    The script:

    ```bash
    #!/usr/bin/env bash
    set -e
    export LC_ALL=C
    mkdir -p data/raw results
    curl -fsS -o data/raw/aug95.log.gz https://ita.ee.lbl.gov/traces/NASA_access_log_Aug95.gz
    gzip -dc data/raw/aug95.log.gz > data/raw/aug95.log
    cut -d' ' -f4 data/raw/aug95.log | cut -c2-15 | sort | uniq -c > results/aug_per_hour.txt
    wc -l < results/aug_per_hour.txt
    cut -d' ' -f4 data/raw/aug95.log | cut -c2-15 | uniq | cut -c1-2 | uniq -c | grep -v ' 24 '
    n=$(grep -n '03/Aug/1995' data/raw/aug95.log | head -n 1 | cut -d: -f1)
    head -n "$n" data/raw/aug95.log | tail -n 2 | cut -d' ' -f4
    ```

    ```text
    $ bash rebuild.sh
    707
         15 01
         20 03
    [01/Aug/1995:14:52:01
    [03/Aug/1995:04:36:13
    ```

    `results/aug_per_hour.txt` has the SHA-256
    `1e0d8bd041d1055d2bc211dac0a7ded9a8736f6a32fa0de91a19146f5109e58e` on
    every run in Git Bash. macOS pads the counts with fewer spaces (and the
    `707`), so its 64 digits differ, the same on every run.

    The archive's page: "Note that from 01/Aug/1995:14:52:01 until
    03/Aug/1995:04:36:13 there are no accesses recorded, as the Web server
    was shut down, due to Hurricane Erin."

**With your own project data:** for your data file, its bytes, lines, first and last line and SHA-256 in the README, and a `rebuild.sh` whose first lines fetch or name the file and print those numbers.

---

## Part 4 · Show and discuss { #part-4 }

### 12. Two pairs at the projector { #discuss }

<!-- 1:48 · 12 min -->

Two pairs show their `rebuild.sh` and its output.

**Ask the room:** what did the tally show, and what did it not?

??? note "Answer"
    It showed the 707 hours that have lines. The 37 without a line have no
    row; they were found by comparing the rows with 31 × 24 = 744.

**Ask the room:** which number did you expect before the command ran, and which surprised you?

??? note "Answer"
    Usually 31 day rows and 744 hour rows were expected. Whoever predicted
    fewer had a reason, and could say what the silence would look like
    before seeing it.

**Ask the room:** the archive's page describes its own files. What does it get wrong?

??? note "Answer"
    Quoted as written on the page (17 December 2026), against the files:

    | The page | The file |
    |--|--|
    | "Jul 01 to Jul 31, ASCII format, 20.7 MB gzip compressed" | 1 July 00:00:01 to 28 July 13:32:25 |
    | "Aug 04 to Aug 31, ASCII format, 21.8 MB gzip compressed" | from 1 August 00:00:01; 16 633 316 bytes, 16.6 MB |
    | "through 23:59:59 Agust 31, 1995, a total of 7 days" | 31 days, 2 of them silent in part |
    | "In this two week period there were 3,461,612 requests." | the count is right, 1 891 714 + 1 569 898; the period is two months |
    | timestamp "DAY MON DD HH:MM:SS YYYY" | `[01/Jul/1995:00:00:01 -0400]` |

A silence is found by comparing the rows of a tally with the calendar: a file records only what happened.

---

## Aims practised

- 📁 **Efficient work with data and files:** 205 MB read by a line of
  small tools, without opening it in an editor; a file's size, ends and
  line count read before any result.
- ♻️ **Reproducibility:** `rebuild.sh` from the address to the answer, the
  same SHA-256 on every run; `set -e` makes a failed step stop the run.
- ⚙️ **Automation:** the lines typed once in the terminal, kept in a script
  and run again with one command.
- 🔧 **Tool-agnosticism:** the same lines in zsh, Git Bash and bash, with
  `LC_ALL=C`; a chat tool's line checked by a second count.
