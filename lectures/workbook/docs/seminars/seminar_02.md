# Seminar 2 · Inside a Computer

**Paired lecture:** 02 Inside a Computer · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** How large is the daily record of the Vilnius weather station: as text, zipped, as a spreadsheet file, and open in a spreadsheet?

Build an adder from gates, then predict the size of a table before
measuring it: as text, zipped, as a spreadsheet file and in memory.
Everything happens in a web browser, the file manager, the process list,
VS Code and a spreadsheet program: no terminal and no Python today.

**If time runs short:** leave out section 6 (the machine check live); Part 3 asks the same kind of question.

??? info "Before the session"
    - **Room:** internet, and laptops on which students can install programs.
    - **No file is handed out.** One short file is typed from this page; two
      are saved from their public addresses with the browser:
        - the LHCb table of the lecture as ROOT, `MasterclassData.root`:
          CERN Open Data record 401, "LHCb event file for real measurement",
          CC0 1.0 (1 289 541 bytes);
        - the daily record of the Vilnius station since 1881: NOAA National
          Centers for Environmental Information (NCEI), GHCN-Daily; no
          licence named, not CC0; cite Menne et al. (2012),
          doi:10.7289/V5D21VHZ (6.1 MB).
    - **The logic simulator** is CircuitVerse (`circuitverse.org/simulator`,
      MIT licence): it opens without an account, and "Save Offline" and
      "Export as file" need none (checked on 21 December 2026). If it does
      not load: Falstad's circuit simulator,
      `falstad.com/circuit/circuitjs.html` (GPL), also without an account.
    - **The numbers** on this page come from runs on 21 December 2026. The
      Vilnius file is processed again every day and grows.
    - **For section 7** you need your own Python (64-bit) and the lecture's
      `D0_KPi.csv`, from the workbook's `data/` folder.
    - **Keys** are written for Windows, macOS in brackets.

---

## Part 1 · Set up { #part-1 }

### 1. Open the folder, the simulator, the process list and a spreadsheet { #start }

<!-- 0:00 · 10 min -->

Five windows that the rest of the session uses.

1. Make a new, empty folder `inside-a-computer` in the file manager, and
   open it in VS Code (**File > Open Folder...**).
2. If VS Code has no Hex Editor yet: **Extensions** (`Ctrl+Shift+X`,
   macOS `Cmd+Shift+X`), search `Hex Editor`, take the one by
   **Microsoft** (`ms-vscode.hexeditor`), **Install**.
3. A spreadsheet program on one laptop of each pair: Excel, or LibreOffice
   Calc (free, `libreoffice.org`, 26.8.3 for macOS and Windows). A pair with
   neither starts the LibreOffice download now; it installs during
   sections 2 and 3.
4. Open the logic simulator in the browser:

    ```text
    circuitverse.org/simulator
    ```

5. Open the process list.

    === "macOS"

        **Activity Monitor** (Spotlight, `Cmd+Space`, type `Activity Monitor`), tab **Memory**.

    === "Windows"

        **Task Manager** (`Ctrl+Shift+Esc`), tab **Processes**, click the column **Memory** to sort by it.

**Check:** an empty canvas in the browser; a process list with the browser near the top; a `.csv` file opens in the pair's spreadsheet program.

This page has no terminal and no Python, so it makes no conda environment.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs these from the page; the room watches and answers.

### 2. A half adder from two gates { #half-adder }

<!-- 0:10 · 10 min -->

The sum of two bits is XOR of the inputs; the carry is AND.

1. From **Input**, place two **Input** switches, A and B.
2. From **Gates**, place an **XOR** gate and an **AND** gate. Wire A and B
   to both.
3. From **Output**, place two **Output** lamps: the XOR's is "sum", the
   AND's is "carry".
4. Click the inputs through 00, 01, 10, 11 and read the outputs.

```text
A B   carry sum
0 0     0    0
0 1     0    1
1 0     0    1
1 1     1    0
```

**Notice:** the carry is 1 only for 1 + 1, and then the sum is 0: 1 + 1 = 10.

**Ask the room:** which one gate alone gives the carry?

??? note "Answer"
    AND: its output is 1 only when both inputs are 1, which is exactly when
    1 + 1 overflows the column.

### 3. A 4-bit adder: four full adders in a chain { #four-bit-adder }

<!-- 0:20 · 12 min -->

A full adder adds two bits and the carry from the right; four in a row add
two 4-bit numbers.

