# 3: How Computers Work

Lecture 3 is what lies underneath a data file. It opens on a table of ten
short lines that takes 148 bytes on disk, and asks what a byte is and which
148 these are. On the way it builds up bits, numbers, text and files, and
the terminal commands that look around and change files. It closes with
every one of the 148 bytes named.

## What the lecture covers

1. **The box** — a table of 148 bytes; input, algorithm, output; an
   algorithm worked through by hand, one instruction at a time.
2. **Data representation**: unary, binary and decimal counting as place
   values; the bit and the byte; *n* bits give 2ⁿ values, and how many bits tell *k* things apart;
   hexadecimal as the short way to write bytes, on the first five bytes of
   `weather.csv` (`74 69 6D 65 2C`, 40 bits as 10 hex digits); where hex
   appears.
3. **How computers compute**: one binary addition, an hour count from 7 to
   8; logic gates; how the CPU runs an algorithm, with the mean of `temp_c`
   (7.16) as a loop of load, compare, add and jump; the memory hierarchy.
4. **Numbers in computers**: integers of fixed width as a dial that wraps,
   like an odometer; negative numbers counted back from zero (two's
   complement); overflow from 127 to −128 and the type that gives bits their
   meaning; floating point as scientific notation in base 2, on −16.3, the
   coldest hour of the log; −16.3 as a float32, `C1 82 66 66`; the nine
   daily means of `daily.csv` added in Python, 71.69999999999999; the step
   from one float to the next near 9.4; the types of Python's values.
5. **Text & encodings**: ASCII, and why `10.4` sorts before `5.0` as text;
   Unicode and UTF-8, with `ą` encoded by hand; mojibake, with Lithuanian
   letters; the encoding and the line ending in the Status Bar of VS Code;
   what a spreadsheet does to a CSV file.
6. **Files & formats**: file sizes; byte order, on the four bytes of −16.3;
   the first bytes of a file say what it is; the Hex Editor extension by
   Microsoft; the hexdump of the 148-byte table, every byte counted; −16.3
   as text and as a float32.
7. **Files from the terminal**: terminal and shell, zsh on macOS and Git
   Bash on Windows; the terminal of VS Code; `pwd`, `ls` and `cd` as one
   sequence that grows click by click; `mkdir`, `cp`, `mv` and `rm` as one
   sequence on a folder listing, each output predicted before it appears.
   Each command is one line, the same in both shells.
8. **Compression & integrity**: lossless and lossy compression, with the
   gzip size of the station's hourly log; a checksum worked by hand, what it
   catches and what it misses. SHA-256 checksums are computed and checked in
   Lecture 4.

## The lecture, part by part

The lecture is slides 1–59. Slides 60–63 are the self-check quizzes and
take no lecture time. To jump, type the slide number and press Enter.

| Slides | Part |
|--|--|
| 1–8 | The table of 148 bytes; the box: input, algorithm, output |
| 9–20 | Unary, binary and decimal counting, the bit and the byte; hex on the first bytes of `weather.csv` |
| 21–25 | Adding in binary, logic gates; how the CPU computes the mean; the memory hierarchy |
| 26–35 | Integers, two's complement, overflow; floats, −16.3 as a float32, the sum of the nine daily means |
| 36–43 | Text and encodings; `10.4` before `5.0` answered in bytes at 37 |
| 44–50 | Files and formats; the 148 bytes counted at 49; −16.3 as text and as binary |
| 51–55 | Files from the terminal: `pwd`, `ls`, `cd`, `mkdir`, `cp`, `mv`, `rm` |
| 56–58 | Compression, a checksum by hand |
| 59 | Recap |

- **Slide 19** (The First Five Bytes of `weather.csv`): hex is the short way
  to write bytes. One conversion only, `0x2C` = 2 × 16 + 12 = 44.
- **Slide 32** (−16.3 as a float32): the four bytes `C1 82 66 66` come back
  on slide 46 (byte order) and slide 50 (stored lowest byte first).
- **Slide 37** (the ASCII table): sorted as text, `10.4` comes before `5.0`,
  because `1` is 0x31 and `5` is 0x35.
- **Predict, then click.** Slides 19, 32, 54 and 55 grow step by step: a
  command or a row of bits first, its output or its next form on the click.
  Slide 39 highlights one line per click. The runners of slides 32, 33 and
  40 print nothing until ▶. Before each click, ask the room for the
  prediction named under **Ask:** in the note.
- **The slides carry everything.** Every command is on its slide with its
  output, so nothing is opened beside the deck.

