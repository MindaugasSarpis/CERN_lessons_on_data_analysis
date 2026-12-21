# P3 · The Command Line: the numbers

Computed and read on 17 December 2026 for the brief
`docs/superpowers/specs/2027-briefs/P3-03-the-command-line.md` (not edited).
Every number below comes from the script
`figures/src/data2027/p3_03_the_command_line.py`, run as

```bash
~/micromamba/envs/figures/bin/python -I figures/src/data2027/p3_03_the_command_line.py
```

It reads the two `.gz` files from the cache
`~/claude_sessions/data-cache/course2027/p3/` (fetched there from their public
address if missing), checks each SHA-256 below, unpacks in memory and writes
`lectures/content/data2027/p3.json` (157 numbers: name → value, unit, how) and
the demo tables `p3_pipe.json` (79 kB, `PipeStages`), `p3_grep.json`
(`GrepLines`), `p3_line1.json` (`TextBytes`, sum mode), `p3_slips.json` (the
24 slips) and `p3_requests_per_hour.csv` (662 hours, the figure of slide 52).
Standard library only; no package was added to the `figures` env. Two runs
gave byte-identical files and identical printouts (about 26 s each).

The shell programs are emulated as GNU coreutils 9.5, GNU grep 3.11 and
gawk 5.3.0 behave under `LC_ALL=C` (see the script's docstring). The
numbers most sensitive to that emulation were checked once against the real
programs on the unpacked file: the `awk` sum, `sort`/`sort -n` of the last
field, `awk '$(NF-1) == 404'`, `$NF == "-"`, `$NF != "-"`, every `grep -c` of
the brief, `grep -c ' -$'` (19 726, For the Curious 1), the tallies by hour,
day and hour, minute, status and 404 per day, the rows without `sort`, the
whole-line `cut -d: -f2` (29 rows), the one-pass `awk` tally (For the Curious
3: `14926 13/Jul/1995:09`), `awk 'BEGIN {print 640 / 100960}'`
(`0.00633914`) and the August `uniq` pipeline. All agreed.

Nothing is counted or printed per host (the archive's request): the lines
with a colon in the host name are counted (40) with the number of distinct
host fields (4); no name is kept. The twelve lines of `GrepLines` and the 24
slips are lines of the log verbatim, as the brief plans ("The traces may be
freely redistributed").

## Data sets

| Data set | Address | Licence / terms (the source's own page) | Size | SHA-256 | Status |
|--|--|--|--|--|--|
| Access log of NASA KSC's web server, July 1995 | `https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz` (page `https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html`) | "The traces may be freely redistributed." · "Please do not however attempt any analysis beyond general traffic patterns." | `.gz` 20 676 672 bytes; unpacked 205 242 368 bytes; 1 891 714 lines ended by 0A and a last piece of 8 bytes (`alyssa.p`), 1 891 715 lines read | `.gz` `199109ed0f273e095da6ccd5fc9dc4cd8bb58daa06d62135e62090fea9d27488`; unpacked `96551161b5bdcaacbc3c17fa108191c478fb35dfe87895c16e34a8f6552bf29a` | verified (fetched, HTTP 200) |
| Access log of NASA KSC's web server, August 1995 (seminar problem) | `https://ita.ee.lbl.gov/traces/NASA_access_log_Aug95.gz` (same page) | same page, same terms | `.gz` 16 633 316 bytes; unpacked 167 813 770 bytes; 1 569 898 lines, ends in 0A | `.gz` `14995aed0ba4558ab832613ebea9a3ef2d87cb4297fc67f5694e0032bbb6b788`; unpacked `c656a5665fcf9c8442bc9e09762de1411f1b97e7bbee65803c6738cdde4cf302` | verified (fetched, HTTP 200) |

Credit, from the page: "The logs was collected by Jim Dumoulin of the
Kennedy Space Center, and contributed by Martin Arlitt ( … ) and Carey
Williamson ( … ) of the University of Saskatchewan."

## Published numbers and facts, opened 17 Dec 2026

| Fact | Value | Source | Quoted line |
|--|--|--|--|
| The archive's file sizes | July 20.7 MB packed, 205.2 MB unpacked; August 21.8 MB packed, 167.8 MB unpacked | `https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html` | "Jul 01 to Jul 31, ASCII format, 20.7 MB gzip compressed , 205.2 MB uncompressed, and Aug 04 to Aug 31, ASCII format, 21.8 MB gzip compressed , 167.8 MB uncompressed." |
| The archive's count | 3 461 612 requests | same | "In this two week period there were 3,461,612 requests." |
| The archive's periods | 31 days; "7 days" | same | "The first log was collected from 00:00:00 July 1, 1995 through 23:59:59 July 31, 1995, a total of 31 days. The second log was collected from 00:00:00 August 1, 1995 through 23:59:59 Agust 31, 1995, a total of 7 days." |
| Timestamp as described | "DAY MON DD HH:MM:SS YYYY", zone −0400 | same | "timestamp in the format "DAY MON DD HH:MM:SS YYYY", … The timezone is -0400." |
| The August silence | 01/Aug/1995:14:52:01 to 03/Aug/1995:04:36:13 | same | "Note that from 01/Aug/1995:14:52:01 until 03/Aug/1995:04:36:13 there are no accesses recorded, as the Web server was shut down, due to Hurricane Erin." |
| Lift-off of STS-70 | 13 July 1995, 9:41:55.078 a.m. EDT | `https://www.nasa.gov/mission/sts-70/` | "Launched: July 13, 1995 at 9:41:55.078 a.m. EDT" (also "Space Shuttle: Discovery", "Launch Pad: 39B") |
| CERN batch quick start | public, HTTP 200 without sign-in | `https://batchdocs.web.cern.ch/local/quick.html` | "To most people, that means logging into lxplus.cern.ch"; "executable            = hello_world.sh"; "output                = output/hello.$(ClusterId).$(ProcId).out"; "error                 = error/hello.$(ClusterId).$(ProcId).err"; "output: where the STDOUT of the command or script should be written to."; "$ condor_submit hello.sub" |
| lxplus docs | redirects to CERN sign-in (`auth.cern.ch`) | `https://lxplusdoc.web.cern.ch/` | — (not for a slide, as the brief says) |
| McIlroy's memo | 11 Oct 1964 | transcription of the scanned page, `https://thocp.callapple.org/biographies/papers/pipeline_mcIllroy.htm` (Ritchie's copy at `nokia.com/bell-labs/about/dennis-m-ritchie/mdmpipe.html` answered 403 on 17 Dec 2026, its old `bell-labs.com/usr/dmr` address 410) | "We should have some ways of coupling programs like garden hose--screw in another segment when it becomes necessary to massage data in another way. This is the way of IO also," … "K. D. McIlroy Oct. 11 1964" |
| McIlroy on the memo | a 1964 Multics document | R. Farrow, interview with Doug McIlroy, ;login: Spring 2016, `https://www.usenix.org/system/files/login/articles/login_spring16_05_mcilroy.pdf` | "This led me to write (in a 1964 Multics document) about screwing processes together like garden hose." … "Subsequently, Ken polished the implementation by introducing the distinctive pipe symbol, "\|"" |
| Pipes, by edition | pipes in v3, the sign `\|` in v4 | M. D. McIlroy, "A Research UNIX Reader: Annotated Excerpts from the Programmer's Manual, 1971–1986", `https://www.cs.dartmouth.edu/~doug/reader.pdf` | "The appearance of pipes elevated standard-in-standard-out design to the status of a 'philosophy' (v3)." · "Thompson proposed the appealing infix \|. Thus naturalized, pipelines became describable in just four sentences in v4." |
| Pipes, by year | 1972 | D. M. Ritchie, "The Evolution of the Unix Time-sharing System", copy at `https://www.read.seas.harvard.edu/~kohler/class/aosref/ritchie84evolution.pdf` | "Pipes appeared in Unix in 1972, well after the PDP-11 version of the system was in operation, at the suggestion (or perhaps insistence) of M. D. McIlroy" · "The pipe notation using '<' and '>' survived only a couple of months; it was replaced by the present one that uses a unique operator" |

## Observed once (a run, not a file)

| What | Value | How |
|--|--|--|
| `curl -fsS` on a wrong file name at the archive | `curl: (22) The requested URL returned error: 404`, exit status 22 | `curl -fsS -o /dev/null https://ita.ee.lbl.gov/traces/NASA_access_log_Jul96.gz; echo $?` |
| The tally by day and hour, timed | 0.39 s, 0.39 s under `LC_ALL=C`; 1.10 s, 1.14 s under `en_US.utf8`; identical output | GNU coreutils 9.5, 16 cores, WSL2 |
| `grep -c -v GET` by implementation | GNU grep 3.11: 4069; ugrep 7.8.4: 4068 | both under `LC_ALL=C` on the unpacked file |
| `grep -c '31/Jul/1995'` | `0`, exit status 1 | GNU grep 3.11 |

## Every number

`From` names the file (the July or August `.gz` at the addresses above,
SHA-256 checked) or the published page. `How` is the computation as the
script does it, written as the shell line it reproduces. The values are
the JSON values of `p3.json`; a list is written as JSON.

| Name | Value | Unit | From | How |
|--|--|--|--|--|
| `404_day13_day28` | [532, 94] | requests | `NASA_access_log_Jul95.gz` | 404 replies on 13 and 28 July |
| `404_shares` | {"06": 0.00633914, "13": 0.00396414, "all": 0.0057329} |  | `NASA_access_log_Jul95.gz` | 404 replies / requests of the day; awk prints %.6g: 640/100960 -> 0.00633914 |
| `404_sortn_tail3` | [[570, "07"], [639, "19"], [640, "06"]] | [count, key] | `NASA_access_log_Jul95.gz` | ... \| sort -n \| tail -n 3 |
| `404_sum` | 10845 | requests | `NASA_access_log_Jul95.gz` | sum of the rows |
| `archive_total_requests` | 3461612 | requests | both `.gz` | July requests + August requests |
| `aug_bytes` | 167813770 | bytes | `NASA_access_log_Aug95.gz` | wc -c unpacked |
| `aug_days_missing` | [2] | day of August | `NASA_access_log_Aug95.gz` | days without a line |
| `aug_ends_with_0a` | true |  | `NASA_access_log_Aug95.gz` | nothing after the last 0A |
| `aug_first_last_time` | ["[01/Aug/1995:00:00:01", "[31/Aug/1995:23:59:53"] | text | `NASA_access_log_Aug95.gz` | field 4 of the first and last line |
| `aug_gap` | ["1995-08-01T14:52:01", "1995-08-03T04:36:13", "37:44:12"] | [from, to, h:mm:ss] | `NASA_access_log_Aug95.gz` | the two lines on either side of the silence |
| `aug_gap_lines` | ["192.94.94.33 - - [01/Aug/1995:14:52:01 -0400] \"GET /shuttle/countdown/video/livevideo.jpeg HTTP/1.0\" 200 40960", "n1031657.ksc.nasa.gov - - [03/Aug/1995:04:36:13 -0400] \"GET /ksc.html HTTP/1.0\" 200 7280"] | text | `NASA_access_log_Aug95.gz` | head -n N \| tail -n 2 |
| `aug_grep_n_03Aug_first` | 33997 | line number | `NASA_access_log_Aug95.gz` | grep -n '03/Aug/1995' \| head -n 1 |
| `aug_gz_bytes` | 16633316 | bytes | `NASA_access_log_Aug95.gz` | len of the .gz fetched from https://ita.ee.lbl.gov/traces/NASA_access_log_Aug95.gz |
| `aug_gz_sha256` | "14995aed0ba4558ab832613ebea9a3ef2d87cb4297fc67f5694e0032bbb6b788" | hex | `NASA_access_log_Aug95.gz` | SHA-256 of the .gz |
| `aug_hours_missing` | 37 | hours | `NASA_access_log_Aug95.gz` | 744 - rows |
| `aug_hours_per_day_not24` | {"01": 15, "03": 20} | hours | `NASA_access_log_Aug95.gz` | days with fewer than 24 hours with a line |
| `aug_requests` | 1569898 | lines | `NASA_access_log_Aug95.gz` | wc -l |
| `aug_rows_day` | 30 | rows | `NASA_access_log_Aug95.gz` | tally by day |
| `aug_rows_day_hour` | 707 | rows | `NASA_access_log_Aug95.gz` | tally by day and hour |
| `aug_sha256` | "c656a5665fcf9c8442bc9e09762de1411f1b97e7bbee65803c6738cdde4cf302" | hex | `NASA_access_log_Aug95.gz` | SHA-256 unpacked |
| `aug_uniq_pipeline_not24` | {"01": 15, "03": 20} | hours | `NASA_access_log_Aug95.gz` | cut -c2-15 \| uniq \| cut -c1-2 \| uniq -c, rows not 24 |
| `aug_uniq_pipeline_rows` | 30 | rows | `NASA_access_log_Aug95.gz` | rows of that pipeline |
| `awk_nf_min_max` | [8, 56] | fields | `NASA_access_log_Jul95.gz` | NF as awk splits (runs of spaces and tabs) over the requests |
| `awk_nf_piece` | 1 | fields | `NASA_access_log_Jul95.gz` | NF of the piece |
| `awk_not_dash_lines` | 1871989 | lines | `NASA_access_log_Jul95.gz` | awk '$NF != "-"' \| wc -l (the piece included) |
| `awk_status_404` | 10845 | lines | `NASA_access_log_Jul95.gz` | awk '$(NF-1) == 404' \| wc -l |
| `bits_per_byte_values` | 256 | values | arithmetic | 2^8 |
| `busiest_hour_over_mean` | 5.2 |  | `NASA_access_log_Jul95.gz` | 14 926 / mean hour |
| `bytes_div_87` | 2359108 | lines | `NASA_access_log_Jul95.gz` | file bytes / 87, rounded: lines if every line were as long as line 1 |
| `bytes_per_request_mean` | 108.5 | bytes | `NASA_access_log_Jul95.gz` | file bytes / requests |
| `bytes_sent_mean_all` | 20456 | bytes | `NASA_access_log_Jul95.gz` | sum / 1 891 714 requests |
| `bytes_sent_mean_with_size` | 20671 | bytes | `NASA_access_log_Jul95.gz` | sum / requests with a size |
| `bytes_sent_sum` | 38695973491 | bytes | `NASA_access_log_Jul95.gz` | awk '{s += $NF} END {print s}' (- and the piece add 0) |
| `colon_host_distinct` | 4 | hosts | `NASA_access_log_Jul95.gz` | distinct such host fields (count only) |
| `colon_host_lines` | 40 | lines | `NASA_access_log_Jul95.gz` | requests whose host field holds a colon (no host printed) |
| `cut_colon_hour14` | 122479 | lines | `NASA_access_log_Jul95.gz` | hour 14 under that cut |
| `cut_colon_hours_losing` | {"12": 6, "16": 12, "19": 22} | lines | `NASA_access_log_Jul95.gz` | hours whose count drops when the whole line is cut at colons |
| `cut_f4_head2` | ["[01/Jul/1995:00:00:01", "[01/Jul/1995:00:00:06"] | text | `NASA_access_log_Jul95.gz` | cut -d' ' -f4 \| head -n 2 |
| `cut_f4_lines` | 1891715 | lines | `NASA_access_log_Jul95.gz` | cut -d' ' -f4 \| wc -l |
| `cut_hour_head2` | ["00", "00"] | text | `NASA_access_log_Jul95.gz` | ... \| cut -d: -f2 \| head -n 2 |
| `cut_hour_sort_tail2` | ["23", "alyssa.p"] | text | `NASA_access_log_Jul95.gz` | ... \| cut -d: -f2 \| sort \| tail -n 2 |
| `day13_as_written_utc` | [134203, 137071] | requests | `NASA_access_log_Jul95.gz` | requests of 13 July, as written and by UTC day |
| `day_hour_sortn_tail3` | [[10214, "13/Jul/1995:10"], [11567, "13/Jul/1995:08"], [14926, "13/Jul/1995:09"]] | [count, key] | `NASA_access_log_Jul95.gz` | cut -c2-15 \| sort \| uniq -c \| sort -n \| tail -n 3 |
| `day_max` | [134203, 13] | [count, day of July] | `NASA_access_log_Jul95.gz` | busiest day |
| `day_sortn_tail2` | [[100960, "06"], [134203, "13"]] | [count, key] | `NASA_access_log_Jul95.gz` | cut -c2-3 \| sort \| uniq -c \| sort -n \| tail -n 2 |
| `days_with_requests` | 28 | days | `NASA_access_log_Jul95.gz` | rows of the tally by day that are days |
| `fields23_dash_requests` | 1891714 | lines | `NASA_access_log_Jul95.gz` | requests with fields 2 and 3 both - |
| `fields_200_6245_bytes` | [50, 48, 48, 32, 54, 50, 52, 53] | byte values | `NASA_access_log_Jul95.gz` | bytes of the last two fields of line 1 |
| `fields_200_6245_hex` | "32 30 30 20 36 32 34 35" | hex | `NASA_access_log_Jul95.gz` | the same in hexadecimal |
| `fields_200_6245_sum` | [387, 1, 131] | [sum, whole 256s, remainder] | `NASA_access_log_Jul95.gz` | sum and divmod 256 |
| `grep_c` | {"\" 404 ": 10845, "''": 1891715, "-v GET": 4069, "13/Jul/1995:09": 14926, "13/Jul/1995:09:49": 405, "31/Jul/1995": 0, "404": 16045} | lines | `NASA_access_log_Jul95.gz` | grep -c PATTERN (fixed text) over the lines read; grep exits 1 when the count is 0 |
| `grep_c_13Jul_09` | 14926 | lines | `NASA_access_log_Jul95.gz` | grep -c '13/Jul/1995:09' |
| `grep_twelve_counts` | {"\" 404 ": 1, "-v GET": 3, "13/Jul/1995:09": 3, "404": 2} | lines | `NASA_access_log_Jul95.gz` | matches among the twelve lines |
| `grep_v_get_breakdown` | {"HEAD": 3952, "POST": 111, "no method": 5, "piece": 1} | lines | `NASA_access_log_Jul95.gz` | lines without GET by what the request starts with |
| `hour_fewest` | [316, "18/Jul/1995:04"] | [count, key] | `NASA_access_log_Jul95.gz` | smallest hourly count and its hour |
| `hour_mean` | 2857.6 | requests per hour | `NASA_access_log_Jul95.gz` | requests / hours with requests |
| `hour_median` | 2448.5 | requests per hour | `NASA_access_log_Jul95.gz` | median of the 662 hourly counts |
| `hour_of_day_counts_00_23` | [62450, 53066, 45297, 37398, 32234, 31919, 35253, 54017, 83750, 99969, 105507, 115720, 122085, 120814, 122479, 121200, 118037, 97609, 79282, 71776, 69809, 71922, 70759, 69362] | requests | `NASA_access_log_Jul95.gz` | the 24 rows that are hours, 00 to 23 |
| `hour_of_day_max` | [122479, "14"] | [count, key] | `NASA_access_log_Jul95.gz` | largest row of the tally by hour of the day |
| `hour_of_day_plain_sort_last` | "122479 14" | text | `NASA_access_log_Jul95.gz` | uniq -c lines (GNU padding %7d) sorted as text: the last line; equals sort -n when counts are padded |
| `hour_of_day_sortn_tail3` | [[121200, "15"], [122085, "12"], [122479, "14"]] | [count, key] | `NASA_access_log_Jul95.gz` | ... \| uniq -c \| sort -n \| tail -n 3 |
| `hour_of_day_sum` | 1891714 | requests | `NASA_access_log_Jul95.gz` | sum of the 24 rows |
| `hours_27x24p14` | 662 | hours | arithmetic | arithmetic |
| `hours_in_span` | 662 | hours | `NASA_access_log_Jul95.gz` | hours from 1 July 00:00 to 28 July 13:00 inclusive = 27 x 24 + 14 |
| `hours_top6` | [[14926, "13/Jul/1995:09"], [11567, "13/Jul/1995:08"], [10214, "13/Jul/1995:10"], [9748, "13/Jul/1995:11"], [8533, "13/Jul/1995:12"], [8034, "05/Jul/1995:14"]] | [count, key] | `NASA_access_log_Jul95.gz` | six largest hours of the file |
| `hours_with_requests` | 662 | hours | `NASA_access_log_Jul95.gz` | rows of the tally by day and hour that are hours |
| `jul_blocks_4096` | [50108, 0] | [blocks, rest] | `NASA_access_log_Jul95.gz` | divmod(bytes, 4096) |
| `jul_bytes` | 205242368 | bytes | `NASA_access_log_Jul95.gz` | wc -c of the unpacked file |
| `jul_bytes_sum` | 14576371463 |  | `NASA_access_log_Jul95.gz` | sum of all byte values of the unpacked file |
| `jul_bytes_sum_mod256` | 7 |  | `NASA_access_log_Jul95.gz` | that sum mod 256 |
| `jul_first_time` | "[01/Jul/1995:00:00:01" | text | `NASA_access_log_Jul95.gz` | field 4 of line 1 |
| `jul_gz_bytes` | 20676672 | bytes | `NASA_access_log_Jul95.gz` | len of the .gz fetched from https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz |
| `jul_gz_crc32` | "6656c0d8" | hex | `NASA_access_log_Jul95.gz` | CRC-32 in the gzip trailer (gzip -lv), equal to zlib.crc32 of the unpacked bytes |
| `jul_gz_sha256` | "199109ed0f273e095da6ccd5fc9dc4cd8bb58daa06d62135e62090fea9d27488" | hex | `NASA_access_log_Jul95.gz` | SHA-256 of the .gz |
| `jul_gz_tail8_xxd` | "00000000: d8c0 5666 00c0 3b0c                      ..Vf..;." | text | `NASA_access_log_Jul95.gz` | tail -c 8 jul95.log.gz \| xxd: CRC-32 then size, each lowest byte first |
| `jul_high_byte_lines` | 8 | lines | `NASA_access_log_Jul95.gz` | lines holding a byte above 127 |
| `jul_last_time` | "[28/Jul/1995:13:32:25" | text | `NASA_access_log_Jul95.gz` | field 4 of the last whole line |
| `jul_last_whole_line` | "tornado.umd.edu - - [28/Jul/1995:13:32:25 -0400] \"GET /shuttle/missions/sts-74/sts-74-patch-small.gif HTTP/1.0\" 200 5494" | text | `NASA_access_log_Jul95.gz` | tail -n 2 \| head -n 1 |
| `jul_line1` | "199.72.81.55 - - [01/Jul/1995:00:00:01 -0400] \"GET /history/apollo/ HTTP/1.0\" 200 6245" | text | `NASA_access_log_Jul95.gz` | head -n 1 |
| `jul_line2` | "unicomp6.unicomp.net - - [01/Jul/1995:00:00:06 -0400] \"GET /shuttle/countdown/ HTTP/1.0\" 200 3985" | text | `NASA_access_log_Jul95.gz` | line 2 |
| `jul_lines_read` | 1891715 | lines | `NASA_access_log_Jul95.gz` | lines a line reader receives (grep -c '', cut \| wc -l): the 0A-ended lines and the piece |
| `jul_piece` | "alyssa.p" | text | `NASA_access_log_Jul95.gz` | bytes after the last 0A |
| `jul_piece_bytes` | 8 | bytes | `NASA_access_log_Jul95.gz` | length of the piece |
| `jul_requests` | 1891714 | lines | `NASA_access_log_Jul95.gz` | count of byte 0A (wc -l) |
| `jul_sha256` | "96551161b5bdcaacbc3c17fa108191c478fb35dfe87895c16e34a8f6552bf29a" | hex | `NASA_access_log_Jul95.gz` | SHA-256 of the unpacked file |
| `jul_tail12_xxd` | "00000000: 3439 340a 616c 7973 7361 2e70            494.alyssa.p" | text | `NASA_access_log_Jul95.gz` | tail -c 12 jul95.log \| xxd |
| `last_field_not_digits_or_dash` | 1 | lines | `NASA_access_log_Jul95.gz` | last fields that are neither digits nor - (the piece) |
| `last_field_sort_tail3` | ["999424", "99981", "alyssa.p"] | text | `NASA_access_log_Jul95.gz` | awk '{print $NF}' \| sort \| tail -n 3 |
| `last_field_sortn_head1` | "-" | text | `NASA_access_log_Jul95.gz` | ... \| sort -n \| head -n 1 |
| `last_field_sortn_tail1` | "6823936" | text | `NASA_access_log_Jul95.gz` | ... \| sort -n \| tail -n 1 |
| `line1_bytes` | 87 | bytes | `NASA_access_log_Jul95.gz` | line 1 with its 0A |
| `line1_chars` | 86 | characters | `NASA_access_log_Jul95.gz` | length of line 1 without its 0A |
| `line1_divmod256` | [20, 210] | [whole 256s, remainder] | `NASA_access_log_Jul95.gz` | divmod(sum, 256) |
| `line1_mod256_hex` | "d2" | hex | `NASA_access_log_Jul95.gz` | the remainder in hexadecimal |
| `line1_sum` | 5330 |  | `NASA_access_log_Jul95.gz` | sum of the 87 bytes, 0A included |
| `line1_sum_6246` | [5331, 20, 211] | [sum, whole 256s, remainder] | `NASA_access_log_Jul95.gz` | line 1 with 6245 -> 6246 |
| `line1_sum_6254` | [5330, 20, 210] | [sum, whole 256s, remainder] | `NASA_access_log_Jul95.gz` | line 1 with 6245 -> 6254 |
| `machine_expected_line_output` | [122479, "14"] | [count, key] | `NASA_access_log_Jul95.gz` | awk '{print $4}' \| cut -d: -f2 \| sort \| uniq -c \| sort -nr \| head -1 |
| `machine_expected_line_rows` | 25 | rows | `NASA_access_log_Jul95.gz` | rows of that tally (the piece gives an empty key) |
| `minute_sortn_tail3` | [[337, "13/Jul/1995:09:13"], [342, "13/Jul/1995:09:34"], [405, "13/Jul/1995:09:49"]] | [count, key] | `NASA_access_log_Jul95.gz` | ... \| sort -n \| tail -n 3 |
| `minutes_in_span` | 39693 | minutes | `NASA_access_log_Jul95.gz` | 1 July 00:00 to 28 July 13:32 inclusive = 27 x 1440 + 813 |
| `minutes_without_request` | 162 | minutes | `NASA_access_log_Jul95.gz` | span minus minutes in the tally |
| `no_method_requests` | 5 | requests | `NASA_access_log_Jul95.gz` | requests whose quoted request starts with no GET, HEAD or POST |
| `no_method_status` | ["400"] | status | `NASA_access_log_Jul95.gz` | their statuses |
| `obs_curl_404` | {"exit": 22, "message": "curl: (22) The requested URL returned error: 404"} |  | observed run | observed on 17 Dec 2026 on this workstation (Linux, WSL2), recorded, not recomputed by this script — `curl -fsS -o /dev/null https://ita.ee.lbl.gov/traces/NASA_access_log_Jul96.gz; echo $?` |
| `obs_grep_implementations` | {"GNU grep 3.11": 4069, "ugrep 7.8.4": 4068} | lines | observed run | observed on 17 Dec 2026 on this workstation (Linux, WSL2), recorded, not recomputed by this script — `grep -c -v GET jul95.log under LC_ALL=C; the brief's 4069 is GNU grep's (and this script's) count` |
| `obs_tally_seconds` | {"LC_ALL=C": [0.39, 0.39], "LC_ALL=en_US.utf8": [1.1, 1.14]} | s (two runs each) | observed run | observed on 17 Dec 2026 on this workstation (Linux, WSL2), recorded, not recomputed by this script — `cut -d' ' -f4 jul95.log \| cut -c2-15 \| sort \| uniq -c \| sort -n  (GNU coreutils 9.5, 16 cores; outputs identical under both locales)` |
| `piece_rows` | {"day": "ly", "day_hour": "lyssa.p", "hour_of_day": "alyssa.p", "minute": "lyssa.p"} | text | `NASA_access_log_Jul95.gz` | the key the piece becomes under each cut |
| `pub_archive_credit` | "Jim Dumoulin (KSC); Martin Arlitt and Carey Williamson (U. Saskatchewan)" | text | published: https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html | published, opened 17 Dec 2026 |
| `pub_archive_erin` | "01/Aug/1995:14:52:01 - 03/Aug/1995:04:36:13" | text | published: https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html | published, opened 17 Dec 2026 |
| `pub_archive_files` | "Jul 01 to Jul 31, ASCII format, 20.7 MB gzip compressed, 205.2 MB uncompressed; Aug 04 to Aug 31, ASCII format, 21.8 MB gzip compressed, 167.8 MB uncompressed" | text | published: https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html | published, opened 17 Dec 2026 |
| `pub_archive_measurement` | "31 days; 7 days" | text | published: https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html | published, opened 17 Dec 2026 |
| `pub_archive_terms` | "\"The traces may be freely redistributed.\" and \"Please do not however attempt any analysis beyond general traffic patterns.\" (https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html, read 17 Dec 2026)" | text | published: https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html | published, opened 17 Dec 2026 |
| `pub_archive_timestamp` | "DAY MON DD HH:MM:SS YYYY" | text | published: https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html | published, opened 17 Dec 2026 |
| `pub_archive_total` | 3461612 | requests | published: https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html | published, opened 17 Dec 2026 |
| `pub_cern_batch_quickstart` | "lxplus.cern.ch; executable/output/error lines" | text | published: https://batchdocs.web.cern.ch/local/quick.html | published, opened 17 Dec 2026 |
| `pub_mcilroy_memo` | "11 Oct 1964" | date | published: https://thocp.callapple.org/biographies/papers/pipeline_mcIllroy.htm | published, opened 17 Dec 2026 |
| `pub_pipes_editions` | "pipes v3, the sign \| by v4" | text | published: https://www.cs.dartmouth.edu/~doug/reader.pdf | published, opened 17 Dec 2026 |
| `pub_pipes_year_ritchie` | 1972 | year | published: https://www.read.seas.harvard.edu/~kohler/class/aosref/ritchie84evolution.pdf | published, opened 17 Dec 2026 |
| `pub_sts70_launch` | "1995-07-13 09:41:55.078 EDT" | local time | published: https://www.nasa.gov/mission/sts-70/ | published, opened 17 Dec 2026 |
| `request_len_min_max_with_0A` | [62, 390] | bytes | `NASA_access_log_Jul95.gz` | the same with the 0A |
| `request_len_min_max_without_0A` | [61, 389] | bytes | `NASA_access_log_Jul95.gz` | shortest and longest request, line end not counted |
| `requests_per_day_1_28` | [64714, 60265, 89584, 70452, 94575, 100960, 87233, 38867, 35272, 72860, 80407, 92536, 134203, 84103, 45532, 47854, 74981, 64282, 72738, 66593, 64629, 35267, 39199, 64259, 62699, 58849, 61680, 27121] | requests | `NASA_access_log_Jul95.gz` | tally by day, 1 to 28 July |
| `requests_with_size` | 1871988 | requests | `NASA_access_log_Jul95.gz` | requests whose last field is not - |
| `rows_404_per_day` | 28 | rows | `NASA_access_log_Jul95.gz` | grep '" 404 ' \| cut -d' ' -f4 \| cut -c2-3 \| sort \| uniq -c \| wc -l |
| `rows_cut_colon_whole_line` | 29 | rows | `NASA_access_log_Jul95.gz` | cut -d: -f2 on the whole line \| sort \| uniq -c |
| `rows_day` | 29 | rows | `NASA_access_log_Jul95.gz` | rows of cut -c2-3 \| sort \| uniq -c |
| `rows_day_hour` | 663 | rows | `NASA_access_log_Jul95.gz` | rows of cut -c2-15 \| sort \| uniq -c |
| `rows_hour_of_day` | 25 | rows | `NASA_access_log_Jul95.gz` | rows of the tally by hour of the day |
| `rows_minute` | 39532 | rows | `NASA_access_log_Jul95.gz` | cut -c2-18 \| sort \| uniq -c \| wc -l |
| `rows_nosort` | {"day": 29, "day_hour": 663, "hour_of_day": 663} | rows | `NASA_access_log_Jul95.gz` | uniq -c without sort: runs of equal neighbours |
| `sha256_bits` | 256 | bits | arithmetic | 64 hexadecimal digits x 4 bits |
| `six_lowest_whole_days` | [[8, "Sat", 38867], [9, "Sun", 35272], [15, "Sat", 45532], [16, "Sun", 47854], [22, "Sat", 35267], [23, "Sun", 39199]] | [day, weekday, requests] | `NASA_access_log_Jul95.gz` | six smallest of the whole days 1-27 July |
| `size_dash_by_status` | {"200": 83, "302": 8726, "400": 5, "403": 54, "404": 10844, "501": 14} | requests | `NASA_access_log_Jul95.gz` | status of those requests |
| `size_dash_pct` | 1.04 | % | `NASA_access_log_Jul95.gz` | the same in percent |
| `size_dash_requests` | 19726 | requests | `NASA_access_log_Jul95.gz` | awk '$NF == "-"' \| wc -l |
| `size_dash_share` | 0.0104 |  | `NASA_access_log_Jul95.gz` | 19 726 / 1 891 714 |
| `slip_pool` | 36707 | requests | `NASA_access_log_Jul95.gz` | requests of 13 July 08:00-10:59 |
| `slips` | [24, [915229, 916758, 950396]] | [slips, first line numbers..., last] | `NASA_access_log_Jul95.gz` | every 1529th of them from the 765th |
| `slips_by_hour` | {"08": 8, "09": 9, "10": 7} | slips | `NASA_access_log_Jul95.gz` | tally of the 24 slips |
| `space_fields_max` | 59 | fields | `NASA_access_log_Jul95.gz` | fields when every single space separates (cut -d' ') |
| `sum_404` | 152 |  | arithmetic | sum of the bytes of 404 (52 + 48 + 52) |
| `tally_hour_of_day` | [[62450, "00"], [53066, "01"], [45297, "02"], [37398, "03"], [32234, "04"], [31919, "05"], [35253, "06"], [54017, "07"], [83750, "08"], [99969, "09"], [105507, "10"], [115720, "11"], [122085, "12"], [120814, "13"], [122479, "14"], [121200, "15"], [118037, "… | [count, key] | `NASA_access_log_Jul95.gz` | cut -d' ' -f4 \| cut -d: -f2 \| sort \| uniq -c |
| `tally_status_sortn` | [[1, "alyssa.p"], [5, "400"], [14, "501"], [54, "403"], [62, "500"], [10845, "404"], [46573, "302"], [132627, "304"], [1701534, "200"]] | [count, key] | `NASA_access_log_Jul95.gz` | awk '{print $(NF-1)}' \| sort \| uniq -c \| sort -n |
| `ten_lines_bytes` | 1009 | bytes | `NASA_access_log_Jul95.gz` | wc -c of the first ten lines |
| `ten_lines_bytes_crlf` | 1019 | bytes | `NASA_access_log_Jul95.gz` | the same with CRLF line ends |
| `ten_lines_sha256` | "ea1a8daade33df6047298752bec719b3498f2a0b7988117412c45703b50aca74" | hex | `NASA_access_log_Jul95.gz` | shasum -a 256 ten.log |
| `ten_lines_status_tally` | [[8, "200"], [2, "304"]] | [count, key] | `NASA_access_log_Jul95.gz` | cut -d' ' -f9 ten.log \| sort \| uniq -c |
| `timefield_example` | {"c14_15": "09", "c2_15": "13/Jul/1995:09", "c2_18": "13/Jul/1995:09:41", "c2_3": "13", "chars": 21, "colon_fields": ["[13/Jul/1995", "09", "41", "55"], "text": "[13/Jul/1995:09:41:55"} | text | arithmetic | the time field of 13 July 09:41:55, cut by colons and by characters |
| `twelve_requests_dash` | [2, 11, 0.18] | [part, whole, share] | `NASA_access_log_Jul95.gz` | requests among the twelve whose size is - |
| `utc_day_hour_max` | [14926, "13/Jul/1995:13"] | [count, key] | `NASA_access_log_Jul95.gz` | largest hour in UTC |
| `utc_day_rows` | 28 | rows | `NASA_access_log_Jul95.gz` | days in UTC (the piece not included) |
| `utc_example_2130` | "13/Jul 01:30" | UTC | arithmetic | 12 July 21:30 + 4 h |
| `utc_example_launch` | "13:41:55" | UTC | arithmetic | 09:41:55 + 4 h |
| `utc_hour_of_day_max` | [122479, "18"] | [count, key] | `NASA_access_log_Jul95.gz` | tally by hour of the day after adding 4 h |
| `weekday_1jul_13jul` | ["Saturday", "Thursday"] |  | `NASA_access_log_Jul95.gz` | calendar |
| `zone_minus0400_requests` | 1891714 | lines | `NASA_access_log_Jul95.gz` | requests with field 5 (space-split) = -0400] |

## Disagrees with the brief

Every number of the brief's table 1.1, its slides, demos, machine check and
seminar was recomputed; all agree except the following.

1. **Mean reply over all requests (slide 45 `note-text`, For the Curious 2,
   table 1.1).** The brief: 20 455. The file: 38 695 973 491 ÷ 1 891 714 =
   20 455.51, which rounds to **20 456**; 20 455 is the value cut off, not
   rounded. (The other mean, ÷ 1 871 988 = 20 671.06 → 20 671, agrees.)
2. **McIlroy's sentence (slide 2).** The brief writes "garden hose: screw in
   another segment"; the transcription of the scanned page has a double
   hyphen, "garden hose--screw in another segment when it becomes necessary
   to massage data in another way." Date 11 Oct 1964 agrees. The scan
   itself (Ritchie's page at Nokia Bell Labs) answered 403 today, so the
   punctuation rests on one transcription.
3. **"Nine years later Unix had it" (slide 2 note).** Ritchie's paper says
   "Pipes appeared in Unix in 1972" (eight years after 1964); McIlroy's
   Reader places pipes in the Third Edition and `|` in the Fourth, without
   dates in the pages read. The brief's dates, Third Edition February 1973
   and Fourth Edition November 1973, are **UNVERIFIED**: neither source read
   today gives the month or year of an edition. The brief's own fallback,
   "within ten years", holds under both 1972 and 1973.
4. **"`grep -c -v GET` = 4069" holds for GNU grep only.** On this workstation
   the interactive `grep` is ugrep 7.8.4, which prints 4068; GNU grep 3.11
   prints 4069 (as the brief and the script). The macOS (BSD) grep and Git
   Bash's grep are still *at build*.
5. **Shortest and longest request (table 1.1, "62, 390").** Agrees only when
   the byte 0A is counted: without it the requests are 61 to 389 bytes.
   The brief does not say which; with the line end, as `TextBytes` counts it.
6. **The archive page quoted in the seminar's Part 4.** The page writes
   "Agust 31" in the sentence that says "a total of 7 days"; a verbatim
   quote keeps the misspelling.

Not disagreements, recorded for the brief's *verify* marks:

- Archive's sizes: 20 676 672 bytes is 20.7 MB and 205 242 368 is 205.2 MB
  (decimal) as the page says; the August `.gz`, 16 633 316 bytes, is
  16.6 MB, not the page's 21.8 MB, and the August file starts on 1 August,
  not on 4 August (both as the brief says in its seminar Part 4).
- The design's "1 891 715 lines" is the lines read; the requests are
  1 891 714 (the brief's decision 1).
- STS-70 lift-off, 9:41:55.078 a.m. EDT, read on NASA's page today; the
  CERN quick start answered 200 without sign-in and shows the three lines
  and "lxplus.cern.ch"; `lxplusdoc.web.cern.ch` redirects to sign-in.
- The UTC numbers use the file's `-0400` on every line; EDT = UTC − 4 h in
  July 1995, consistent with NASA's "a.m. EDT".

## Still at build (not computable here)

What macOS zsh and Git Bash print (padding of `wc` and `uniq -c`, `xxd`
offsets, `gzip -tv` wording, error messages, `cd` to a missing folder,
BSD `awk`'s field counts and how it prints 38 695 973 491, BSD `sort` and
`cut` on the piece and on the 8 lines with bytes above 127); whether
`shasum -a 256` runs in Git Bash; timings on those systems and in the
room; the machine check's real answers and five runs; the room activity's
minutes. These are the brief's *at build* items (its 7.4) and are not
numbers of a file.