1. Build a full adder: inputs A, B and carry in; A XOR B, then that XOR
   carry in is the sum; (A AND B) OR ((A XOR B) AND carry in) is the carry
   out. Two XOR, two AND, one OR.
2. Make it a block: build it in its own circuit (**Circuit > New
   Circuit**, name it `full adder`), with **Input** elements labelled A, B,
   Cin and **Output** elements labelled S, Cout. Go back to the first
   circuit and place it four times (**Circuit > Insert SubCircuit**).
3. Place the four blocks in a row, the Cout of each wired to the Cin of its
   left neighbour; the rightmost Cin set to 0. Four switches for A, four for
   B, four lamps for the sum and one for the last carry out.
4. Set A = `0111` and B = `0001`; then A = `1111` and B = `0001`.

```text
0111 + 0001 = 1000            carry out 0      7 + 1 = 8
1111 + 0001 = 0000            carry out 1     15 + 1 = 16 does not fit
```

**Notice:** the carry moves one block at a time, from right to left.

**Ask the room:** what does it show for 9 + 9?

??? note "Answer"
    `1001` + `1001` = `0010` and the carry out lit: 18 = `10010` needs five
    bits; four keep `0010`, 2.

### 4. The laptop's process list { #process-list }

<!-- 0:32 · 8 min -->

A running program is a process, with its own number and memory.

1. Read three numbers off the process list: how many processes run, how
   many cores the laptop has, and how much memory is in use of the total.

    === "macOS"

        Activity Monitor: **Memory** tab, the panel at the bottom ("Memory Used", "Physical Memory"); the number of processes: **CPU** tab, the panel at the bottom ("Processes"). Cores: Apple menu > **About This Mac**.

    === "Windows"

        Task Manager: **Performance** tab, **CPU** (the lines "Processes" and "Cores") and **Memory** ("In use", the total at the top right).

2. Open five new tabs in the browser, each on a different site, and read the
   browser's memory again. A browser runs about one process per tab, so
   there is no single row to read.

    === "macOS"

        Type the browser's name into Activity Monitor's search field (top right): count the rows and add their **Memory**.

    === "Windows"

        Task Manager groups them in one row: its count of processes in brackets, its **Memory**; click the arrow to see them.

3. Close the five tabs and read it a third time.

Your numbers differ: they depend on the laptop and what runs on it.

**Notice:** five tabs add processes, each with its own memory; closing a
tab gives its memory back.

**Ask the room:** which process holds the most memory on your laptop now?

??? note "Answer"
    Usually the browser (all its processes together), or a video call. A
    process holds what it is working on; an idle program holds little.

### 5. A typed table, predicted and measured { #typed-table }

<!-- 0:40 · 12 min -->

A size can be predicted from rows × bytes per row, before the file exists.

1. In VS Code, in `inside-a-computer`, make a new file `d0_first5.csv` and
   type the header and the first five rows of the lecture's table (CERN Open
   Data record 401, CC0 1.0):

    ```text
    M,PT,TAU,IPCHI2
    1880.649,3000.9534,0.00041271152,1299.1675
    1860.6599,2803.4126,0.0001864154,0.34182164
    1913.8755,2542.169,0.00018464602,17.386473
    1888.7571,4453.104,0.00056827645,56.79793
    1862.51,2764.228,0.0002869703,3.6449974
    ```

    End the last line with `Enter`. Check `LF` in the status bar at the
    bottom right; if it says `CRLF`, click it, choose `LF`, save.

2. Predict from the characters, the line ends included: 15 + 1 for the
   header and 43, 44, 43, 42, 40 for the rows.

    ```text
    16 + 43 + 44 + 43 + 42 + 40 = 228 bytes
    ```

3. Measure: right-click the file in the file manager, **Get Info**
   (macOS) or **Properties** (Windows): **228 bytes** (234 with Windows
   line ends, one more byte per line).
4. Zip it with the file manager (right-click, **Compress** on macOS;
   **Compress to ZIP file**, or **Send to > Compressed (zipped) folder**, on
   Windows) and read the zip's size:
   about 264 bytes, more than the file. Your zip may differ by some bytes.
5. Open `d0_first5.csv` in the spreadsheet program and save it as a
   spreadsheet file (`.xlsx` in Excel, `.ods` in Calc): several kB. Your
   size differs with the program.
6. Scale up: the five rows average (228 − 16) ÷ 5 = 42.4 bytes, so all
   91 583 rows would take 91 583 × 42.4 = 3 883 119 bytes. The real
   `D0_KPi.csv` has 3 926 142.