??? info "For the lecturer"

    When time is short, skip the slides of this table.

    | Skip if time is short | Slides |
    |--|--|
    | Data and Code as Files | 8 |
    | Where Hex Appears | 20 |
    | Logical Operations | 23 |
    | The Memory Hierarchy | 25 |
    | The Steps Between Floats, The Type of a Value | 34–35 |
    | Text and Bytes in Python | 40 |
    | What a Spreadsheet Changes, with its live moment | 43 |
    | File Sizes, Byte Order | 45–46 |
    | Install the Hex Editor | 48 |
    | Compression, A Checksum by Hand | 57–58 |

    Never skip slide 3 (the table of 148 bytes) or slide 59 (the Recap,
    which names all 148). Slide 49 (Reading a Hexdump) is where the count
    is done; reach it by about minute 65. Slides 10–18 (counting in unary,
    binary and decimal, the byte, hex) take about ten minutes together.

## Live in the lecture

Three planned moments, each marked **Live:** in its slide's note. On the
ASCII slide (37): a character typed by its code, and code 7, BEL, rung
instead of printed. Try the bell on the laptop of the room first: the
terminal of VS Code may stay silent. On the Unicode slide (38): a
Word document saved on Windows under the name 🗺️ (WORLD MAP, U+1F5FA,
picked with `Win+.`), and the bytes of that name.
On *What a Spreadsheet Changes* (43): a two-line CSV opened in Excel, one cell
retyped, saved, and compared with the copy kept before.

| | zsh · Git Bash | Output |
|--|--|--|
| Characters from codes | `printf '\x48\x69\n'` | `Hi` |
| One character | `printf '\x41\n'` | `A` |
| The code of a character | `printf '%d\n' "'A"` | `65` |
| TAB, code 9 | `printf 'A\tB\n'` | `A       B` |
| BEL, code 7 | `printf '\a'` | a beep, nothing printed |

### A file named 🗺️ (Unicode slide)

Before the lecture, in Git Bash: `mkdir ~/map-demo`.

1. In Word, open a blank document and press `F12`: the **Save As** box.
   Go to `map-demo` in your home folder.
2. Click into **File name**, press `Ctrl+A` and `Delete`. Press `Win+.`
   (the Windows key and the full stop): the emoji panel opens. Type `map`,
   click 🗺️ (WORLD MAP), press `Esc`. Keep the type **Word Document
   (*.docx)** and select **Save**.
