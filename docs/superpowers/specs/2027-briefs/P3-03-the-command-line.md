# P3 · The Command Line: build brief

Date: 17 December 2026, revised the same day after the critics' review (27
issues; what was done with each is in section 9), and again in the
cross-course coherence pass of the same day (eight rules shared by all
briefs; what changed here is in section 10). Branch `ff2027`. Planning
only: this file changes no deck, page, component or script. It is written
from `docs/superpowers/specs/2026-12-17-course-2027-build-design.md` ("the
design") and `docs/style-guide.md`; where they and this brief disagree, they
hold, except for the decisions listed next.

Marks on numbers: **(c)** = computed on 17 Dec 2026 from the file fetched
that day at its public address (the `.gz` with the SHA-256 of the table
below), with GNU coreutils, GNU grep 3.11 and gawk 5.3.0 on Linux under
`LC_ALL=C`; the numbers of the first draft were checked a second time in
Python, the numbers added in the revision were computed from the same
`.gz`; **read** = read on the named page on 17 Dec 2026; *verify* = from
memory or a published value, with the source to check; *at build* =
recorded from a real run in zsh on macOS and in Git Bash when the deck is
built. A number on a slide or in a note carries one of these marks in this
brief.

## 0. Decisions taken in this brief

1. **The file is not what the design assumed, and the lecture uses that.**
   `wc -l` prints 1 891 714 **(c)**, not 1 891 715: the file ends with 8
   bytes, `alyssa.p`, that have no byte 0A. A program that reads lines
   finds 1 891 715. The archive's page says the log runs to 31 July; the
   last whole line is stamped 28 July, 13:32:25 **(c)**. Both facts are
   found on the slides with `tail` and `wc`. How this file marks what it
   does not know: `-` for a size, and nothing at all for its own end.
2. **The opening number is one hour of one day**: 13 July 1995,
   09:00–10:00 on the server's clock, 14 926 requests **(c)**, the most of
   the 662 hours in the file. Space Shuttle Discovery (STS-70) lifted off
   from Kennedy Space Center at 09:41:55 that morning (NASA's mission
   page, **read**). The hour of the day with the most requests over the
   month is another number, 14:00–15:00 with 122 479 **(c)**. The lecture
   builds the small tally (24 hours of the day) first and then changes one
   stage to get the 662 hours of the file.
3. **The machine check turns on those two readings of one prompt.** "Which
   hour had the most requests?" has two right answers, 14 (122 479) and
   13 July 09 (14 926). What the tools return is recorded at build; the
   slides show the check, not a failure.
4. **The tallies have 25 and 663 rows, not 24 and 662**: the piece
   `alyssa.p` is passed on by `cut` and gets a row of its own **(c)**. The
   design's `PipeStages` numbers ("24 after `uniq -c`") change accordingly.
5. **`grep` comes before the tally, `awk` after the machine check.** The
   opening number is first counted alone (`grep -c`, 14 926), and the
   machine's answer stands right beside it (slide 31); then every hour is
   counted (the tally), and the check of the machine's line stands where
   its checking numbers exist (slide 43). `awk` and the share of requests
   close the third part and hand over "the shell's limit".
6. **No tally by host, anywhere.** The archive asks: "Please do not however
   attempt any analysis beyond general traffic patterns." Deck, demos and
   seminar count by hour, minute, day, status and size only. Lines are
   shown verbatim ("The traces may be freely redistributed").
7. **The CERN address is the batch service's quick start**,
   `https://batchdocs.web.cern.ch/local/quick.html` (200 without sign-in on
   17 Dec 2026). `https://lxplusdoc.web.cern.ch/` redirected to CERN's
   sign-in page that day and cannot stand on a slide.
8. **The file is saved under a short name**, `data/raw/jul95.log`, so the
   pipeline of `rebuild.sh` fits one line of 86 characters. The README
   keeps the archive's name, `NASA_access_log_Jul95.gz`.
9. **`TextBytes` (P1's new component) carries the checksum by hand**, on
   line 1 of the log. No fourth new component, but the component changes:
   a sum mode, presets, the readout label as a prop, and one line-end rule
   for both decks: the line end is a cell and is in the sum (3.5 and
   section 8).
10. **Four parts, not the design's three.** The design's second part (47
    min; 57 in the first draft) is split into "One **Filter** at a Time"
    and "A **Tally** by Key", and the checksum moves out of the last part
    into the second, behind the slide that shows the file's bytes. The
    last part keeps the script, its exit status, CERN, the figure, the
    answer and the recap: 18 min, 7 of them after the last new idea
    (design 6.1: "the last part is the lightest").
11. **The machine check is two slides** (design 6.1, row 10, as revised in
    the coherence pass; P1 has the same form). The machine's answer,
    slide 31, stands beside the hand number where that number first
    exists, `grep -c` and 14 926, at minutes 58–61. The check,
    `part="check"`, slide 43, stands where the checking numbers exist (the
    rows of the tally, the lines read, the clock) at minutes 92–96, 22
    minutes before the last slide. The single check of the critics'
    revision, at minute 91, is gone, and the checksum stays in the second
    part.
12. **`export LC_ALL=C` is typed once, on slide 37, and is a line of
    `rebuild.sh`.** With it every program compares bytes: 8 lines of the
    file hold bytes above 127, the order of `sort` is the same on every
    system, and `sort` is about three times faster (0.4 s against 1.1 s
    for the tally by day and hour, Linux, 16 cores **(c)**; Git Bash *at
    build*). Every output on the slides is recorded with it set.
13. **Two words, one meaning each.** A **request** is a whole line of the
    file, ended by a byte 0A: 1 891 714. **Lines read** are what a program
    that reads lines receives: 1 891 715, the requests and the piece.
    Shares are of requests. From slide 23 on, no slide writes "lines" for
    1 891 714.
14. **Every title carries one bolded keyword**, in the form of the P1
    brief and of every 2026 deck: the last plain word of the title
    (`# Read the Two Ends of a **File**`); where a title ends in a command,
    the keyword before it (`` # Count the Lines and **Bytes**: `wc` ``). A
    section slide bolds the word that the Recap row repeats. Since the
    coherence pass this is the shared manifest brief's rule for every
    deck.

## 1. Header

| | |
|--|--|
| Week, title | P3 · The Command Line |
| Slug | `03-the-command-line` |
| Source file | `lectures/content/slides/03_The_Command_Line.md` (to be confirmed by the shared manifest brief; the 2026 files `03_How_Computers_Work.md` and `04_Command_Line_and_Files.md` move to the archive prefix first) |
| Manifest keys | `"style": 2027`, `"timing": "notes"`; no `split` |
| Cover | `layout: cover`, `title: "The Command Line"`, `aims: [tool-agnosticism, automation, reproducibility]`; no `python:` block (the deck has no runner) |
| Parts | The **Shell** (21.5 min) · One **Filter** at a Time (34 min, the machine's answer inside) · A **Tally** by Key (35 min, the machine's check inside) · **Repeatable** (18 min) |
| Main path | 54 slides, 118 min by the notes on the shared timing convention (front 9.5 + 21.5 + 34 + 35 + 18; section 7.1) |
| Clips | none |
| A Business School block can take | slides 3–6 (the log), 30–31 (the count of one hour, the machine's answer) and the part "A Tally by Key" (34–45, the tally and the check); slides 23–29 alone (a checksum) |
| Skip list, in this order | the last click of slide 47 (the second run and the two checksums); the zone switch of slide 41 (read its table only); the third press of `GrepLines` (slide 32, `-v GET`) |
| Reserve list, for an early finish | For the Curious 7 (a tally by status), 3 (the tally in one pass), 2 (the sum of a column), in this order, shown before the Answer slide |

### 1.1 The data set

Entry for `lectures/content/datasets.json`:

| Field | Value |
|--|--|
| Name | Access log of NASA Kennedy Space Center's web server, July 1995 |
| What | every request the web server answered, one line per request, 1 July 00:00:01 to 28 July 13:32:25 **(c)** |
| Who made it | collected by Jim Dumoulin, Kennedy Space Center; contributed to the Internet Traffic Archive by Martin Arlitt and Carey Williamson, University of Saskatchewan (the archive's page, **read**) |
| Address | page `https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html`; file `https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz` (both 200 on 17 Dec 2026; the page itself links `ftp://`) |
| Terms | the page, verbatim: "The traces may be freely redistributed." and "Please do not however attempt any analysis beyond general traffic patterns." (**read**) |
| Columns | host · two fields that are `-` on every line · time with the zone `-0400` · request in quotes · status · bytes of the reply |
| Size | 1 891 714 requests, one a line, and a piece of 8 bytes; 205 242 368 bytes; 20 676 672 bytes as `.gz` **(c)** |
| How it marks "unknown" | `-` for an unknown reply size, on 19 726 requests **(c)**. Nothing marks the end: the file stops in the middle of a line on 28 July, where its description says 31 July |
| One row, verbatim | `199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] "GET /history/apollo/ HTTP/1.0" 200 6245` |
| Checked | 17 Dec 2026 |

Data script (to write, per design 6.4 and the shared naming rule
`figures/src/pNN_data.py` → `public/data/pNN_*.json`):
`figures/src/p03_data.py`. It fetches
the `.gz` into a cache outside the repository (205 MB is never committed),
checks its SHA-256, and writes `public/data/p03_pipe.json` (`PipeStages`),
`public/data/p03_grep.json` (the twelve lines of `GrepLines`),
`public/data/p03_line1.json` (`TextBytes`), `public/data/p03_slips.json`
and a printable sheet of the 24 slips, and
`public/figures/viz_shell_requests_per_hour.svg`. It prints every number
below. The 40 lines with a colon in the host name are counted in its
printout only; it prints no host name and no count per host.

Every number the slides, demos and notes show:

| Number | Value | Status |
|--|--|--|
| Bytes of the `.gz`; its SHA-256 | 20 676 672; `199109ed0f273e095da6ccd5fc9dc4cd8bb58daa06d62135e62090fea9d27488` | (c) |
| CRC-32 stored in the `.gz` (`gzip -lv`) | `6656c0d8` | (c) |
| Bytes unpacked (`wc -c`) | 205 242 368 (= 50 108 × 4096) | (c) |
| SHA-256 unpacked | `96551161b5bdcaacbc3c17fa108191c478fb35dfe87895c16e34a8f6552bf29a` | (c) |
| Requests: bytes 0A (`wc -l`) | 1 891 714 | (c) |
| Lines read by a line reader (`grep -c ''`, `cut … \| wc -l`) | 1 891 715 | (c) |
| The piece after the last 0A | `alyssa.p`, 8 bytes; `tail -c 12 \| xxd`: `3439 340a 616c 7973 7361 2e70` | (c) |
| Last whole line | `tornado.umd.edu - - [28/Jul/1995:13:32:25 -0400] "GET /shuttle/missions/sts-74/sts-74-patch-small.gif HTTP/1.0" 200 5494` | (c) |
| The last two fields of line 1, `200 6245` | 8 bytes: 50, 48, 48, 32, 54, 50, 52, 53 (hexadecimal 32 30 30 20 36 32 34 35); sum 387 = 1 × 256 + 131 | (c) |
| Line 1 | 86 characters and 0A = 87 bytes; sum of its bytes 5330 = 20 × 256 + 210; with `6246`: 5331, 211; with `6254`: 5330, 210 | (c) |
| Sum of all 205 242 368 bytes | 14 576 371 463; mod 256 = 7 | (c) |
| Bytes per request | mean 108.5 (205 242 368 ÷ 1 891 714); shortest 62, longest 390 | (c) |
| 205 242 368 ÷ 87 | 2 359 108 (the prediction if every line were as long as line 1) | (c) |
| Zone; fields 2 and 3 | `-0400` and `- -` on all 1 891 714 requests | (c) |
| Fields of a request | as `awk` splits (a run of spaces counts once): 8 to 56; the piece has 1 | (c) |
| The time field, `[13/Jul/1995:09:41:55` | 21 characters; between colons: field 1 `[13/Jul/1995`, field 2 `09`, field 3 `41`, field 4 `55`; characters 2–3 `13`, 2–15 `13/Jul/1995:09`, 2–18 `13/Jul/1995:09:41` | (c) |
| Days with requests | 28 (1–28 July); 13 July 134 203, the most; 28 July 27 121 | (c) |
| Requests per day, 1–28 July | 64 714 · 60 265 · 89 584 · 70 452 · 94 575 · 100 960 · 87 233 · 38 867 · 35 272 · 72 860 · 80 407 · 92 536 · 134 203 · 84 103 · 45 532 · 47 854 · 74 981 · 64 282 · 72 738 · 66 593 · 64 629 · 35 267 · 39 199 · 64 259 · 62 699 · 58 849 · 61 680 · 27 121; 1 July 1995 was a Saturday, 13 July a Thursday; the six lowest whole days are the Saturdays and Sundays of 8–9, 15–16 and 22–23 July (35 267 to 47 854) | (c) |
| Hours with at least one request | 662 = 27 × 24 + 14; mean 2857.6 an hour, median 2448.5; fewest 316 (18 July, 04:00) | (c) |
| Largest hours of the file | `13/Jul/1995:09` 14 926 · `:08` 11 567 · `:10` 10 214 · `:11` 9748 · `:12` 8533 · `05/Jul/1995:14` 8034 | (c) |
| 14 926 ÷ 2857.6 | 5.2 | (c) |
| Hours of the day, 00 to 23 | 62 450 · 53 066 · 45 297 · 37 398 · 32 234 · 31 919 · 35 253 · 54 017 · 83 750 · 99 969 · 105 507 · 115 720 · 122 085 · 120 814 · 122 479 · 121 200 · 118 037 · 97 609 · 79 282 · 71 776 · 69 809 · 71 922 · 70 759 · 69 362; sum 1 891 714 | (c) |
| Rows of the tallies | hour of the day 25 (the piece as `1 alyssa.p`); day and hour 663 (`1 lyssa.p`); day 29 (`1 ly`) | (c) |
| The same without `sort` | hour of the day 663 rows (662 runs and the piece); day and hour 663; day 29 | (c) |
| `cut -d: -f2` on the whole line | 29 rows: 40 lines, from 4 hosts, have a colon in the host name; hours 12, 16 and 19 lose 6, 12 and 22 lines; hour 14 keeps 122 479 | (c) |
| In UTC | hour of the day 18: 122 479; the hour 13 July 13:00; requests of 13 July: 134 203 as written, 137 071 by UTC day | (c) |
| Status | 200: 1 701 534 · 304: 132 627 · 302: 46 573 · 404: 10 845 · 500: 62 · 403: 54 · 501: 14 · 400: 5; sum 1 891 714 | (c) |
| `-` for the bytes | 19 726 requests (404: 10 844 · 302: 8726 · 200: 83 · 403: 54 · 501: 14 · 400: 5); 19 726 ÷ 1 891 714 = 0.0104 = 1.04%; among the twelve lines of `GrepLines`: 2 of 11 requests, 0.18 | (c) |
| `awk '$NF != "-"' \| wc -l` | 1 871 989 (1 871 988 requests with a size, and the piece); 19 726 + 1 871 988 = 1 891 714 | (c) |
| Sum of the last field (`awk`) | 38 695 973 491 bytes; ÷ 1 891 714 = 20 455; ÷ 1 871 988 = 20 671 | (c) |
| The last field, sorted | as text, `sort \| tail -n 3`: `999424`, `99981`, `alyssa.p`; as numbers, `sort -n \| tail -n 1`: `6823936` (6 823 936 bytes, the largest reply); `sort -n \| head -n 1`: `-` | (c), GNU `sort`; macOS and Git Bash *at build* |
| `grep -c` | `13/Jul/1995:09` 14 926 · `404` 16 045 · `" 404 ` 10 845 · `-v GET` 4069 (HEAD 3952, POST 111, 5 with no method, the piece) · `31/Jul/1995` 0, exit status 1 | (c) |
| Lines with a byte above 127; requests with no method (all status 400) | 8; 5 | (c) |
| The 24 slips | every 1529th line of the 36 707 requests of 13 July 08:00–10:59, from the 765th: 08: 8, 09: 9, 10: 7 | (c) |
| Requests per minute (seminar) | key `cut -c2-18`: 39 532 rows = 39 531 minutes with a request and the piece; 27 × 1440 + 813 = 39 693 minutes from 1 July 00:00 to 28 July 13:32, so 162 minutes have none; the largest: 13 July 09:49 with 405, 09:34 with 342, 09:13 with 337 | (c) |
| Status 404 per day (seminar) | 28 rows (`grep` drops the piece); 6 July 640, 19 July 639, 7 July 570; 28 July 94; 13 July 532; sum 10 845; 640 ÷ 100 960 = 0.63%, 532 ÷ 134 203 = 0.40%, 10 845 ÷ 1 891 714 = 0.57% | (c) |
| The archive's total for July and August | 3 461 612 = 1 891 714 + 1 569 898 | (c) |
| What the archive's page says of its files | "Jul 01 to Jul 31, ASCII format, 20.7 MB gzip compressed, 205.2 MB uncompressed"; "Aug 04 to Aug 31, ASCII format, 21.8 MB gzip compressed, 167.8 MB uncompressed"; the second log "a total of 7 days"; "In this two week period there were 3,461,612 requests"; the timestamp described as "DAY MON DD HH:MM:SS YYYY" | read |
| Lift-off of STS-70 | 13 July 1995, 9:41:55.078 a.m. EDT (`https://www.nasa.gov/mission/sts-70/`) | read |
| `curl -fsS` on a wrong file name at this server | `curl: (22) The requested URL returned error: 404`, exit status 22 | (c) |
| The tally by day and hour, timed | 0.4 s under `LC_ALL=C`, 1.1 s under `en_US.utf8` (Linux, 16 cores) | (c); macOS and Git Bash *at build* |
| Padding of `wc` and `uniq -c`, wording of error messages, `shasum` lines | differ between macOS and Git Bash | at build |

### 1.2 Opening, question, answer

- **Opening statement** (slide 4): "13 July 1995, 09:00–10:00 on the
  server's clock: 14 926 requests, the most of the 662 hours in the file."
- **Opening object** (slide 5): line 1 of the file, field by field.
- **Question, in the notes only** (`**Ask:**` on slide 4): which hour, on
  whose clock, and how many lines were read to find it?
- **Answer slide** (53): the opening number with what the lecture added
  (the clock, the requests read), and the exit object: the three largest
  rows of the tally and the one line that makes them again,
  `bash rebuild.sh`. The eight steps of slide 6 are not printed again.

### 1.3 Handover

| | |
|--|--|
| Receives | a file is bytes under a path and a line ends in the byte 0A; a program runs as a process; a line has a checksum, named and not derived, read as "checksum (the last byte of the sum)", with the line end as a byte of the sum; a share is part ÷ whole, the same as part over whole (the fraction bar) |
| Bridge slide | 11, "The Shell Is a Process That Starts **Processes**": `wc -l` counts the 0A bytes, 1 891 714 |
| Recall slides (3 of at most 3) | 11 (a process); 23 (hexadecimal, a byte, 0A, on the file's last 12 bytes); 24–27 as one recall (the line of a file over its bytes and the checksum readout, on line 1 of the log, now derived: the sum, the remainder laddered here first, and the swap shown here first) |
| Recall lines | slide 25: "8 bits: 2⁸ = 256 values, 0 to 255"; slide 28: "one hexadecimal digit is 4 bits: 64 × 4 = 256 bits"; slide 45: "share = part ÷ whole", with 19 726 ÷ 1 891 714 in its `FormulaSteps` as a stacked fraction |
| Hands on | counting by key (P6, P7, P14); a script with an exit status (P4, P5, P12); a checksum (P5, P12); the remainder (P4, recalled in this deck's sentence, "what is left after every whole 256 is taken out", on its own numbers; P6); the shell's limit, arithmetic over a column (P4) |
| Exit object | a count per key and a script |
| `**Say:**`, data-set slide note | "A running program is a process, a file is bytes under a path. Today one program, the shell, starts the others, and they read this file." |
| `**Say:**`, Answer slide note | "A count per key and a script that makes it again. Arithmetic over a column wants a programming language." |
| Lecture page, "Uses" (each title a link to its lecture page) | Information and Data (bytes, hexadecimal, the byte 0A, a checksum named; the share as a fraction); Inside a Computer (a process, a file under a path) |
| Lecture page, "Used later in" (each title a link to its lecture page) | Python and Environments (a typed command starts `python`; arithmetic over a column; the remainder as `%`), Git and GitHub (`rebuild.sh` committed; a commit id is a checksum), Algorithms and Data Structures (a dict of counts; a bucket by remainder), Data Visualisation (counts in bins), Reproducible Workflows and Tests (rebuild and compare), Machine Learning (next-word counts) |

No visible slide text names another lecture, and no note names a week or
says "last week" or "next week" (design 3.1, item 4).

### 1.4 Mathematics: the ladders

No new symbol (design, section 4: P2–P5 none). Every expression is words and
numbers through `FormulaSteps`, in the one subset stated for all decks:
`\div`, `\frac`, `\times`, `\approx`, `\leftarrow`, `|`, `e^{}`, `%`. This
deck uses `\frac` and `\times`, with `\text{}` for words and `\,` for the thin
space in numbers (section 8, item 7). The division rule of style guide
section 5 holds: a stacked fraction in every `FormulaSteps` step that
defines a quantity (bytes a line, slide 20; the share, slide 45); ÷ in
running arithmetic in captions, tables, quick checks and notes
(205 242 368 ÷ 87 on slide 20); "/" on a slide only inside code and file
paths. The fraction bar is received from P1, where it is laddered; here it
is used without a ladder. "Share" is written as a word. The checksum readout
of `TextBytes` has a label set by a prop: P1's is "checksum (the last byte
of the sum)"; this deck's is "sum of the bytes mod 256", read aloud as
"the remainder after every whole 256 is taken out", and slide 26 ties the
two in one line. A percentage in KaTeX is `1.04\%`, with no space.

| Notion | Picture | Words | Expression, one step a click | Number pushed through | Check |
|--|--|--|--|--|--|
| Tally by key | slide 35: 24 paper slips, three rows of the room | slide 36: "each key once, with the number of lines that carry it" | slide 36: 8 + 9 + 7 = 24 (small case); slide 39: the 24 counts added | 62 450 + 53 066 + … + 69 362 = 1 891 714 requests; + 1, the piece = 1 891 715 lines read | slide 38, `PipeStages` shows the same rows; slide 40: the largest row equals `grep -c`, 14 926 |
| Checksum as a sum of bytes | slide 24: the eight characters `200 6245` above their bytes | slide 24: "add the bytes" | slide 24: 50 + 48 + 48 + 32 + 54 + 50 + 52 + 53 | 387 (small case); slide 26: the 87 bytes of line 1, 5330 | slide 27, `TextBytes`: one digit changed, `6246`, gives 5331 |
| Remainder (laddered here first; section 8) | slide 25, `viz_shell_remainder.svg`: 387 squares as one row of 256 and 131 left over | slide 25: "what is left after every whole 256 is taken out" | slide 25: 387 = 1 × 256 + 131; sum of the bytes mod 256 = 131 | 131 (small case); slide 26: 5330 = 20 × 256 + 210 → 210 | slide 26: 20 × 256 + 210 = 5330; slide 27: `6246` gives 211, `6254` gives 210 again |
| Bits of a checksum (recall lines only) | – | "8 bits are one byte; one hexadecimal digit is 4 bits" | slide 25: 2⁸ = 256; slide 28: 64 × 4 | 256 values, 0 to 255; 256 bits | – |
| Share of requests a filter keeps | slide 32: 2 of the 11 requests among the twelve lines of `GrepLines` end in `-` | slide 45: "requests kept ÷ all requests" | slide 45: share = part ÷ whole, then as a stacked fraction | 2 ÷ 11 = 0.18 (small case); 19 726 ÷ 1 891 714 = 0.0104 = 1.04% | slide 45: kept + dropped = all, 19 726 + 1 871 988 = 1 891 714 |
| Hours in a span (arithmetic only) | – | "27 whole days and 14 hours" | slide 40: 27 × 24 + 14 | 662 | slide 40: the tally has 663 rows, 662 and the piece |
| A clock 4 hours behind UTC | slide 41: two rows of hours, one shifted | "UTC = time as written + 4 h" | slide 41: 09:41:55 + 4 h | 13:41:55 UTC | slide 42: 21:30 on 12 July is 01:30 on 13 July |

For the Curious holds no derivation.

### 1.5 Systems

Every command on a slide exists in zsh on macOS and in Git Bash: `pwd`,
`ls`, `cd`, `echo`, `export`, `mkdir`, `cat`, `head`, `tail`, `wc`, `cut`,
`sort`, `uniq`, `grep`, `awk`, `xxd`, `gzip`, `curl`, `bash`, and
`shasum -a 256`. The SHA-256 card has one form in this deck, in P12 and on
every seminar page: one `💻 zsh · Git Bash` card with `shasum -a 256`. This
rests on a test at this deck's build: whether `shasum -a 256` runs in Git
Bash (Git for Windows ships a Perl `shasum`, *verify*). If it does not, the
form for all of them becomes two cards, `🍎 macOS · zsh` with
`shasum -a 256` and `🪟 Windows · Git Bash` with `sha256sum`, and this deck
reports the result to the shared brief before P12 and the seminar pages
are written. Outputs are recorded on both systems; where only padding
differs, the slide shows Git Bash's and the note says so.

`export LC_ALL=C` (decision 12) is typed as the first step of the Live
slide 37, the first `cut` and `sort`, with the `note-text` given there. If
at build `grep` on slides 30 and 32 prints `binary file matches` or differs
on either system without it, the line moves to slide 30. To record at
build, on both systems: what `cut`, `sort`, `grep` and `awk` do on the 8
lines with bytes above 127 with and without the line, and the seconds each
pipeline of slides 37, 40 and 47 takes.

## 2. The slide list of the main path

Form of each entry: **number.** `# Title` · layout or class · source ·
minutes; then what it shows, its numbers, the note. Every content slide: at
most 25 words of prose, `card card-primary`, no emoji except the system
labels, U+2212 for a minus in prose (code keeps the hyphen: `-0400`,
`-n`), a thin space from five digits up (10 000) and four-digit numbers
closed (5330), except in a table column that mixes four- and five-digit
numbers, where every number gets it; no space before %; ÷ in running
arithmetic, a stacked fraction in a `FormulaSteps` step that defines a
quantity, "/" only inside code and file paths; an en dash in a range; a
note ending `(~N min)`, timed by the convention of 7.1. Shell blocks are
static `text` fences in one
`💻 zsh · Git Bash` card; a line starts with `$`. Titles are written as the
deck's `# ` line, with the bolded keyword of decision 14; they were run
through the test of `writing-lecture-slides`, and none ends in a question
mark. Notes hold no pointer to a later slide and no week number. "L04" is
the 2026 deck
`04_Command_Line_and_Files.md`.

### Front (9.5 min)

**1.** Cover · `layout: cover` · form of design 6.1 · 0.5 min
- Note: **Say:** one file of 205 million bytes, and a dozen small programs
  that read it.

**2.** Quote · `layout: quote` · NEW · 1 min
- "We should have some ways of coupling programs like garden hose: screw in
  another segment when it becomes necessary to massage data in another
  way." Doug McIlroy, Bell Labs memo, 1964 (*verify* wording, date,
  11 October 1964, and punctuation against the memo's scan).
- Note: **Say:** nine years later Unix had it, with the sign `|`.
  (*verify*: pipes in the Third Edition of Unix, February 1973, the sign
  `|` by the Fourth Edition, November 1973; sources: M. D. McIlroy, "A
  Research Unix Reader: Annotated Excerpts from the Programmer's Manual,
  1971–1986", Bell Labs CSTR 139, 1987, and D. M. Ritchie, "The Evolution
  of the Unix Time-sharing System", 1979. If the year does not hold, the
  note says "within ten years".)

**3.** `# The Data: the Web Server Log of NASA Kennedy Space Center, July **1995**` ·
default, `<DataCard>` · NEW · 3 min
- The five rows of 1.1 and the row verbatim.
- Numbers: 1 891 714 requests and a piece of 8 bytes; 205 242 368 bytes;
  `-` on 19 726 requests.
- Note: **Say:** the line of 1.3. **Do:** point at `-0400` and at the two
  `-`. **If asked:** the archive asks for traffic patterns only, so nothing
  today is counted per host.

**4.** `# The Busiest Hour in the Log of July **1995**` · default · NEW ·
1.5 min
- One card: the statement of 1.2 with 14 926 large (markdown level, no
  one-off size). Below it the key as the file writes it:
  `13/Jul/1995:09`.
- Note: **Ask:** which hour, on whose clock, and how many lines were read
  to find it?

**5.** `# One Line of the Log, Field by **Field**` · default,
`table-compact` · NEW (in the place of L04 "The Columns of weather.csv") ·
2 min
- Line 1 in a code block, then a table `| Field | On line 1 | Meaning |`:
  host `199.72.81.55`, the computer that asked · `- -`, not recorded ·
  time `[01/Jul/1995:00:00:01 -0400]`, the pattern
  `day/month/year:hour:minute:second` ·
  request `"GET /history/apollo/ HTTP/1.0"` · status `200`, sent · bytes
  `6245`, the size of the reply.
- Note: **Say:** spaces separate the fields, but the request holds spaces
  too; the quotes keep it together for a reader, not for every program.
  **If asked:** 304 = not changed since the browser's copy, 404 = no such
  page.

**6.** `# Eight Steps to the Count of 13 July, **09:00**` · default · L04
"The Check, Step by Step", rebuilt as a list of actions · 1.5 min
- A numbered list of eight actions, no table and no column to fill:
  1 Name the file and its path · 2 Read one line, field by field · 3 Count
  the lines and read both ends · 4 Check the copy against its source ·
  5 Count that hour alone · 6 Count every hour and take the largest ·
  7 Read the clock the times are written on · 8 Write one command that
  makes the count again.
- Note: **Say:** step 2 is done. Each of the others is one or two small
  programs; the four parts of today go through them in this order.

### Part 1 · The Shell (21.5 min)

**7.** `# The **Shell**` · `layout: section` · 1 min
- Line: "A program that reads a typed line and starts other programs."

**8.** (no title) · default · L04, the three cards Terminal / Shell /
Program and the system table · 2 min
- Cards: Terminal, the window · Shell, reads a line, runs what it names,
  waits for the next: zsh, bash · Program, a file the computer can run:
  `head`, `grep`, `wc`. Table: macOS, zsh · Windows, Git Bash.
- Note: **Say:** almost every line of today is the same in both. **If
  asked:** Windows PowerShell is another family of shell; the course does
  not use it.

**9.** `# Read the **Prompt**` · default · L04 "Read the Prompt", on the
folder `nasa-log` · 1.5 min
- Two cards, `🍎 macOS · zsh` and `🪟 Windows · Git Bash`, each one real
  prompt and `ls` (*at build*). `note-text`: "The folder in the prompt is
  the working directory. On the slides a typed line starts with `$`."
- Note: **Ask:** read the two prompts aloud, part by part.

**10.** `# What the Shell Does with a **Line**` · default, `table-compact` ·
L04, same title, on `$ wc -l data/raw/jul95.log` · 2 min
- Six rows: waits for Enter · splits the line into words at the spaces:
  3 words, `wc`, `-l` and the path · replaces `~` and `*`: nothing here ·
  finds the program the first word names: the file `/usr/bin/wc` · starts
  it with the other 2 words and shows its output: `1891714
  data/raw/jul95.log` · keeps the number the program ends with, prints the
  prompt.
- Note: **Say:** every typed line takes these six steps. **If asked:** the
  list of folders it searches is called `PATH`; `cd` is done by the shell
  itself.

**11.** `# The Shell Is a Process That Starts **Processes**` · `class: fill` ·
NEW bridge, figure `viz_shell_process.svg` (diagram variant) · 2 min
- Three boxes left to right: the shell, a process that waits → `wc`, a
  process started with two words, `-l` and the path → the file, 205 242 368
  bytes under `data/raw/jul95.log`. Arrows back, labelled in everyday
  words: "output: `1891714`" and "a number when it ends: 0".
- `note-text`: "A line of text ends in one byte, `0A` (the number 10).
  `wc -l` counts those bytes: 1 891 714."
- Note: **Say:** a program on the disk is a file; running, it is a process
  with its own memory. The shell is one, and each command is one more,
  alive for as long as it runs. **If asked:** `ps` lists them.

**12.** `# The Parts of a **Command**` · default · L04, same title, on
`$ head -n 1 data/raw/jul95.log` · 2 min
- The command; on a click its output, line 1. Three cards: Program, the
  first word, `head` · Option, how to work, `-n 1` · Argument, what to work
  on, the path.
- Note: **Ask:** what will it print? **Say:** `-n` and `-N` are different
  options.

**13.** `` # The **Words** of `wc -l nasa log.txt` `` · `<QuickCheck>` · NEW ·
1 min
- Task: "`wc -l nasa log.txt`: the number of files `wc` looks for."
  Answer on a click: two, `nasa` and `log.txt`. The line splits into 4
  words; `wc` receives the last 3, one option and two arguments. In
  quotes, `"nasa log.txt"` is one word: one argument.

**14.** `# Absolute and Relative **Paths**` · `class: demo` · NEW `PathWalk`
(3.2), with the paths table of the critics' revision's slide 14 (from the
caption of L04 "Move Around") folded into its caption · 3 min
- `note-text`, two lines: "Absolute: from the root `/`. Relative: from the
  working directory, the marker; `pwd` prints it." · "`..` the folder
  above · `~` the home folder."
- Note: **Do:** three presses. `cd data/raw`: `pwd` prints
  `/Users/you/nasa-log/data/raw`. Type `../../results`: the absolute path
  is `/Users/you/nasa-log/results`. Type `data/row`: the shell's message,
  in the warning colour. **Ask:** before each press, what will `pwd` print?
  **Say:** a relative path is the same on every laptop; an absolute one
  names one user on one computer. `jul95.log.gz` is the file as the
  archive sends it, packed. **If asked:** Git Bash writes the disk C: as
  `/c/`.

**15.** `` # Move **Around**: `pwd`, `ls`, `cd` `` · `class: live` · L04,
same title, magic-move in three steps on `nasa-log` · 3 min
- Steps: `pwd`, `ls` · `cd data/raw`, `pwd`, `ls` (`jul95.log`,
  `jul95.log.gz`) · `cd ../..`, `pwd`.
- Note: **Live:** the three steps, typed; leave the terminal in
  `nasa-log`. **Ask:** after `cd ../..`, where is the shell?

**16.** `# What the Shell **Replaces**` · default · L04, same title, without
variables · 2 min
- Magic-move, two steps: `echo ~` → `/Users/you`; `echo data/raw/*` →
  `data/raw/jul95.log data/raw/jul95.log.gz` · then `echo 'data/raw/*'` →
  `data/raw/*`.
- `note-text`: "The shell replaces `~` and `*` before the program starts.
  Quotes stop that: inside them nothing is replaced and a space stays."
- Note: **Say:** `echo` only prints its arguments, so it shows what the
  program receives. The quotes are taken off by the shell; a space inside
  them reaches the program.

**17.** `# Read an Error **Message**` · default · L04, same title, on the
log · 2 min
- Two cards, `🍎 macOS · zsh` and `🪟 Windows · Git Bash`: `hed -n 1
  data/raw/jul95.log` · `head -n 1 data/raw/jul96.log` · `head -n 1 nasa
  log.txt`, each with its real message (*at build*).
- `note-text`: "The word before the first colon names who reports: the
  shell found no program, or the program found no file."
- Note: **Ask:** what went wrong on each line? Let the room read first.
  **Say:** step 1 of the eight: the file is `data/raw/jul95.log`.

### Part 2 · One Filter at a Time (34 min, the machine's answer inside)

**18.** `# One **Filter** at a Time` · `layout: section` · 1 min
- Line: "Each program reads lines and passes some of them on."

**19.** `# Read the Two Ends of a **File**` · default · L04, same title,
magic-move in three steps · 2 min
- `head -n 1 data/raw/jul95.log` → line 1 · `tail -n 1` → `alyssa.p` ·
  `tail -n 2` → the last whole line (28 July, 13:32:25) and `alyssa.p`.
- `note-text`: "The description says 1–31 July. The file stops on
  28 July at 13:32:25, in the middle of a line."
- Note: **Ask:** before the second step: what will the last line of a log
  of July be? **Say:** the ends tell how far a file goes. They do not tell
  what is missing in the middle.

**20.** `` # Count the Lines and **Bytes**: `wc` `` · default · L04, same
title · 3 min
- Card 1, the prediction: line 1 is 86 characters and the byte 0A, 87
  bytes. Click: `wc -c data/raw/jul95.log` → `205242368`; 205 242 368 ÷ 87
  = 2 359 108 lines if every line were like line 1. Click: `wc -l` →
  `1891714`.
- `FormulaSteps`: `\frac{205\,242\,368 \text{ bytes}}{1\,891\,714 \text{
  lines}}` → `= 108.5 \text{ bytes a line}`.
- Note: **Ask:** how many lines, before the second click? **Say:** fewer
  than predicted, so a line is longer than line 1 on average: 108.5 bytes.
  **If asked:** macOS pads the number with spaces.

**21.** `# Output and Errors Are Two **Streams**` · default · L04, same
title, with the new figure `viz_shell_streams.svg` beside the code
(`grid-side`) · 2 min
- Figure: a program with one way in, standard input, and two ways out,
  standard output and standard error; `>` leads standard output into a
  file.
- Code: `head -n 1 data/raw/jul95.log > results/first.txt`; `wc -c
  results/first.txt` → `87`; `head -n 1 data/raw/jul96.log >
  results/none.txt` → the error on the screen; `wc -c results/none.txt` →
  `0`.
- Note: **Say:** `>` empties the file first, then writes. The error went to
  the screen and the file stayed empty. **If asked:** `2>` leads standard
  error into a file; `>>` adds at the end.

**22.** `` # Standard Input: `<` and the **Pipe** `` · default · L04, same
title, magic-move in three steps, with the new figure `viz_shell_pipe.svg`
under it · 2.5 min
- `wc -l data/raw/jul95.log` → `1891714 data/raw/jul95.log` · `wc -l <
  data/raw/jul95.log` → `1891714` · `cat data/raw/jul95.log | wc -l` →
  `1891714`.
- `note-text`: "`A | B`: the standard output of A is the standard input of
  B. A filter reads lines and passes on some of them."
- Note: **Ask:** before the second step: why does the name disappear?
  **Say:** `wc` never learns a name; it reads what arrives. Both programs
  run at once.

**23.** `# The Last Twelve Bytes of the **File**` · default · NEW recall
slide (form of L04 "Line 2, Byte by Byte") · 1.5 min
- `tail -c 12 data/raw/jul95.log | xxd` → `3439 340a 616c 7973 7361 2e70
  494.alyssa.p` (the offset column as `xxd` prints it, *at build*).
- `note-text`: "Two hexadecimal digits are one byte: `61` is `a`; `0a` is
  10, the line end. After the last `0a`: 8 bytes, which `wc -l` does not
  count."
- Note: **Say:** `xxd` shows each byte in hexadecimal and its character on
  the right. Step 3 of the eight: 1 891 714 whole lines, each one request,
  and a piece, from 1 July to 28 July. **Ask:** was this copy cut on the
  way here, or does the archive's file end like this? **If asked:**
  205 242 368 is 50 108 blocks of 4096 bytes: the file seems to have been
  cut at the end of a block.

**24.** `# A Checksum by Hand: Add the **Bytes**` · default · NEW (before
L04 "The Checksum of weather.csv") · 2 min
- Picture, three rows aligned, for the last two fields of line 1: the
  characters `2` `0` `0` `␣` `6` `2` `4` `5` · their bytes in hexadecimal
  `32 30 30 20 36 32 34 35` · the same as numbers 50, 48, 48, 32, 54, 50,
  52, 53. `FormulaSteps`: `50 + 48 + 48 + 32 + 54 + 50 + 52 + 53` →
  `= 387`.
- One definition: "Checksum: a short number computed from every byte.
  Equal bytes give an equal checksum."
- Note: **Say:** two copies of 205 million bytes cannot be compared by
  eye; two short numbers can. The simplest such number is the sum.
  **Ask:** the sum for `404`? 52 + 48 + 52 = 152.

**25.** `# The Sum, Kept in One Byte: the **Remainder**` · default,
`grid-side` · NEW, figure `viz_shell_remainder.svg` (3.6) · 2 min
- Figure: 387 small squares, one full row of 256 and 131 left over.
- `FormulaSteps`: `387 = 1 \times 256 + 131` → `\text{sum of the bytes
  mod } 256 = 131`.
- `note-text`: "8 bits: 2⁸ = 256 values, 0 to 255. `mod 256`: what is left
  after every whole 256 is taken out, the remainder."
- Note: **Say:** the sum grows with the text; the remainder always fits
  one byte. **Ask:** the remainder of 152? 152: no whole 256 fits.

**26.** `# The Checksum of Line 1, by **Hand**` · default · NEW · 2 min
- Line 1 in a code block (86 characters and the line end, 87 bytes).
  `FormulaSteps`: `\text{sum of the 87 bytes} = 5330` → `5330 = 20 \times
  256 + 210` → `\text{sum of the bytes mod } 256 = 210`. The figure of
  the previous slide in its second state: 20 rows of 256 and 210 left over.
- `note-text`: "The last byte of the sum is what is left after every whole
  256: 210, `d2` in hexadecimal."
- Note: **Say:** the line end is a byte of the line and is added with the
  others. The checksum of a line is this last byte of its sum.

**27.** `# What a Sum of Bytes Misses: a **Swap**` · `class: demo` ·
`TextBytes` in sum mode (3.5) on line 1 · 3 min
- `note-text`: "A sum does not see the order of the bytes."
- Note: **Do:** three presses. Change the size `6245` to `6246`: the sum
  goes from 5330 to 5331, the readout from 210 to 211. Reset. Swap two
  digits, `6254`: 5330 and 210 again. **Ask:** which other changes would
  the sum miss?
  **Say:** one byte has 256 values, so one changed file in 256 gets the
  old checksum by chance. Real checksums are longer and mix the order in.

**28.** `# The Checksum of the Whole File: **SHA-256**` · default · L04 "The
Checksum of weather.csv", adapted · 2 min
- One `💻 zsh · Git Bash` card: `shasum -a 256 data/raw/jul95.log` →
  `96551161b5bd…f6552bf29a  data/raw/jul95.log` (the 64 digits in full on
  the slide). If at build `shasum` does not run in Git Bash, the two-card
  form of 1.5.
- `FormulaSteps`: `64 \text{ digits} \times 4 \text{ bits}` → `= 256
  \text{ bits}`.
- `note-text`: "One hexadecimal digit is 4 bits. The 64 digits come from
  all 205 242 368 bytes; one byte changed, or two swapped, gives other
  digits."
- Note: **Say:** the same 64 digits on every computer that holds these
  bytes. **If asked:** the plain sum of all the bytes mod 256 is 7 **(c)**.

**29.** `# Check Against the **Source**` · default · L04, same title,
adapted · 2 min
- Code: `gzip -tv data/raw/jul95.log.gz` → `OK` (*at build*, both
  systems) · `shasum -a 256 -c jul95.sha256` → `data/raw/jul95.log.gz: OK`
  (the card form of 1.5).
- Table `| From the source | Here |`: sizes on the archive's page, 20.7 MB
  packed and 205.2 MB unpacked (**read**) · 20 676 672 and 205 242 368
  bytes · requests in the two logs, 3 461 612 (**read**) · 1 891 714 +
  1 569 898 **(c)**.
- Note: **Say:** a `.gz` carries a checksum written by the program that
  packed it, in 1995; `gzip -t` computes it again. It agrees, and so do
  the sizes: the copy is whole, and the file ends in the middle of a line
  at the archive too. The archive publishes sizes and a count, no SHA-256,
  so the README and the one-line file `jul95.sha256` keep ours from the
  day of the download. Step 4 of the eight. **If asked:** a checksum sent
  together with a forged file proves nothing; it must come another way.

**30.** `` # Count the Lines of One **Hour**: `grep` `` · default · L04 "Find
Rows with a Text: grep", adapted · 2 min
- `grep '13/Jul/1995:09' data/raw/jul95.log | head -n 2` → the first two
  lines of that hour (*at build*) · `grep -c '13/Jul/1995:09'
  data/raw/jul95.log` → `14926`.
- `note-text`: "`grep` passes on the lines that hold the text; `-c` counts
  them. 14 926, as stated. Whether another hour had more, this count
  cannot say."
- Note: **Say:** step 5 of the eight. The pattern is in single quotes, so
  the shell hands it over unchanged.

**31.** `# The Machine's One-Liner beside the Count by **Hand**` ·
`<MachineCheck>` · NEW · 3 min
- The two-row table of design 6.1: by hand, "one hour of one day, as
  written", `13/Jul/1995:09`, 14 926, counted with `grep -c` · the
  machine: what was asked ("Which hour had the most requests?"), the tool,
  the date, whether it ran code, its one-liner on one line and what that
  line prints on the file (*at build*, section 4.1).
- Note: **Say:** the file is too large to upload, so the tool wrote a
  command and never saw the data. Two numbers for one question. **Ask:**
  which hour does each number name? (The machine's key, `14` in the
  expected answer, names no day.)

**32.** `# Three Patterns on Twelve Lines of the **Log**` · `class: demo` ·
NEW `GrepLines` (3.4) · 3 min
- `note-text`: "A pattern is text. It matches wherever that text stands on
  the line."
- Note: **Do:** three presses. `404`: 2 lines light, one of them a reply
  of 4045 bytes with status 200. `" 404 `: 1 line. `-v GET`: 3 lines, a
  `HEAD` request, a request with no method and the piece `alyssa.p`.
  **Say:** on the whole file the three counts are 16 045, 10 845 and 4069.
- The fourth preset, `13/Jul/1995:09`, stays in the component and is not
  pressed on the main path: slide 30 has counted that hour.

**33.** `` # `grep -c 404` Counts 16 045 **Lines** `` · `<QuickCheck>` ·
NEW · 1 min
- Task: "Status 404 stands on 10 845 requests. `grep -c 404` prints
  16 045. Name where the other 5200 come from." Answer: `404` inside a
  size or a path, as in `200 4045`. `grep -c '" 404 '` prints 10 845.

### Part 3 · A Tally by Key (35 min, the machine's check inside)

**34.** `# A **Tally** by Key` · `layout: section` · 1 min
- Line: "A count for every hour shows which hour is the largest."

**35.** `# Three Rows of the Room Count 24 Slips by **Hour**` ·
`class: room` · NEW (3.1) · 7 min
- A three-step diagram: row 1 folds each slip so that only its hour shows
  (`cut`) · row 2 sorts the folded slips into one pile (`sort`) · row 3
  goes through the pile and counts each run of equal hours aloud
  (`uniq -c`). Expected, on a click: 08: 8 · 09: 9 · 10: 7.
- Note: **Do:** hand the 24 shuffled slips to row 1, three to a student
  (about 1 min); row 1 folds and passes back (2 min); row 2 makes the pile
  (1.5 min); row 3 counts aloud, the counts go on the board (1 min).
  **Ask:** before the count: which hour will win? **Say:** each row did
  one small thing and needed nothing but what the row before passed back
  (1.5 min with the click).

**36.** `# A Tally: One Row per Key, with Its **Count**` · default · NEW ·
2 min
- Table `| Key | Lines |`: 08, 8 · 09, 9 · 10, 7. Two definitions, one line
  each: "Key: the part of a line that is counted by." "Tally: each key
  once, with the number of lines that carry it."
- `FormulaSteps`: `8 + 9 + 7` → `= 24 \text{ slips read}`.
- Note: **Say:** the counts add up to the slips read. That sum is the
  check of a tally.

**37.** `# Requests per Hour of the Day, One Stage at a **Time**` ·
`class: live` · L04 "The Lowest Values of temp_c, One Filter at a Time",
rebuilt as a magic-move in six steps, the last of them L04 "The Lowest
Humidity: sort and sort -n" cut to the tally (the critics' revision's
slide 41),
with the figure `viz_shell_time_ruler.svg` (state "hour", 3.6) under the
code · 5 min
- `export LC_ALL=C   # compare bytes, the same on every system` ·
  `cut -d' ' -f4 data/raw/jul95.log | head -n 2` →
  `[01/Jul/1995:00:00:01`, `[01/Jul/1995:00:00:06` · `… | cut -d: -f2 |
  head -n 2` → `00`, `00` · `… | cut -d: -f2 | sort | tail -n 2` → `23`,
  `alyssa.p` · `… | sort | uniq -c` → `62450 00`, `53066 01`, `...`,
  `69362 23`, `1 alyssa.p` · `… | uniq -c | sort -n | tail -n 3` →
  `121200 15`, `122085 12`, `122479 14`.
- Figure, shown from step 2: the 21 characters of the time field of one
  line, `[13/Jul/1995:09:41:55`, in numbered cells 1–21; under them the
  four fields between colons, field 2 (`09`, characters 14–15) in the
  accent.
- `note-text`: "`sort -n` orders the lines by the number each starts
  with."
- Note: **Live:** `↑` and one stage more each time. **Do:** on the figure,
  count the colons to field 2. **Ask:** before the fifth step: how many
  rows? **Say:** the sort pushed the odd line to the end; a sorted column
  shows its ends first, and a wrong value usually sits at an end. Over the
  month the busiest hour of the day is 14:00–15:00, 122 479 requests in 28
  days: the machine's number, and not yet one hour of one day. A plain
  `sort` compares text, character by character: as text, `99981` comes
  after `999424`. **If asked:** `cut -d: -f2` on the whole line gives 29
  rows: 40 lines, from 4 hosts, have a colon in the host name. Whether a
  plain `sort` goes wrong on this tally depends on how `uniq -c` pads its
  counts (*at build*, both systems).

**38.** `# Lines In and Out of Each **Stage**` · `class: demo` · NEW
`PipeStages` (3.3), key "hour of the day" · 3 min
- `note-text`: "1 891 715 lines enter `uniq -c`. 25 leave; without `sort`,
  663."
- Note: **Do:** read the counts between the boxes left to right, with no
  press: 1 891 714 requests and a piece in; 1 891 715 lines after each
  `cut` and after `sort`; 25 after `uniq -c`; 25 after `sort -n`; 1 after
  `tail -n 1`. Then three presses: the stage `sort`, its first lines out;
  the switch `sort` off, 663 rows (the first of them *at build*); the
  switch on again. **Ask:** a day has 24 hours and the tally has 25 rows:
  name the 25th. (`1 alyssa.p`: the piece has no space, and `cut` passes
  such a line on whole.) **Say:** only one stage makes the file small; the
  others change each line or the order. `uniq -c` counts equal lines that
  are neighbours, and the log is in time order: every hour of every day is
  a run of its own, 662 of them and the piece.

**39.** `# The Counts Add Up to the Lines **Read**` · default · NEW ·
2 min
- `FormulaSteps`: `62\,450 + 53\,066 + \text{…} + 69\,362` → `= 1\,891\,714
  \text{ requests}` → `1\,891\,714 + 1 \text{ piece} = 1\,891\,715 \text{
  lines read}`. Under it: `cut -d' ' -f4 data/raw/jul95.log | wc -l` →
  `1891715`.
- `note-text`: "Every line read is in exactly one row: none dropped, none
  counted twice."
- Note: **Say:** `cut` ended the piece with a 0A of its own, so the pipe
  carries one line more than `wc -l` found in the file: 1 891 714
  requests, 1 891 715 lines read.

**40.** `` # Count by Day and **Hour**: `cut -c2-15` `` · default · NEW, with
the figure `viz_shell_time_ruler.svg` (state "day and hour") · 3 min
- Figure: the same 21 numbered cells, characters 2–15, `13/Jul/1995:09`,
  in the accent.
- `FormulaSteps`: `27 \times 24 + 14` → `= 662 \text{ hours}`, from 1 July
  00:00 to 28 July 13:32.
- `cut -d' ' -f4 data/raw/jul95.log | cut -c2-15 | sort | uniq -c | wc -l`
  → `663` · `… | uniq -c | sort -n | tail -n 3` → `10214 13/Jul/1995:10`,
  `11567 13/Jul/1995:08`, `14926 13/Jul/1995:09`.
- `note-text`: "One stage changed: `-c2-15` keeps characters 2 to 15. 662
  hours and the piece; the largest row equals `grep -c`: 14 926."
- Note: **Ask:** how many rows, before the first command? **Say:** step 6
  of the eight. Every hour has a row, so no hour is missing from the
  count; two ways of counting give 14 926. A mean hour has 2858.

**41.** `` # The Clock of the Log: `-0400` and **UTC** `` · `class: demo` ·
NEW, `PipeStages` with the zone switch, key "day and hour" · 3 min
- Beside the demo a table `| | As written | UTC |`: the hour, 13 July
  09:00, 13 July 13:00 · hour of the day, 14, 18 · requests of 13 July,
  134 203, 137 071.
- `FormulaSteps`: `\text{09:41:55} + 4 \text{ h}` → `= \text{13:41:55
  UTC}` (the times as `\text{}`: the subset has no `{:}`).
- `note-text`: "`-0400`: the server's clock is 4 hours behind UTC, the
  clock all zones are counted from."
- Note: **Do:** three presses. Flip the zone switch: the keys move by 4
  hours, the count of the hour stays. Switch the key to "day": 13 July has
  137 071 in UTC. Flip back: 134 203 as written. **Say:** step 7 of the
  eight.
  The switch is computed by a program, not by the pipeline: adding 4 hours
  across midnight is arithmetic the filters do not do.

**42.** `# A Request at 21:30 on 12 **July**` · `<QuickCheck>` · NEW · 1 min
- Task: "`[12/Jul/1995:21:30:00 -0400]`: its day in UTC." Answer: 13 July,
  01:30. Counted per day, 13 July has 134 203 requests or 137 071, by the
  clock chosen.

**43.** `# The Check: Rows, Lines Read, the **Clock**` ·
`<MachineCheck part="check">`, corner tag "Machine check" · NEW · 4 min
- The machine's line on top, as on its answer slide. Table `| Check | By
  hand | The machine's line |`: rows of the tally, 663 for 662 hours and
  the piece · counts added, 1 891 714 requests and the piece, the
  1 891 715 lines read · the clock, as written, −0400 · a second count,
  `grep -c`: 14 926. The third column from the real run (*at build*).
- `note-text`: "At CERN every selection is written in the analysis note:
  which lines were read, which were left out."
- Note: **Do:** read the machine's line stage by stage with the room; each
  stage is one of today's. **Say:** the prompt did not say which hour was
  meant, on which clock, or what to do with a line that is no line.
  **Ask:** which question did the line answer, the hour of the day or one
  hour of the month? **If asked:** five runs of the prompt: how many
  answered each question (*at build*).

**44.** `` # Keep Lines by a **Field**: `awk` `` · default · L04 "Keep Rows by
a Condition: awk", adapted · 2 min
- `awk '$NF == "-"' data/raw/jul95.log | wc -l` → `19726` · `awk '$(NF-1)
  == 404' data/raw/jul95.log | wc -l` → `10845`. Key table: `$1` field 1 ·
  `NF` the number of fields · `$NF` the last field · `==` equal ·
  `{print $NF}` print that field, not the line.
- `note-text`: "A request may hold spaces, so the status and the size are
  counted from the end of the line."
- Note: **Say:** `awk` runs a small test on every line and passes on the
  lines for which it holds. 10 845 agrees with `grep -c '" 404 '`. **If
  asked:** `awk` finds 8 to 56 fields on a request **(c)**.

**45.** `# The Share of Requests with an Unknown **Size**` · default · NEW ·
2 min
- `FormulaSteps`: `\text{share} = \frac{\text{part}}{\text{whole}}` →
  `\frac{\text{requests with no size}}{\text{requests}}` →
  `\frac{2}{11} = 0.18` (the twelve lines of the demo) →
  `\frac{19\,726}{1\,891\,714}` → `= 0.0104` → `= 1.04\%`.
- Below, the check: `awk '$NF != "-"' data/raw/jul95.log | wc -l` →
  `1871989`, with the comment `# 1 871 988 requests and the piece`;
  `FormulaSteps`: `19\,726 + 1\,871\,988` → `= 1\,891\,714`.
- `note-text`: "A sum of the sizes counts each `-` as 0: mean reply
  20 455 bytes; over the requests with a size, 20 671."
- Note: **Say:** share = part ÷ whole, written with the bar. A filter's
  share is written beside its result; kept and dropped together are the
  requests, and the piece is in neither. Two means from one column, by what was done with the mark. Counting and
  filtering is what these programs are for; arithmetic over a column wants
  a programming language. **If asked:** the sum is 38 695 973 491 bytes;
  the `awk` line that adds it is in For the Curious.

### Part 4 · Repeatable (18 min)

**46.** `# **Repeatable**` · `layout: section` · 1 min
- Line: "A result is repeatable when one command makes it again from the
  source."

**47.** `` # `rebuild.sh`, Line by **Line** `` · `class: live` · L04, same
title, magic-move in four steps, then the run on two clicks (with L04
"Rebuild Twice, Compare the Checksums" folded in) · 4.5 min
- The script, growing: `#!/usr/bin/env bash` and `export LC_ALL=C` ·
  `mkdir -p data/raw results` · `curl -fsS -o data/raw/jul95.log.gz
  https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz` and `gzip -dc
  data/raw/jul95.log.gz > data/raw/jul95.log` · `cut -d' ' -f4
  data/raw/jul95.log | cut -c2-15 | sort | uniq -c | sort -n >
  results/per_hour.txt` and `tail -n 1 results/per_hour.txt`.
- Click 1: `rm -r data results`, `bash rebuild.sh` → `14926
  13/Jul/1995:09`. Click 2: `shasum -a 256 results/per_hour.txt`, `bash
  rebuild.sh`, `shasum -a 256 results/per_hour.txt`: the same 64 digits
  twice, cut to their first and last eight (*at build*; the card form of
  1.5).
- `note-text`: "Two runs from the address: the same number, and the same
  checksum of `results/per_hour.txt`."
- Note: **Live:** the script in the editor, then the lines in the
  terminal. **Ask:** after `rm -r`, what will the last line print? **Say:**
  line 1 names the program that runs the file. The rest are the lines of
  today, in order, pasted and not retyped: from the address to the number.
  Step 8 of the eight. **If asked:** `chmod +x rebuild.sh` lets it run as
  `./rebuild.sh`; macOS pads the counts of `uniq -c` with fewer spaces, so
  across systems compare the line, not the checksum.

**48.** `` # Exit **Status**: `$?` `` · default · L04 "Exit Status and set -e",
first step · 2 min
- `grep -c '13/Jul/1995:09' data/raw/jul95.log` → `14926`; `echo $?` →
  `0`.
- One definition: "Exit status: the number a program hands the shell when
  it ends. 0 means success. `$?` holds the last one."
- Note: **Say:** every program of today ended with such a number; the
  shell kept it and showed nothing.

**49.** `# The Exit Status of a Count of **0**` · `<QuickCheck>` · NEW ·
1 min
- Task: "`grep -c '31/Jul/1995' data/raw/jul95.log` prints `0`. Its exit
  status." Answer: 1. `grep` found no line: there is no request of 31 July
  in the file.

**50.** `` # A Script Without `set -e` Runs On After a **Failure** `` ·
default · L04 "Exit Status and set -e", steps two and three, as a
magic-move · 2.5 min
- Step 1, one letter of the address wrong (`Jul96`): `bash rebuild.sh` →
  `curl: (22) The requested URL returned error: 404`, then `14926
  13/Jul/1995:09`; `echo $?` → `0`. Step 2, with `set -e` as line 2: the
  `curl` line only; `echo $?` → `22` (*at build*).
- `note-text`: "Without `set -e` a script runs every line and reports the
  status of the last. With it, the script stops at the first line that
  fails."
- Note: **Ask:** before step 1: `curl` fails; what will the script print?
  **Say:** the count came from the old file: a result that looks right and
  was not made by this run. **If asked:** the exit status of a pipe is
  that of its last program, so `set -e` does not see a failure in the
  middle of one; `set -o pipefail` makes a failure of any stage the
  pipe's status.

**51.** `# A Batch Job at CERN Is a Shell **Script**` · default, corner tag
"CERN" · NEW (4.2) · 2 min
- Three lines of the submit file from the batch service's quick start,
  each beside the word of today it uses: `executable = hello_world.sh`, a
  script · `output = output/hello.$(ClusterId).$(ProcId).out`, standard
  output into a file · `error = error/hello.$(ClusterId).$(ProcId).err`,
  standard error into another.
- `note-text`: `batchdocs.web.cern.ch/local/quick.html` · "`$(ClusterId)`
  and `$(ProcId)` are filled in by the batch system, not by the shell: the
  numbers of the job."
- Note: **Say:** jobs are sent from lxplus.cern.ch, CERN's login
  computers, at a shell prompt. Thousands of computers run the script with
  nobody at the keyboard; its exit status and its two streams are all
  that comes back.

**52.** `# Requests per Hour, 1–28 July **1995**` · `class: fill` · NEW
figure `viz_shell_requests_per_hour.svg` (3.6) · 2 min
- The 662 counts as a step line, requests per hour against the date; the
  hour 13 July 09:00 in the accent colour, labelled 14 926; a `--dim` line
  at the mean hour, 2858.
- `note-text`: "Each step is one row of the tally. Space Shuttle Discovery
  lifted off from Kennedy Space Center on 13 July at 09:41:55 (NASA)."
- Note: **Say:** the tally by day and hour, drawn: day and night; the
  Saturdays and Sundays of 8–9, 15–16 and 22–23 July lowest, 35 267 to
  47 854 requests a day **(c)**; and one Thursday morning 5.2 times a mean
  hour.

**53.** `# The Count of 13 July, 09:00, and the Command That Makes It **Again**` ·
default · the Answer; in the place of L04 "The Eight Steps, Answered" ·
2 min
- One card, the opening statement with what the lecture added: 13 July
  1995, 09:00–10:00 on the server's clock, 13:00–14:00 UTC: 14 926 of
  1 891 714 requests, the most of the 662 hours in the file.
- The exit object: the three largest rows of `results/per_hour.txt`
  (`10214 13/Jul/1995:10`, `11567 13/Jul/1995:08`, `14926
  13/Jul/1995:09`) and the line `$ bash rebuild.sh`, exit status 0.
- Note: **Say:** the line of 1.3.

**54.** `# **Recap**` · default, `table-compact` · form of design 6.1 ·
1 min
- `| Part | You can now |`: **Shell** · say what the shell does with a
  typed line, and name a file by an absolute or a relative path ·
  **Filter** · read a file's two ends, count its lines and bytes, check a
  copy by its checksum, count the lines that hold a text · **Tally** ·
  count the lines of a file by a key, one stage at a time, and check that
  the counts add up to the lines read · **Repeatable** · write the steps
  as a script, read its exit status, and make the count again with one
  command.

## 3. Demos

Six demo or room slides on the main path (design 6.1: at least 3 demos, at
most 6; one with the room): slides 14, 27, 32, 35, 38, 41. Each demo slide
is planned for three presses, 3 min by the shared convention (7.1); the
room is 7 min, stated. Live terminal slides: 15, 37, 47 (the maximum of
three). All components sit on the demo
kit of design 6.4 (`DemoFrame`, `useDemoSync`, `fmt.js`), take their data
by `src`, hold no data constants, and list in their header the numbers
checked against the slides. A span that shows bytes of the file or a
typed command verbatim (`-0400`, `- -`, `-n 1`) carries the class
`data-verbatim`; `fmt.js` and the "no hyphen before a digit" rule of
`check-demos.mjs` leave such spans alone (section 8).

### 3.1 With the room: three rows count 24 slips (slide 35)

- Props: 24 paper strips, each one whole line of the log printed across
  the strip, the two digits of the hour in a box with a fold mark on each
  side: folded on the marks, a strip shows only its box. They are the
  lines of `p03_slips.json`: every 1529th line of the 36 707 requests of
  13 July 08:00–10:59, from the 765th (file lines 915 229, 916 758, …
  950 396) **(c)**. Shuffled before the lecture. Listed in the lecture
  page's "For the lecturer" block with the printable sheet.
- Row 1 (`cut`), about eight students with three strips each: find the
  hour, fold the strip, pass it back. Row 2 (`sort`): sorts the 24 folded
  strips into one pile, the smallest hour on top. Row 3 (`uniq -c`): one
  student goes through the pile from the top and says each run aloud,
  "08: eight", "09: nine", "10: seven"; the lecturer writes the counts on
  the board.
- Expected: 08: 8 · 09: 9 · 10: 7; sum 24 **(c)**.
- Minutes: hand out 1 · row 1 2 · row 2 1.5 · row 3 1 · the click and the
  one sentence 1.5 = 7. There is no second pass; what `uniq -c` does
  without `sort` is the switch of `PipeStages` on slide 38.
- If a row is shorter than eight: the lecturer folds the strips left over.

### 3.2 NEW `PathWalk` (slide 14), priority 1

- Draws: the tree of `nasa-log` (`~`, `nasa-log`, `data`, `raw`, `results`
  and the five files `README.md`, `rebuild.sh`, `data/raw/jul95.log.gz`,
  `data/raw/jul95.log`, `results/per_hour.txt`), in the slides' sans (a
  diagram demo); a marker on
  the working directory; the path from the root to the marker in the
  accent colour.
- Controls: buttons `cd data/raw`, `cd ..`, `cd ~`, `cd nasa-log`; a text
  field for a relative path; a switch "zsh on macOS / Git Bash" (the home
  folder `/Users/you` or `/c/Users/you`); `reset` last.
- Readout: what `pwd` prints; the absolute path the typed path names; for
  a path that does not exist the shell's own message in `--warn` (zsh:
  `cd: no such file or directory: data/row`; Git Bash: `bash: cd:
  data/row: No such file or directory`; *at build*).
- Opening state: the marker on `nasa-log`; `pwd` prints
  `/Users/you/nasa-log`.
- Data: the tree as a prop (a nested list); no file.
- Instruction line: "Press a button or type a path; say first what `pwd`
  will print."
- Main path: three presses (slide 14's note); the other buttons are for
  questions from the room.

### 3.3 NEW `PipeStages` (slides 38 and 41), priority 1

- Draws: the pipeline as a row of boxes over the log, the file on the
  left: `jul95.log` → `cut -d' ' -f4` → `cut -d: -f2` → `sort` →
  `uniq -c` → `sort -n` → `tail -n 1`. Between two boxes the number of
  lines that pass, printed as a number in tabular figures; no bar and no
  axis (the count is the picture: seven digits before `uniq -c`, two or
  three after it). Under the row, two columns of text: the first 8 lines
  into the chosen stage and the first 8 out of it. The plots' serif for
  the numbers, monospace with `data-verbatim` for the lines and the
  commands.
- Controls: click a stage; a switch for the key, "hour of the day"
  (`cut -d: -f2`) / "day and hour" (`cut -c2-15`) / "day" (`cut -c2-3`);
  a switch "with `sort` / without `sort`" (the first `sort` box drawn in
  `--dim` and passed by); a switch "as written (−0400) / UTC"; `reset`.
- Printed numbers **(c)**:

  | Key | Into `uniq -c` | Rows out | Rows out without `sort` | Last row after `sort -n` | The same in UTC |
  |--|--|--|--|--|--|
  | hour of the day | 1 891 715 | 25 | 663 | `122479 14` | `122479 18` |
  | day and hour | 1 891 715 | 663 | 663 | `14926 13/Jul/1995:09` | `14926 13/Jul/1995:13` |
  | day | 1 891 715 | 29 | 29 | `134203 13` | `137071 13` |

  The file box reads "1 891 714 requests and a piece of 8 bytes". The row
  of the piece (`1 alyssa.p`; `1 lyssa.p` after `cut -c2-15`; `1 ly` after
  `cut -c2-3`) is drawn in `--warn`.
- Without `sort`, key "hour of the day": 663 rows, 662 runs and the piece;
  the readout says "`uniq -c` counts runs of equal neighbours".
- The UTC switch relabels the keys and, for the key "day", recounts. It is
  computed by the data script; a caption inside the component says "the
  shift is done by a program, not by a stage".
- Opening state: key "hour of the day", with `sort`, as written, the stage
  `uniq -c` chosen.
- Data: `public/data/p03_pipe.json`: for each key, zone and `sort` state
  the 8 first lines in and out of every stage, the line counts, the full
  tally (at most 663 rows).
- Instruction line: "Click a stage: its first lines in, its first lines
  out."

### 3.4 NEW `GrepLines` (slide 32), priority 1

- Draws: twelve lines of the log in monospace (`data-verbatim`), numbered
  with their line number in the file; the matched text of a lit line in
  the accent colour; the typed command above them (`grep -c '…'
  twelve.log`).
- The twelve lines **(c)**, by line number of the file: 1 (status 200,
  6245 bytes) · 4 (304, 0) · 48 (302, 110) · 51 (404, `-`) · 281 (200,
  4045) · 1079 (a `HEAD` request) · 936 332 and 936 360 (13 July,
  09:41:50 and 09:41:55) · 939 693 (13 July, 09:55:26) · 1 092 621 (a host
  with a colon, `pm1:02.freeway.net`) · 1 421 675 (a request with no
  method, status 400, `-`) · the piece `alyssa.p`. Eleven requests and the
  piece; two of the requests end in `-`.
- Controls: four preset buttons, `404`, `" 404 `, `13/Jul/1995:09`,
  `-v GET`; `reset`. The main path presses three of them (slide 32's
  note).
- Readout: the count among the twelve, 2, 1, 3, 3, and beside it the count
  on the whole file, 16 045, 10 845, 14 926, 4069 **(c)**.
- Opening state: no pattern, no line lit.
- Data: `public/data/p03_grep.json` (the lines verbatim and the whole-file
  counts).
- Instruction line: "Pick a pattern; count the lit lines before reading
  the number."

### 3.5 `TextBytes`, changed in P1's build (slide 27)

P1's brief (its 3.3) gives the component the modes `word` and `line` and
one readout, the checksum of the line. P3 needs more, so the change is
specified here and built once, with P1's deck (section 8):

- **The readout label is a prop**, `readout-label`: P1 sets "checksum (the
  last byte of the sum)", P3 sets "sum of the bytes mod 256". The number
  is the same in both: what is left after every whole 256. Slide 26 says
  so in one line.
- **A third mode, `sum`**: the row of characters over the row of bytes as
  in `line`, and three readouts in this order: "sum of the bytes"
  (decimal), "whole 256s", and the readout under its label.
- **A prop `presets`**: a list of `{label, from, to}`; each is a button
  that replaces the text `from` by `to`; `reset` last.
- **One line-end rule for both decks**: in the modes `line` and `sum` the
  line end is a cell, drawn last, `↵` over `0a`, and is in the sum; the
  mode `word` has no line end. P1's line of 31 July 1915 then reads 124
  bytes, sum 5847 = hexadecimal 16 D7, checksum D7 = 215; with `205` for
  `204`: 216; with `240`: 215; its result line 36 bytes and 106, with
  `20.7`: 102 (each is P1's earlier value with 10 added, **(c)** as
  arithmetic; P1's data script recomputes them from the file).
- **Use in P3**: `<TextBytes mode="sum" src="/data/p03_line1.json"
  :presets="[…]" />` with line 1 of the log; presets "6245 → 6246" and
  "6245 → 6254".
- **Numbers (c)**: 87 bytes, sum 5330, 20 whole 256s, 210; with `6246`:
  5331, 20, 211; with `6254`: 5330, 20, 210.
- P1 shows only the readout and one changed character (`205`), named and
  not derived; its For the Curious 6, the swap, goes, since slide 27 here
  owns it. Slides 24–27 therefore count as a recall of P1's picture
  (1.3), taken further: where the number comes from (the sum, the
  remainder), and the swap shown to the room for the first time.
- Instruction line: "Change one character, then swap two; watch the three
  numbers."

### 3.6 Static figures and diagrams (vector, `fig-fill`)

A new family `shell` in `figures/src/` (the design's list of new families
has none for P3; five of the six are diagrams in the diagram variant of
design 6.5):

| File | Slide | Shows |
|--|--|--|
| `viz_shell_process.svg` | 11 | the shell, `wc`, the file; the words passed; the arrows back labelled "output" and "a number when it ends" |
| `viz_shell_streams.svg` | 21 | one program, standard input in, standard output and standard error out, `>` into a file |
| `viz_shell_pipe.svg` | 22 | two programs, the output of the first joined to the input of the second |
| `viz_shell_remainder.svg` | 25, 26 | small squares in rows of 256: state 1, 387 as one row and 131 left over; state 2, 5330 as 20 rows and 210 left over (two files, or one with a `v-click` layer) |
| `viz_shell_time_ruler.svg` | 37, 40 | the 21 characters of `[13/Jul/1995:09:41:55` in monospace cells numbered 1–21, the four fields between colons bracketed under them; state "hour": field 2, characters 14–15, in the accent; state "day and hour": characters 2–15 in the accent |
| `viz_shell_requests_per_hour.svg` | 52 | the 662 hourly counts as a step line on a linear axis; axes "date (July 1995)" and "requests per hour"; no title inside; 13 July 09:00 in the accent |

## 4. The machine check and the CERN link

### 4.1 The machine check (slides 31 and 43)

- **The prompt as a student writes it:** "I have the NASA web server log
  of July 1995, NASA_access_log_Jul95, 205 MB. Lines look like this:
  [lines 1 and 2 of the file]. Which hour had the most requests? Give me
  one command for the terminal."
- **The same as a specification** (run too; shown on the lecture page,
  not on a slide): "One request per line. Field 4 between spaces is the
  time, `[DD/Mon/YYYY:HH:MM:SS`; the zone is −0400 on every line. Count
  the lines for each day and hour as written (characters 2 to 15 of field
  4). Print the largest count with its key. Print also the number of lines
  read and every key that is not a day and an hour. Use only `cut`,
  `sort`, `uniq`, `wc`, `head`, `tail`, `grep`, `awk`; it must run in zsh
  on macOS and in Git Bash."
- **Tools and date:** each free chat tool the room is likely to use and
  one coding agent, on the day the deck is built; for each: name, tier,
  date, whether it ran code or only wrote it. The file cannot be uploaded
  as text; whether a tool takes the 20.7 MB `.gz` is recorded.
- **Five runs** of the first prompt in new chats: how many answered the
  hour of the day and how many one hour of the month.
- **Expected, as an expectation to confirm, never shown as a transcript:**
  a line of the form `awk '{print $4}' FILE | cut -d: -f2 | sort | uniq -c
  | sort -nr | head -1`, which prints `122479 14`: the hour of the day,
  not an hour of the month; no word about −0400; no count of the lines
  read; the piece `alyssa.p` not mentioned. A variant that splits the
  whole line at colons gives 29 rows, because 40 lines, from 4 hosts, have
  a colon in the host name **(c)**. A `sort` without `-n` may or may not
  go wrong, by the padding of `uniq -c`.
- **By hand:** `13/Jul/1995:09`, 14 926 **(c)**.
- **The answer** (slide 31, `<MachineCheck>`): the machine's line and what
  it prints, beside the hand number where that number first exists,
  `grep -c` and 14 926.
- **The check** (slide 43, `<MachineCheck part="check">`): the machine's
  line read stage by stage; the rows of the tally against the hours
  expected; the counts added against the lines read; the clock; a second
  count with `grep -c`.
- **If the tool answers the question as meant:** the slide shows that and
  the same four checks, which then confirm it.
- **CERN practice named:** every selection written in the analysis note.
- **Lecture page:** both prompts in full, each tool's full answer, the
  five runs. The lecturer's pointer to them is in the page's "For the
  lecturer" block (5.5), not in a slide note.
- **Place:** the answer at minutes 58–61, the check at minutes 92–96 of
  118, 22 minutes before the end (decision 11).

### 4.2 The CERN link (slide 51)

- Address: `https://batchdocs.web.cern.ch/local/quick.html`, "Getting
  Started with Local", CERN IT Batch Service documentation; 200 without
  sign-in on 17 Dec 2026.
- Read there that day: "To most people, that means logging into
  lxplus.cern.ch"; the submit file with `executable = hello_world.sh`,
  `output = output/hello.$(ClusterId).$(ProcId).out`, `error =
  error/hello.$(ClusterId).$(ProcId).err`; "output: where the STDOUT of
  the command or script should be written to"; `condor_submit hello.sub`.
- The three lines stand as the page prints them. `$(ClusterId)` has the
  look of something the shell fills in and is not: the caption says who
  fills it in.
- Open the page again on the day of the lecture; copy the three lines from
  it.
- Not to be used on a slide: `https://lxplusdoc.web.cern.ch/` (sign-in
  required on 17 Dec 2026).

## 5. Recap, For the Curious, Check Yourself, glossary, lecture page

### 5.1 Recap (slide 54)

The table of slide 54; its four row labels equal the bolded keywords of
the four section slides: Shell, Filter, Tally, Repeatable.

### 5.2 For the Curious (0 min)

Opened by `layout: section`, `# For the **Curious**`.

1. `` # A Pattern with **Signs**: Lines That End in ` -` `` ·
   from L04 "Signs for One Character" and "Signs for How Many and Where".
   `grep -c ' -$' data/raw/jul95.log` → `19726` **(c)**: `$` is the end of
   the line; a table of `.`, `^`, `$`, `*`.
2. `` # The **Sum** of a Column: `awk` Counts `-` as 0 `` · moved here
   from the main path of the first draft. `awk '{s += $NF} END {print s}'
   data/raw/jul95.log` → `38695973491` (how macOS's `awk` prints it, *at
   build*). Table: bytes sent 38 695 973 491 · ÷ 1 891 714 requests =
   20 455 · ÷ 1 871 988 requests with a size = 20 671 **(c)**. `note-text`:
   "`s += $NF` adds the last field to `s` on every line; `END` runs once,
   after the last line. Text that is no number is added as 0."
3. `` # The Tally in One **Pass**: `awk` with a Table of Counts `` · NEW.
   `awk '{n[substr($4, 2, 14)]++} END {for (k in n) print n[k], k}'
   data/raw/jul95.log | sort -n | tail -n 1` → `14926 13/Jul/1995:09`
   (*at build*): no `sort` before the count.
4. `` # The Last Eight **Bytes** of the `.gz` `` · NEW. `tail -c 8
   data/raw/jul95.log.gz | xxd` → `d8c0 5666 00c0 3b0c` **(c)**: the
   CRC-32 `6656c0d8` and the size 205 242 368, each written lowest byte
   first.
5. `# The File Is 50 108 Whole **Blocks** of 4096 Bytes` · NEW.
   205 242 368 = 50 108 × 4096 **(c)**; a copy cut at the end of a block
   would stop in mid-line. Stated as what the number is consistent with,
   not as the cause.
6. `# The Busiest **Minutes** of 13 July` · NEW. Key `cut -c2-18`: 09:49
   with 405 requests, 09:34 with 342, 09:13 with 337 **(c)**; lift-off at
   09:41:55.
7. `# A Tally by **Status**` · NEW. `awk '{print $(NF-1)}'
   data/raw/jul95.log | sort | uniq -c | sort -n` → nine rows: `1
   alyssa.p`, `5 400`, `14 501`, `54 403`, `62 500`, `10845 404`,
   `46573 302`, `132627 304`, `1701534 200` **(c)**. The piece is the
   smallest row.
8. `` # The Largest **Reply**: `sort` and `sort -n` `` · slide 48 of the
   critics' revision, moved off the main path in the coherence pass (it
   headed the
   skip list). `awk '{print $NF}' data/raw/jul95.log | sort | tail -n 3` →
   `999424`, `99981`, `alyssa.p` · `… | sort -n | tail -n 1` → `6823936`
   (**(c)**, GNU; both systems *at build*). `note-text`: "As text, `99981`
   comes after `999424`: the fourth character decides, `8` after `4`. As a
   number, the largest reply is 6 823 936 bytes." As text the piece comes
   last of all: letters come after digits; `sort -n` reads `-` and
   `alyssa.p` as 0 and puts them first.

Reserve for an early finish (1, Header): 7, then 3, then 2. Item 6 of
this list is not in the reserve: the busiest minute is the seminar's
question. Nor is item 8: its point, text order against number order, is
said on slide 37.

### 5.3 Check Yourself (`<MCQ>`, `code` spans only, each question ≤ 3 lines)

Under `layout: section`, `# Check **Yourself**`; answers on the workbook
page.

1. `wc -l` prints 1 891 714 for the log; a program that reads lines finds
   1 891 715. Why? **The last 8 bytes have no byte 0A** · `wc` skips empty
   lines · `wc` leaves out the first line · the two programs round
   differently.
2. `cut -d' ' -f4 jul95.log | cut -d: -f2 | uniq -c | wc -l` prints 663;
   with `sort` before `uniq -c` it prints 25. Why? **`uniq -c` counts runs
   of equal neighbouring lines** · `sort` removes repeated lines · `uniq`
   needs numbers · `wc -l` counts keys.
3. `grep -c 404` prints 16 045; status 404 stands on 10 845 requests. Why?
   **The text `404` also stands in sizes and paths** · `grep` counts every
   match twice · some lines have two statuses · `-c` counts characters.
4. A line is stamped `[13/Jul/1995:09:41:55 -0400]`. Its time in UTC?
   **13:41:55** · 05:41:55 · 09:41:55 · 09:01:55.
5. A script has no `set -e`. Its second line fails, its last line
   succeeds. Its exit status? **0** · the status of line 2 · 1 · 22.
6. A checksum is the sum of all bytes mod 256. Which change does it miss?
   **Two characters swapped** · one digit raised by 1 · one character
   removed · a space added.

### 5.4 Glossary (`lectures/content/glossary/03.md`, 21 rows)

First defined in this week (design, section 8), with the slide that
explains each (the title as plain text, without the bold marks):

| Term | First on |
|--|--|
| shell | What the Shell Does with a Line |
| command; argument; option | The Parts of a Command |
| path (absolute, relative); working directory | Absolute and Relative Paths |
| standard output; standard error | Output and Errors Are Two Streams |
| standard input; pipe; filter | Standard Input: `<` and the Pipe |
| checksum (derived) | A Checksum by Hand: Add the Bytes |
| remainder | The Sum, Kept in One Byte: the Remainder |
| tally (with "key") | A Tally: One Row per Key, with Its Count |
| script | `rebuild.sh`, Line by Line |
| exit status | Exit Status: `$?` |

Slides 10 and 11 say "the number the program ends with" and "output" in
everyday words; the terms "exit status" and "standard output" first stand
on the slides named above, which define them.

The 16 terms above, and five defined again here in the words of
`terms.json`: file, byte, process, share, mark. Proposed additions to
`terms.json` for this week (not in the design's list, used on slides):
remainder, terminal, prompt, UTC offset.

### 5.5 Lecture page: "For the lecturer" (folded block)

- **Before the lecture:** the terminal in `nasa-log` with `data/raw`
  filled; `bash rebuild.sh` run once in the room, to try the room's
  network (the run downloads 20.7 MB, twice on slide 47). If the network
  fails, slide 47 is read from its recorded output and the script is run
  with the `curl` line commented out.
- **Props:** the 24 strips of 3.1 and their printable sheet; who folds the
  strips left over.
- **Machine check:** both prompts of 4.1 in full, each tool's full answer
  and the five runs are in the page's "Lecture notes" for slides 31 and
  43;
  say so if a student asks for the specification.
- **Skip list and reserve list:** as in the Header.
- **Timings at build:** the seconds of the pipelines of slides 37, 40 and
  47 in zsh on macOS and in Git Bash, with `LC_ALL=C`.

## 6. The seminar

Page `lectures/workbook/docs/seminars/seminar_03.md`, "Seminar 3 · Command
Line" (number to be confirmed by the shared manifest brief), `<!-- ~120
min -->`, started from 2026's `seminar_04.md` and laid out by
`docs/seminar-page-recipe.md`. Shell only: Miniforge and conda come with
the Python seminar, so this page does not copy the recipe's fixed Part 1
block (`conda create … python=3.14 …`, `conda activate analysis`,
`conda env export --from-history > environment.yml`), and its hand-in has
no `environment.yml`; it copies the recipe's fixed hand-in block
otherwise (section 8, item 8). Nothing is handed out; the two logs are
fetched by `curl` from the archive (terms in "Before the session", with
the archive's request on analysis). Every output from a real run in zsh
and in Git Bash (*at
build*); the values below are from this session's runs **(c)**. The
showcase asks questions the lecture did not: the busiest minute, the 404
replies per day. Its numbers are new to the room; only the file's size and
ends repeat, because the file is the same.

**Today's question:** for how long was the server silent in August 1995,
and how is a silence found in a file that only records what happened?

**If time runs short:** leave out section 8; the script of section 9 then
makes the count by minute only.

"Before the session": internet for two downloads per laptop, 20.7 MB and
16.6 MB; about 400 MB of free disk; test the address in the room the day
before.

"For the lecturer" (folded): if the archive does not answer in the room,
or thirty downloads at once stall, the lecturer's own copies of the two
`.gz` files are served on the room's network (from the lecturer's laptop:
`python -m http.server` in the folder that holds them; a USB stick as the
last resort) and the room types the same `curl` line with that address.
The traces may be freely redistributed. Whatever the address, section 6
checks each copy against the SHA-256 printed on the page (July:
`199109ed…9d27488`; August: *at build*), so a copy from the room's network
is the archive's file or is seen not to be.

### Part 1 · Set up (0:00, 15 min)

1. **A shell on every laptop.** macOS: the terminal of VS Code is zsh;
   nothing to install. Windows: `winget install --id Git.Git -e` in the
   system's terminal, then Git Bash as VS Code's default terminal profile.
   **Check:** `echo $SHELL` ends in `zsh` or `bash`.
2. **A folder for today.** `mkdir -p log-seminar/data/raw
   log-seminar/results`, `cd log-seminar`, `export LC_ALL=C`, `pwd`, `ls`.
   **Check:** `pwd` ends in `log-seminar`.
3. **The two logs, fetched now.** `curl -fsS -o data/raw/jul95.log.gz
   https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz`, the same for
   `Aug95` into `data/raw/aug95.log.gz`. **Check:** `wc -c data/raw/*.gz`
   prints 20676672 and 16633316. A failing network shows here, at minute
   5, and the fallback of "For the lecturer" is used.
4. **Ten lines in a file.** New file `data/raw/ten.log` in VS Code, the
   first ten lines of the log pasted from the page; Windows: `LF` in the
   status bar. **Check:** `wc -l data/raw/ten.log` prints 10.

### Part 2 · Showcase (0:15, 48 min with the library card)

**5. Ten lines counted by hand, by a tally and by a checksum** (0:15,
7 min)
- Idea: a small case that can be checked by eye, before the whole file.
- Lines: `wc -l`, `wc -c`, `cut -d' ' -f9 data/raw/ten.log | sort |
  uniq -c`, `shasum -a 256` (the card form of 1.5).
- Output **(c)**: 10 lines; 1009 bytes; `8 200`, `2 304`; SHA-256
  `ea1a8daade33df6047298752bec719b3498f2a0b7988117412c45703b50aca74`.
- **Notice:** whoever reads other digits has one character different
  among 1009, or CRLF line ends (1019 bytes).
- **Ask the room:** why field 9 here, and will it be the status on every
  line of the whole log? (No: a request may hold spaces.)

**6. The whole log: check the copy, unpack it, read both ends, count**
(0:22, 8 min)
- Idea: before any result, the file's checksum, its size, its two ends and
  its number of lines.
- Lines: `gzip -tv data/raw/jul95.log.gz`, the checksum of the `.gz`
  against the page, `gzip -dc … > data/raw/jul95.log`, `wc -c`, `wc -l`,
  `head -n 1`, `tail -n 2`, `tail -c 12 … | xxd`.
- Output **(c)**: `OK` (its wording *at build*); SHA-256
  `199109ed…9d27488`; 205 242 368 bytes; 1 891 714 whole lines, each one
  request; line 1; the last whole line of 28 July 13:32:25 and
  `alyssa.p`; `3439 340a 616c 7973 7361 2e70`.
- **Notice:** the description says 31 days; the file has 27 days and 14
  hours, and ends in the middle of a line.
- **Ask the room:** 205 242 368 ÷ 1 891 714: how long is a line on
  average? (108.5 bytes.)

**7. The busiest minute of the month: a tally grown stage by stage, beside
an LLM's one line** (0:30, 12 min)
- Idea: count by a key; check the counts against the lines read, and the
  rows against the calendar.
- Lines: `cut -d' ' -f4 data/raw/jul95.log | cut -c2-18`, one stage more
  each time: `| sort`, `| uniq -c`, `| sort -n | tail -n 3`; the same with
  `| wc -l` after `uniq -c`; `grep -c '13/Jul/1995:09:49'
  data/raw/jul95.log`. Then live: "Which minute had the most requests?
  One command for the terminal." typed into an LLM with two lines of the
  file, its line pasted and run.
- Output **(c)**: `337 13/Jul/1995:09:13`, `342 13/Jul/1995:09:34`,
  `405 13/Jul/1995:09:49`; `39532`; `405` (the `grep` count *at build*).
- **Notice:** 39 532 rows: 39 531 minutes and one row that is no minute,
  `1 lyssa.p`. The LLM's line and ours may both be right: a minute of the
  day and a minute of the month are different questions (*at build*: what
  it returned in the room's test).
- **Ask the room:** from 1 July 00:00 to 28 July 13:32 there are 27 ×
  1440 + 813 = 39 693 minutes. The tally has 39 531. Where are the other
  162, and which row of the tally shows them? (None: a tally has rows only
  for keys that occur.)

**8. Status 404 per day: what a filter keeps** (0:42, 8 min)
- Idea: every filter drops lines; count what it kept, and compare a count
  with the size of its day.
- Lines: `grep -c '" 404 ' data/raw/jul95.log`; `grep '" 404 '
  data/raw/jul95.log | cut -d' ' -f4 | cut -c2-3 | sort | uniq -c |
  sort -n | tail -n 3`; the same with `| wc -l` after `uniq -c`; `cut -d'
  ' -f4 data/raw/jul95.log | cut -c2-3 | sort | uniq -c | sort -n | tail
  -n 2`; `awk 'BEGIN {print 640 / 100960}'`.
- Output **(c)**: `10845`; `570 07`, `639 19`, `640 06`; `28`; `100960
  06`, `134203 13`; `0.00633914`.
- **Notice:** this tally has 28 rows where the tally of all lines by day
  has 29: `grep` passed on only lines with the text, and the piece is
  gone.
- **Ask the room:** 6 July has the most 404 replies, 640 of 100 960
  requests; 13 July, the busiest day, has 532 of 134 203. Which day has
  the larger share? (0.63% against 0.40%.)

**9. One script from the address to the two counts: `rebuild.sh`,
`set -e`, the exit status** (0:50, 11 min)
- Idea: the lines of sections 6 to 8 in one file; a run that fails must
  say so.
- The script: `#!/usr/bin/env bash`, `set -e`, `export LC_ALL=C`, `mkdir
  -p`, the `curl` and `gzip -dc` lines, the tally by minute into
  `results/per_minute.txt` and the 404 replies per day into
  `results/404_per_day.txt`, `tail -n 1` of each; `bash rebuild.sh`;
  `echo $?`; the checksum of `results/per_minute.txt`, a second run, the
  checksum again.
- Output: `405 13/Jul/1995:09:49`, `640 06` **(c)**; `0`; the same 64
  digits twice (*at build*, per system).
- **Notice:** the script downloads again; the numbers do not change.
- **Ask the room:** delete `set -e`, change one letter of the address,
  run. What is printed, and what is `$?`? (The `curl` error, then the old
  counts; 0. With `set -e`: 22.)

**10. Library card** (1:01, 2 min): `pwd`, `ls`, `cd`, `mkdir -p`;
`export LC_ALL=C`; `curl -fsS -o`; `gzip -tv`, `gzip -dc`; `head -n`,
`tail -n`, `tail -c`; `wc -l`, `wc -c`; `xxd`; `cut -d' ' -f4`,
`cut -c2-18`, `cut -c2-3`; `sort`, `sort -n`; `uniq`, `uniq -c`; `grep`,
`grep -c`, `grep -n`; `awk 'BEGIN {print A / B}'`; `A | B`, `> FILE`;
`bash FILE.sh`, `set -e`, `echo $?`; `shasum -a 256` (and `sha256sum`
only if the two-card form of 1.5 holds).

### Part 3 · The problem (1:03, 45 min)

**11. For how long was the server silent in August 1995?**

Data: `https://ita.ee.lbl.gov/traces/NASA_access_log_Aug95.gz`, fetched in
Part 1; the same archive and terms; 16 633 316 bytes packed, 167 813 770
unpacked, 1 569 898 lines, ending in a 0A **(c)**. In pairs, with any
tools, an LLM too; the answer comes from the shell alone.

1. **Predict**, before any command: August has 31 days. How many rows will
   a tally by day have, and how many a tally by day and hour? One reason.
2. **Solve.** The first and the last hour without a line; the two lines
   on either side of the silence; its length.
3. **Check the machine's work.**
   - By hand: 31 × 24 = 744 hours. How many rows does the tally by day
     and hour have, and how many are missing?
   - The two lines: print them by their line numbers and read their
     times.
   - The counts of the tally added against `wc -l`.
   - The archive's page describes this silence in one sentence. Compare
     it with what was found, after solving.
4. **Hand in**, in the recipe's fixed block, without `environment.yml`
   (no conda yet): the script, `rebuild.sh`, which prints the answer; one
   result line, the two times and the number of hours without a line; the
   check log, three lines, "the prediction, the check, its number", in a
   new `AI_USE.md` in today's folder, in the form kept since Seminar 1.

Folded hints: (1) a tally shows the keys that are there; count its rows
and compare with the calendar; (2) the hours of each day: tally by day and
hour, keep the day, tally again; (3) `grep -n` gives a line's number;
`head -n N | tail -n 2` prints two lines.

One solution **(c)**: the tally by day has 30 rows (no 2 August); by day
and hour 707 rows, 744 − 707 = 37 hours missing; `cut -d' ' -f4
data/raw/aug95.log | cut -c2-15 | uniq | cut -c1-2 | uniq -c` gives 24
hours for every day but two, 15 for 1 August and 20 for 3 August; `grep
-n '03/Aug/1995' data/raw/aug95.log | head -n 1` names line 33 997; `head
-n 33997 data/raw/aug95.log | tail -n 2` prints the lines of 1 August
14:52:01 and 3 August 04:36:13: 37 hours, 44 minutes and 12 seconds. The
archive's page (**read**): "from 01/Aug/1995:14:52:01 until
03/Aug/1995:04:36:13 there are no accesses recorded, as the Web server was
shut down, due to Hurricane Erin."

### Part 4 · Show and discuss (1:48, 12 min)

Two pairs show their lines. Questions for the room: what did the tally
show, and what did it not; which number was expected before the command
ran; what the archive's page gets wrong about its own files. The page
(**read**, 17 Dec 2026) says that the July file runs "Jul 01 to Jul 31"
(the file: to 28 July 13:32:25 **(c)**); that the August file runs "Aug 04
to Aug 31" and is "21.8 MB gzip compressed" (the file: from 1 August,
16 633 316 bytes **(c)**); that the second log is "a total of 7 days"; and
that the timestamp has the form "DAY MON DD HH:MM:SS YYYY" (the file:
`[01/Jul/1995:00:00:01 -0400]`).

### The project step (optional, after Part 4)

For the student's own data file: its bytes, lines, first and last line
and SHA-256 written into the README; a `rebuild.sh` whose first lines
fetch or name the file and print those numbers.

## 7. Timing, gates, facts to verify

### 7.1 Timing by the notes

The shared timing convention of the coherence pass: a demo slide 3 min,
plus 1 min for each predicted press beyond three; a `FormulaSteps` slide 2
to 3 min; the room 5 to 8 min, stated in the note; clips counted (this
deck has none); the main path aimed at 110 to 118 min and 50 to 62 slides.
Re-timed on it, against the critics' revision's 58 slides and 122 min
(old numbers in section 10): its slide 48 (the largest reply) is cut from
the main path to For the Curious 8; its slide 14 (the paths table) is folded into the caption of
`PathWalk`; its slide 41 (`sort -n`) becomes the last step of the live
slide 37; its quick check 39 (the extra row) becomes an `**Ask:**` on the
`PipeStages` slide 38; every demo plans three presses; the `FormulaSteps`
slides 25, 26, 36 and 39 go from 1.5 to 2 min.

| Block | Slides | Minutes | Ends at minute |
|--|--|--|--|
| Front | 1–6 | 9.5 | 9.5 |
| The Shell | 7–17 | 21.5 | 31 |
| One Filter at a Time | 18–33 | 34 | 65 |
| A Tally by Key | 34–45 | 35 | 100 |
| Repeatable | 46–54 | 18 | 118 |
| Main path | 54 | 118 | |

Inside it: the data-set slide 3 min; the machine check 7 min, the answer
(slide 31) at minutes 58–61 and the check (slide 43) at 92–96 (decision
11); CERN 2 min; five demo slides 15 min, three presses each; the room 7
min; four quick checks 4 min; the recall slides 11 and 23, 3.5 min, and
the recall block 24–27, 9 min; three live slides 12.5 min. The new ideas
of the last part are the script, the exit status and `set -e` (slides
47–50, 10 min); after the last of them 7 minutes remain: CERN, the figure,
the answer, the recap. The checksum, with its five ideas (the sum, the
remainder, what a sum misses, SHA-256, the check against the source), ends
at minute 56. For the Curious, Check Yourself, Glossary: 0 min. Seminar:
15 + 48 + 45 + 12 = 120 min.

### 7.2 Gates

`pnpm qa --only 03-the-command-line` with the style checker failing;
`pnpm timing:check`; `scripts/check-demos.mjs` (with the `data-verbatim`
exemption of section 8); `node scripts/slide-words.mjs 03-the-command-line
--max 25`; `mkdocs build --strict` (without `-q`); screenshots read as
contact sheets, the magic-move slides (15, 16, 19, 22, 37, 47, 50) at
every click; heavy renders under `flock /tmp/slidev-stage-shots.lock`.
`pnpm qa:runners` has nothing to run: the deck has no runner block.

### 7.3 House rules restated

No library call and no Python on a slide; no question-first slide; no
slogan and no teaser (the lift-off is said once, on slide 52); no
reference to another lecture in visible text and no pointer to a later
slide in a note; U+2212 in prose, the hyphen where the file's or a
command's bytes are the point; no space before %; a thin space from five
digits up, four-digit numbers closed; ÷ in running arithmetic, a stacked
fraction in a `FormulaSteps` step that defines a quantity, "/" only in
code and paths; an en dash in a range; no week number in a note; every
figure vector, every axis linear; one line for zsh and Git Bash, two cards
only for real messages that differ (and for `sha256sum`, if `shasum` fails
in Git Bash at build); no
`grep -P`, `sed -i`, `man`, `tree`; the deck never sends the room to a
file or to the workbook; nothing is counted per host.

### 7.4 Facts to verify or record at build

1. On macOS and in Git Bash, with and without `export LC_ALL=C`: what
   `cut`, `sort`, `grep` and `awk` do on the 8 lines with bytes above 127
   (`Illegal byte sequence`, `binary file matches`), and whether the line
   must move from slide 37 to slide 30 (1.5).
2. The seconds of the pipelines of slides 37, 40 and 47 on both
   systems (Linux, 16 cores: 0.4 s under `LC_ALL=C` **(c)**); the seconds
   of the download and of `gzip -dc` in the lecture room.
3. The padding of `wc` and `uniq -c` on both systems, and whether a plain
   `sort` of the tally goes wrong on either (slide 37's "If asked");
   whether macOS `cut` also ends the piece with a 0A, so that `cut … |
   wc -l` prints 1 891 715 there too (slide 39).
4. For the Curious 8 on both systems: `sort | tail -n 3` gives `999424`, `99981`,
   `alyssa.p` and `sort -n | tail -n 1` gives `6823936` (GNU **(c)**).
5. How `awk` prints 38 695 973 491 on macOS (For the Curious 2), and
   whether macOS's `awk` finds 8 to 56 fields too (slide 44).
6. The output of `gzip -tv` and of `xxd` (its offset column) on both
   systems (slides 23, 29).
7. The wording of the three error messages on both systems (slide 17) and
   of `cd` to a missing folder (`PathWalk`).
8. The run of slide 50: without `set -e` the old count is printed and `$?`
   is 0; with it `$?` is 22.
9. McIlroy's sentence, its date (11 October 1964) and a citable source
   (slide 2); the year Unix got pipes and the sign `|` (1973: McIlroy, "A
   Research Unix Reader", 1987; Ritchie, "The Evolution of the Unix
   Time-sharing System", 1979).
10. The address and the terms of the archive on the day of the lecture;
    the SHA-256 of the `.gz` against `199109ed…9d27488`; the page's
    sentences quoted in 1.1 and in the seminar's Part 4 still there.
11. `https://batchdocs.web.cern.ch/local/quick.html` still public and
    still showing the three lines; lxplus named there (slide 51).
12. NASA's page for STS-70 still giving 9:41:55 a.m. EDT (slide 52).
13. The machine check: the real answers of each tool, the five runs,
    whether any tool takes the 20.7 MB `.gz`.
14. The August numbers on the seminar's systems, the SHA-256 of the
    August `.gz`, and Hurricane Erin as the archive's stated reason
    (quoted from its page, not checked elsewhere).
15. The seminar's new counts on both systems: `405 13/Jul/1995:09:49`,
    39 532 rows, `grep -c '13/Jul/1995:09:49'`; `640 06`, 28 rows.
16. The room activity timed once with eight people and 24 strips (7 min
    planned).
17. The answers of section 8 from the shared manifest brief and from
    P1's build.
18. Whether `shasum -a 256` runs in Git Bash (Git for Windows' Perl
    `shasum`), on the Git for Windows release of the build day; the result
    fixes the SHA-256 card form for this deck, P12 and every seminar page
    (1.5), and goes to the shared brief at once.
19. The seminar's Part 1 and hand-in against the recipe's fixed blocks as
    they stand at build (section 6).

## 8. What this brief asks of the other briefs

This file is the only one this revision edits; the items below are for the
shared manifest brief, the P1 brief, the seminar recipe and the design.
Items 1, 2, 3 and 5 were settled in the cross-course coherence pass of
17 Dec 2026 and are restated here in the form agreed.

1. **Title form (all decks), settled.** Every title carries one bold
   keyword, with this brief's rule for a title that ends in a command
   (decision 14); the shared manifest brief rules it, and P4 adds its
   keywords.
2. **`TextBytes` (P1's build), settled.** The mode `sum`, the prop
   `presets`, the readout label as a prop and the line-end rule of 3.5:
   the line end is a cell and is in the sum. P1: 124 bytes, 5847 =
   hexadecimal 16 D7, checksum D7 = 215; `205` gives 216; `240` gives 215;
   its result line 106, and 102 with `20.7`. P1's readout label is
   "checksum (the last byte of the sum)"; P1 shows the readout and one
   changed character, named and not derived, and its For the Curious 6
   (the swap) goes, since slide 27 here owns it.
3. **The ledger (design, section 5) and `terms.json`, settled.** The
   remainder is laddered first here (slides 25–26: 387 = 1 × 256 + 131;
   5330 = 20 × 256 + 210). P4's slide 29 becomes a recall in this deck's
   sentence form, "what is left after every whole 256 is taken out", put
   on its own numbers (824 = 68 × 12 + 8: what is left after every whole
   12), with `%`; P6 uses it for a bucket. `terms.json`: "remainder" first
   defined in P3.
4. **`check-demos.mjs` (design 6.4).** Spans of class `data-verbatim`
   (bytes of a file, typed commands) are exempt from "no hyphen before a
   digit" and from `fmt.js`; `GrepLines`, `PipeStages` and `TextBytes`
   need it for `-0400`, `- -` and `-n 1`.
5. **Parts and the machine check (design 6.1), settled.** P3 keeps four
   parts (decision 10). The machine check is two slides, by design 6.1 row
   10 as revised: the answer at minutes 58–61, the check (`part="check"`)
   at 92–96, 22 minutes before the end (decision 11).
6. **Seminar number and file name; the archive prefix for the 2026
   decks** (as before).
7. **The `FormulaSteps` subset.** The stated subset (`\div`, `\frac`,
   `\times`, `\approx`, `\leftarrow`, `|`, `e^{}`, `%`) names operators.
   This deck also needs `\text{}` for words and `\,` for the thin space in
   numbers, and writes an ellipsis and clock times inside `\text{}` (slides
   39 and 41). The shared brief should say that `\text{}` and `\,` belong
   to the subset, or how words and thin spaces are set without them.
8. **The seminar recipe before conda.** The recipe's fixed Part 1 block
   assumes conda; Seminar 3 comes before Miniforge (and so, by the run
   sheet, does Seminar 2). The recipe should state that a seminar before
   the Python week skips the Part 1 block and hands in the fixed block
   without `environment.yml`. Then P12's data-slide line, "every hand-in
   so far was one script and an environment file", is not true of this
   seminar: P12 should say "one script, and from the Python seminar on an
   environment file", or count from that seminar.
9. **The SHA-256 card.** The result of fact 18 (7.4), whether
   `shasum -a 256` runs in Git Bash, sets one card form for this deck,
   P12 and every seminar page; the shared brief records it.

## 9. Critic notes

Slide numbers in this section are those of the critics' revision (58
slides); section 10 maps them to the present numbers.

All 27 issues were taken up. Where the fix differs from the one proposed,
or the issue was right only in part:

- **1 (the last part).** Done: the checksum stands on slides 25–30, behind
  the slide that shows the file's bytes, and the last part is 18 min. The
  move has a cost the issue did not name: the machine check starts at
  minute 91, outside the design's 50–80 (decision 11; section 8, item 5).
  The step "the file's checksum" became step 4 of the eight on slide 6.
  The check against the source gained a reason to be where it is: it
  settles whether the piece `alyssa.p` is a broken download.
- **2 (the split).** Done, with `# A **Tally** by Key` in the place of the
  proposed `# A Tally by **Key**`, so that the Recap label is "Tally" and
  not "Key". Labels: Shell, Filter, Tally, Repeatable.
- **3 (titles).** Done here, and put to the shared brief (section 8, item
  1), since P4's brief has the same gap.
- **5 (slide 17).** The second option: the 2026 title `What the Shell
  **Replaces**`, the quotes in the caption.
- **7 (forward references).** Done. The notes keep "step N of the eight":
  it points back to slide 6, not forward. Slide 49's "If asked" names For
  the Curious for the `awk` sum, as P1's notes do, without a slide number.
  Slide 24's note asks the room whether the copy was cut on the way; slide
  30 answers it six slides on, in the same sub-part.
- **9 (words).** Slide 10's "3 words" was right and now names them. On
  slide 13 the proposed "three arguments" would contradict slide 12, where
  `-l` is an option and not an argument; the task now asks for the files
  `wc` looks for (two), and the answer counts 4 words, the last 3 handed
  to `wc`.
- **12 and 13 (`TextBytes`, the remainder).** Done on this side (slides
  25–28, 3.5, 1.4); the changes to P1's component, P1's numbers and the
  ledger are requests (section 8), since this revision edits one file.
  One slide was added, so that the remainder has its own slide and
  picture.
- **14 (`sort -n`).** Done, in another place: the proposed `awk
  '{print $NF}'` cannot stand on the slide of the tally, eight slides
  before `awk` is defined. Slide 41 keeps `sort -n` on the tally with one
  line of definition; the real failure is slide 48, after `awk`. Its
  outputs are computed: the text order ends `999424`, `99981`,
  `alyssa.p`, so the command is `tail -n 3`, not `tail -n 1` (which
  prints the piece).
- **16 (one pipeline four times).** Done: slide 31 of the first draft is
  cut and `PipeStages` has the switch.
- **17 (`awk` sum).** Done: For the Curious 2. The two means stand on
  slide 49 as the caption.
- **20.** Done. The twelve lines of `GrepLines` still hold one host name
  with a colon, as a verbatim line; nothing is counted by it.
- **21.** The first option: the page's lines verbatim, with the caption.
- **24.** Done. The reserve list differs from the proposed one: the
  busiest minute is now the seminar's showcase question (issue 26), so the
  reserve is For the Curious 7, 3 and 2.
- **25.** Done; two of the unmarked numbers were also wrong or loose. "8
  to 59 fields" is 8 to 56 as `awk` splits (59 counts single spaces).
  "Five working days and a weekend" is now the three weekends named with
  their counts. The pipe's year stays *verify*, with two sources.
- **26.** Done: showcase sections 7 and 8 are new questions with computed
  outputs, and section 9's script builds those counts. Section 6 keeps the
  file's own size and ends. The downloads moved to Part 1, where a failing
  network shows at minute 5.
- **27.** Done, with the wording corrected: `set -o pipefail` makes the
  pipe's status that of the last stage that failed, not "the first
  failure".

## 10. Coherence pass, 17 Dec 2026

Eight rules shared by all briefs were applied to this one:

1. **Division.** `FormulaSteps` keeps to the stated subset (1.4; `\ldots`
   became `\text{…}` on slide 39, the clock times `\text{}` on slide 41); a
   stacked fraction where a step defines a quantity (slides 20, 45), ÷ in
   running arithmetic, "/" only in code and paths (slide 5's time pattern
   now in code). The fraction bar is received from P1 (1.3); slide 45
   writes the share first as part over whole.
2. **Numbers.** Four-digit numbers closed everywhere in the brief and on
   the slides (5330, 4069, 2858, 1009, 1440, 4096, …), five digits and up
   with the thin space; no space before % (already so).
3. **The checksum.** `TextBytes` counts the line end as a cell of the
   sum; its readout label is a prop; slide 26 ties "the last byte of the
   sum" to the remainder; P1 drops its swap, which slide 27 owns; the
   remainder is laddered here first and P4 recalls it (section 8, items
   2–3). The SHA-256 card has one form, `shasum -a 256` in one card, set by
   a test at build (1.5; 7.4, fact 18).
4. **Hand-ons.** The seminar's hand-in now has the check log; no
   `environment.yml` before conda, which P12's sentence must allow for
   (section 8, item 8).
5. **Seminar form.** The recipe's fixed hand-in block, without the conda
   Part 1 block (section 6).
6. **Timing.** Re-timed on the shared convention: 54 slides, 118 min
   (7.1). The machine check is two slides, at minutes 58–61 and 92–96.
7. **Links in words.** The lecture page names lectures by title, with the
   notion in brackets; the two `**Say:**` lines name no week (1.3).
8. **Frame.** Titles already carried one bold keyword; the data script is
   `figures/src/p03_data.py`; the figures keep the family prefix
   `viz_shell_`; the cover's aims are among the four keys.

Old slide numbers (the critics' revision) → present ones: 1–13 → 1–13 ·
14 → folded into 14 · 15 → 14 · 16–31 → 15–30 · 45 → 31 · 32–38 → 32–38
· 39 → an `**Ask:**` on 38 · 40 → 39 · 41 → the last step of 37 · 42–44
→ 40–42 · 46 → 43 · 47 → 44 · 48 → For the Curious 8 · 49 → 45 · 50–58
→ 46–54.

## 11. Changes after the course review, 22 Dec 2026

The deck now differs from section 2 in these places (review items 3.1 to
3.4 and error 24 of `2026-12-22-course-2027-review.md`). Slide numbers are
the deck's present ones; the main path has 60 slides, 125 min.

- **31** shows the answers only (14 926 in all five); the machine's command
  line and 122 479 wait for 45 and 46, when every program in them is known.
- **37, new:** `` `LC_ALL=C`: `sort` by the Number of Each **Byte** ``. Four
  letters: `a A b B` under US English, `A B a b` under `C` (GNU `sort` on
  Linux; macOS and Git Bash to record). `export LC_ALL=C` is typed here
  and no longer opens the live slide (decision 12: still typed once).
- **44, new:** `awk`'s `$1`, `NF`, `$NF`, `$(NF-1)`, one a click, on line 1
  and on line 1 421 675 (8 fields), with the figure `viz_p03_awk_fields`.
- **45, new:** the machine's line stage by stage, beside the hand's.
- **46:** the check, after `awk` (was 43, before it).
- **47:** the two tests only; **48:** the share only.
- **49, new:** which requests have no size, by status, and the two means.
- **51:** `shasum -a 256 -c jul95.sha256` after the `curl` line; the outputs
  of 51, 55 and 59 carry its OK line. **52** is the second click of 51 on
  its own slide: with the whole script shown, the three cards left the frame.
  The tally's line, 95 characters, is broken after a `|`.
- **56, new:** `Aug95` in the address: without the checksum line August's
  busiest hour, 6321 on 31 August at 11:00, exit status 0; with it, FAILED
  and 1.
- Seminar 3 keeps the checksum in `jul95.sha256` (its section 6) and checks
  it in `rebuild.sh` (its section 9).