7. Save the ROOT form of the same table with the browser, from

    ```text
    https://opendata.cern.ch/record/401/files/MasterclassData.root
    ```

    into the folder: 1 289 541 bytes. Open it with the Hex Editor
    (right-click > **Open With...** > **Hex Editor**): the first four bytes
    are `72 6F 6F 74`, the text `root`; further on, the column names
    `D0_MM`, `D0_PT`, `D0_TAU`, `D0_MINIPCHI2` can be read, the numbers
    cannot: they are compressed.

**Notice:** for five rows the zip and the spreadsheet file are larger than
the text. A format has a fixed cost and a cost per row.

**Ask the room:** from how many rows on does the zip win?

??? note "Answer"
    From 7 rows (313 bytes of text, a zip of 301, made with Python's
    `zipfile`); 6 rows are 270 bytes against 283. The zip's fixed cost is
    its headers, about 120 bytes with this file's name, and it shrinks each
    further row to about 20 bytes.

### 6. The machine check, live { #machine-check }

<!-- 0:52 · 8 min -->

The lecture's prompt, then the line that checks the answer.

1. Ask the chat tool the room uses, with `D0_KPi.csv` attached:

    ```text
    How much memory do 91 583 masses take in Python?
    ```

2. The lecturer runs the check on 64-bit Python 3.14, in the folder with
   `D0_KPi.csv` (the room types nothing):

    ```pycon
    >>> import csv, sys
    >>> rows = csv.DictReader(open("D0_KPi.csv"))
    >>> masses = [float(r["M"]) for r in rows]
    >>> len(masses)
    91583
    >>> sys.getsizeof(masses)
    800984
    >>> sys.getsizeof(masses[0])
    24
    >>> sys.getsizeof(masses) + 91583 * sys.getsizeof(masses[0])
    2998976
    ```