3. In Git Bash:

    | Line | Output |
    |--|--|
    | `cd ~/map-demo` | |
    | `ls` | `🗺️.docx` (a box instead of the symbol is only the terminal's font) |
    | `printf '\U0001F5FA\n'` | 🗺 |
    | `ls *.docx \| xxd` | `00000000: f09f 97ba efb8 8f2e 646f 6378 0a` |

   `f0 9f 97 ba` is U+1F5FA in four bytes; `ef b8 8f` is U+FE0F, an
   invisible code point the emoji panel adds to ask for the emoji form. On
   a Mac the panel is `Ctrl+Cmd+Space`.

### A CSV through Excel (*What a Spreadsheet Changes*)

Before the lecture, in Git Bash: `mkdir ~/excel-demo`. In VS Code,
**File** > **New Text File**, paste the two lines, set `LF` and `UTF-8` in
the Status Bar, and save as `excel_test.csv` in `excel-demo`:

```text
nr,station,date,reading,place
007,SEPT2,1-2,12345678901234567,Užupis
```

Then in Git Bash, in `excel-demo`: `cp excel_test.csv excel_before.csv`.

In class:

1. In File Explorer, double-click `excel_test.csv` (or right-click,
   **Open with** > **Excel**). Not **Data** > **From Text/CSV**: that
   dialog lets you choose the types and the encoding, which is the repair.
2. If each whole line stands in column A, Windows uses `;` between values,
   as a Lithuanian region does: that is the first change already. Close
   Excel, replace every `,` by `;` in both files in VS Code, start again.
3. Point at row 2:

    | Typed | Excel shows | Why |
    |--|--|--|
    | `007` | `7` | read as a number: the leading zeros go |
    | `SEPT2`, `1-2` | dates, such as `2-Sep` and `2-Jan` | read as dates |
    | `12345678901234567` | `1.23457E+16`; the formula bar shows `12345678901234500` | 15 significant digits at most: the last two are gone |
    | `Užupis` | `UÅ¾upis` | a UTF-8 file without a BOM, read by the one-byte table of Windows |

4. Click the `UÅ¾upis` cell and type `Užupis`, as anyone would repair it.
   Press `Ctrl+S`; if a box warns about the CSV format, select **Keep
   Current Format** (or **Yes**). Close Excel, and **Don't Save** if it
   asks again.
5. In Git Bash, `cat excel_before.csv`, then
   `cat excel_test.csv`: `7`, the dates, `1.23457E+16`, and
   `U�upis`. `xxd excel_test.csv` shows `0d0a` at each line end and
   `ž` as one byte, `9E` on an English Windows or `FE` on a Lithuanian one:
   the file is no longer UTF-8.

Excel's version and the region settings change the details. Run it once on
the lecture laptop; that run is the one to show.

## Check yourself

No quiz interrupts the lecture. The deck closes with a self-check section,
slides 60–63: three quiz slides for students to try afterwards. The same
questions, with their answers:

1. A sensor writes each reading as a 16-bit unsigned integer. How many
   values can a reading take?
   *2¹⁶ = 65 536, from 0 to 65 535.*
2. In two's complement, what is the 4-bit pattern `1010`?
   *−6: six steps back from `0000` (`1111` is −1). As an unsigned integer
   the same bits are 10, and 10 − 16 = −6.*
3. What is a file, at the simplest level?
   *A named sequence of bytes kept by the operating system. The ending of the
   name is only a hint at how to read them.*
## Paired seminar

[Seminar 3](../seminars/seminar_03.md) types `daily.csv`, counts its 148
bytes in VS Code's Hex Editor, then opens real files as bytes: a Lithuanian
line in UTF-8 and Windows 1257, Lithuanian letters as JSON escapes in the
Lithuanian weather service's station list, a PNG's first bytes and its size
read with the byte order, and a zip of each. In Part 3 pairs predict, then
measure, how many bytes a year of the hourly temperature of Vilnius takes
as CSV and as float32. The commands of slides 54–55 are typed again in Seminar 4.

## Slides that left the deck

On 13 October 2026, after the note that the binary and hex computations at
the end were skipped through, six slides left the numbers part for
`lectures/content/parked/03_How_Computers_Work.md`: 0x2A in Decimal, From
Decimal to Binary and Hex, Bitwise Operations, Worked Example: 5.75 as
float32, Why 0.1 Is Not Exact and The Float Stored for 0.1. Their place is
taken by the first five bytes of `weather.csv` in hex, an hour count added in
binary, −16.3 as a float32 and the sum of the nine daily means. The two
slides on two's complement of before 13 October are parked there too. The same night the eight one-command slides
of the terminal section (Where Am I, What Is Here, Change Folder, Make a
Folder, Copy and Rename, Delete, and the old size and bytes slides) were
parked; sequences that grow click by click replaced them.

On 14 December 2026, after the course review, the deck ends at its answer
and leaves the commands of Lecture 4 to Lecture 4. Six slides went to the
same parked file: Bit Depth of an Image (fantasy game art, off the topic,
its licence unclear), Read the Prompt, The Size of a File (`wc -c`), The
Bytes of a File (`xxd`) and SHA-256, a Hash, all four shown again in
Lecture 4, and Key Takeaways, merged into the Recap. Two quizzes on `wc -c`
and SHA-256 went with them. The 28 big-type slides of counting, the
byte, hex and ASCII (unary, the bulbs, binary digit, decimal and binary
place values) became eight slides in the standard layout, with the same content in the
same order; the binary addition and the logic gates lost their oversized
type.

## Take-aways

- Everything in a computer is bits. A byte is eight of them and holds 256
  values, written as two hex digits.
- An integer of fixed width wraps around when it overflows, with no error.
- A float holds about 7 significant digits in 32 bits and about 15 in 64.
  Decimal fractions such as 9.4 are rounded: the nine daily means add up to
  71.69999999999999, so two floats are compared with a tolerance.
- An encoding is the table that turns bytes into characters. `a` to `z` are
  one byte in every table. `ą` is two bytes in UTF-8.
- Garbled letters mean the right bytes read with the wrong table. The file is
  reopened with the right encoding, not retyped.
- A file is a named sequence of bytes. The ending of its name is a hint; the
  first bytes say what it is.
- The terminal reaches files by typed lines: `pwd`, `ls` and `cd` look
  around, `mkdir`, `cp`, `mv` and `rm` change things, and `rm` cannot be
  undone.
- A checksum is a short number computed from all the bytes of a file. Adding
  them up catches one changed byte but misses two swapped ones.