**Notice:** the list itself holds 8 bytes of address for each number; each
number is a separate object of 24 bytes. On 21 December 2026 three
sessions of Claude, told to answer as a chat assistant
([how the runs were made](../checks.md#runs)), all answered 3.0 MB for a list and 0.73 MB for an array.

**Ask the room:** what would you add to the prompt so that the answer is
the one you need?

??? note "Answer"
    How the numbers are kept (a list, an array, a table), the Python and
    whether it is 64-bit, and what the number should include (the
    container, its items, or the whole process).

### 7. Tool card { #card }

| Tool | What it does |
|--|--|
| Simulator: **Input**, **Output** | a switch for one bit; a lamp that shows one bit |
| Simulator: **AND**, **OR**, **XOR** | the gates of the lecture |
| Simulator: **Circuit > New Circuit**, **Insert SubCircuit** | a circuit of its own, placed as a block with its labelled inputs and outputs |
| Process list: name, process id, CPU, memory | one row per running program; a browser shows many |
| File manager: **Get Info** / **Properties** | the size in bytes; "size on disk" is the space the disk sets aside, larger |
| VS Code status bar: `LF`, `UTF-8` | the line end and the encoding of the open file |
| Hex Editor | the bytes of a file, as two hexadecimal digits each |
| Spreadsheet: **Save As** | the same table as `.xlsx` or `.ods` |

---

## Part 3 · The problem { #part-3 }

### 8. How large is the Vilnius record, four ways? { #problem }

<!-- 1:00 · 45 min -->

How large is the daily record of the Vilnius weather station: as text,
zipped, as a spreadsheet file, and open in a spreadsheet? Work in pairs;
any tools, an LLM too.

The file: NOAA's Global Historical Climatology Network, daily (GHCN-Daily),
station `LH000026730`, Vilnius: one row a day since 1 January 1881, 16
columns, 51 041 rows, 6.1 MB on 21 December 2026. NOAA names no licence
(not CC0); its record of the data set asks for the citation "Menne et al.
(2012), doi:10.7289/V5D21VHZ" and says "In most cases, electronic downloads
of the data are free." The address:

```text
https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv
```

Its header and first three rows (184 bytes, then 100 bytes each, line ends
included):

```text
"STATION","DATE","LATITUDE","LONGITUDE","ELEVATION","NAME","PRCP","PRCP_ATTRIBUTES","SNWD","SNWD_ATTRIBUTES","TMAX","TMAX_ATTRIBUTES","TMIN","TMIN_ATTRIBUTES","TAVG","TAVG_ATTRIBUTES"
"LH000026730","1881-01-01","54.6331","25.1","156.0","VILNIUS, LH","    0",",,r",,,,,,,"   12",",,r"
"LH000026730","1881-01-02","54.6331","25.1","156.0","VILNIUS, LH","    0",",,r",,,,,,,"   -8",",,r"
"LH000026730","1881-01-03","54.6331","25.1","156.0","VILNIUS, LH","    0",",,r",,,,,,,"   16",",,r"
```

1. **Predict.** Before anything is saved: the size of all 51 041 rows, in
   bytes, from the rows above, and one reason it may differ from the 6.1 MB
   given; by what factor a zip shrinks it; how much memory the spreadsheet
   program holds with it open. Write each down with one reason.
2. **Solve.** Save the file with the browser (right-click the address,
   **Save Link As...**, or open it and **Save Page As**). Measure four
   numbers: the file in bytes; its zip; a spreadsheet file saved from it;
   the spreadsheet program's memory in the process list with the file open
   and after closing it.
3. **Check the machine's work.** Ask an LLM: "How big is a CSV file with
   51 041 rows and 16 columns, and how much smaller is it zipped?"
    - **Verify**, the result against its specification:
      its numbers against your four measurements.
    - **Validate**, the specification against the question:
      what the tool would have needed to know, and the question did not say.
      Write it down.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in.** In `README.md` of the folder: a table "predicted |
   measured" for the four numbers and one result line: the largest miss
   and its reason. In `AI_USE.md`, a new file in today's folder, the entry of
   step 3: four lines, which begin `- Tool:`, `- Predicted:`,
   `- Verified:`, `- Validated:`. No script and no `environment.yml` this
   week.

??? tip "Hint 1"
    Open the file in VS Code and go to its last lines (`Ctrl+End`, macOS
    `Cmd+Down`). Are they 100 bytes long?

??? tip "Hint 2"
    Count which columns are filled in 1881 and which in 2025.

??? tip "Hint 3"
    Look at what repeats, character for character, in every row. A zip
    stores a repeat once.

??? note "One solution"
    Computed on 21 December 2026; the file grows.

    | | Predicted | Measured |
    |--|--|--|
    | The file | 51 041 × 100 + 184 = 5 104 284 bytes | 6 119 696 bytes, a mean row of 119.9 bytes |
    | Zipped | | 573 791 bytes (Python's `zipfile`): 10.7 times smaller |
    | Spreadsheet file | | yours |
    | Memory of the spreadsheet, open | | yours |

    The prediction misses by 20%: the first rows have only `PRCP` and
    `TAVG`; the rows of 2025 fill more columns and are 89 to 138 bytes.
    The zip wins far more than on the LHCb table (2.25 times there): 53
    bytes of every row (station, latitude, longitude, elevation, name, with
    their quotes and commas) are the same in all 51 041 rows. Compare the
    spreadsheet's memory with the file's 6.1 MB: the program keeps each
    cell with its value, its type and its format.

**With your own project data:** the same four numbers for your project's
data file, and its format (text or binary), its encoding and how it marks
what it does not know.

---

## Part 4 · Show and discuss { #part-4 }

### 9. Two tables on the projector { #discuss }

<!-- 1:45 · 15 min -->

Two pairs show their table "predicted | measured".

**Ask the room:** whose reason for the gap between the prediction and the
6.1 MB held, and what did it assume?

??? note "Answer"
    Usually the pair that looked at the last rows as well as the first: a
    file's rows need not all be the same size.

**Ask the room:** why does one table zip ten times and the other only twice?

??? note "Answer"
    The Vilnius rows repeat 53 bytes each; the LHCb rows are numbers whose
    digits hardly repeat.

**Ask the room:** what did the spreadsheet's process hold beside the file?

??? note "Answer"
    The program itself, its windows, and each cell as an object with a
    type and a format: more than the file's bytes.

A size is predicted before it is measured; when the two differ, something
about the file is not yet understood.

---

## Aims practised

- 🔧 **Tool-agnosticism:** the same adder in any simulator; the same sizes
  in any file manager and spreadsheet program.
- 📁 **Efficient work with data and files:** a file's size predicted from
  rows × bytes per row, then measured as text, zipped, as a spreadsheet
  file and in memory.
- ♻️ **Reproducibility:** the prediction, the measurement and the LLM's
  answer written side by side in `README.md` and `AI_USE.md`, with the
  date of the file.
