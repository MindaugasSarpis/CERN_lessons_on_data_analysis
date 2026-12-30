# Seminar 1 · Data

**Paired lecture:** 01 Information and Data · **Format:** a showcase, then a problem, in class

<!-- ~120 min: the length pnpm timing:check reads -->

**Today's question:** do NOAA's daily record and the State Data Agency's table give the same July for Vilnius?

The lecturer runs Part 2 from this page; in Part 3 the room works in pairs.
Everything happens in VS Code, a browser and an LLM chat: no terminal and
no Python today. In the blocks stands the text to type, or what appears on
the screen.

**If time runs short:** leave out section 4 (the two encodings); its keys are on the editor card.

??? info "Before the session"
    - **Room:** internet, and laptops on which students can install
      programs. A pair whose laptop cannot install shares a neighbour's
      screen and installs in the break.
    - **No file is handed out.** One short file is typed from this page;
      the other is saved from its public address with the browser:
        - the daily record of the Vilnius station since 1881: NOAA National
          Centers for Environmental Information (NCEI), GHCN-Daily, station
          `LH000026730`; no licence named, not CC0; cite Menne et al.
          (2012), doi:10.7289/V5D21VHZ, with the date of access (6.1 MB).
          It stays in `data/raw` and is not put online.
        - the State Data Agency's mean temperatures (Valstybės duomenų
          agentūra, indicator `S2R003`, "Vidutinė temperatūra": eight
          towns, July, January and the year, 1990 and 1995–2023). Licence
          CC BY 4.0: the table's record on the
          [Lithuanian Data Portal](https://dataportal.gov.lt/en/datasets/sd000231),
          under **Distribution information**, read on 22 December 2026. The
          agency's older Official Statistics Portal is announced to be
          unavailable from 1 January 2027. The values are typed from this
          page; the README names the source and the licence.
    - **The numbers** on this page come from the copy of NOAA's file of
      17 December 2026 and from runs on 21 December 2026. NOAA rewrites the
      file; a line number or a count can change.
    - **An LLM chat:** any free one that takes a file. The lecturer's chat
      should run code; try the question once before the session.
    - **Keys** are written for Windows, macOS in brackets.

---

## Part 1 · Set up { #part-1 }

<!-- 0:00 · 15 min -->

VS Code, its Hex Editor, and an empty project folder.

### 1. Install VS Code and the Hex Editor { #install }

VS Code is a free editor for text, the same on Windows, macOS and Linux;
the Hex Editor shows the bytes of a file.

1. Open the address in a browser, click **Download** for your system,
   install it and start it. Close the **Chat** panel on the right if it is
   open.

    ```text
    code.visualstudio.com
    ```

    === "macOS"

        Open the downloaded file. Drag **Visual Studio Code** into
        **Applications**, then open it from there.

    === "Windows"

        Run the **User Installer** and keep every default; it needs no
        administrator password.

2. Open the Extensions view: `Ctrl+Shift+X` (macOS `Cmd+Shift+X`). Search
   for the text below and install **Hex Editor** by **Microsoft** (the
   publisher under the name).

    ```text
    hex editor
    ```

**Check:** **Hex Editor** is listed as installed.

### 2. Make the project folder { #folder }

One project, one folder; the files as they arrived go into `data/raw`.

1. **File** > **Open Folder...**, go to your home folder (the one with your
   user name), click **New Folder** in the dialog and type the name.

    ```text
    vilnius-s01
    ```

2. Select it, click **Open** (Windows **Select Folder**), answer **Yes, I
   trust the authors**.
3. Move the mouse over the Side Bar, click the **New Folder** icon, type
   the path. The `/` makes both folders at once.

    ```text
    data/raw
    ```

**Check:** `VILNIUS-S01` at the top of the Side Bar, `data` with `raw` inside it.

---

## Part 2 · Showcase { #part-2 }

The lecturer runs these; the room watches or does the same. A file with an
address: right-click the link > **Save Link As...** (Safari: **Download
Linked File As...**), go to `vilnius-s01` > `data` > `raw`, keep the name,
**Save**.

### 3. The lecture's file by line and by byte, and its question asked of an LLM { #file }

<!-- 0:15 · 15 min -->

A file is bytes plus a rule kept elsewhere; a chat's answer is checked against both.

1. Save [the station's file](https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv)
   (NOAA NCEI, GHCN-Daily; cite Menne et al. (2012), doi:10.7289/V5D21VHZ)
   into `data/raw` and click it. Go to the end: `Ctrl+End` (macOS
   `Cmd+↓`). The Status Bar:

    ```text
    Ln 51043, Col 1
    ```

    51 043 − 1 (the empty line after the last line end) − 1 (the line of
    column names) = 51 041 rows, one per day.

2. Go to a line by its number: `Ctrl+G`, then type the number.

    ```text
    12191
    ```

    ```text
    "LH000026730","1915-07-31","54.6331","25.1","156.0","VILNIUS, LH","    7",",,r",,,"  204",",,E","   95",",,E","  159",",,r"
    ```

3. Right-click the file in the Side Bar > **Open With...** > **Hex
   Editor**. Find by text: `Ctrl+F` (macOS `Cmd+F`), type `1915-07-31`.
   A few bytes further on, the `TMAX` field `"  204"`:

    ```text
    00152E20  20 37 22 2C 22 2C 2C 72 22 2C 2C 2C 22 20 20 32   7",",,r",,,"  2
    00152E30  30 34 22 2C 22 2C 2C 45 22 2C 22 20 20 20 39 35  04",",,E","   95
    ```

    `22 20 20 32 30 34 22`: a quote, two spaces, the characters `2` `0`
    `4`, a quote. That this is 20.4 °C is written only in NOAA's
    [readme](https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt),
    section III: "TMAX = Maximum temperature (tenths of degrees C)". (The
    offset on the left changes when NOAA rewrites the file; the text does
    not.)

4. Ask the lecture's question in a new chat, the file attached, typed as a
   student would:

    ```text
    What was the mean maximum temperature in July 2025?
    ```

    **If the chat does not take a 6.1 MB file:** in VS Code search for
    `"2025-07-` (with the quote mark), select the 31 lines it finds, and
    paste them into the chat under the file's first line. The 32 lines are
    folded below.

    ??? note "The 32 lines: the column names and July 2025"
        ```text
        "STATION","DATE","LATITUDE","LONGITUDE","ELEVATION","NAME","PRCP","PRCP_ATTRIBUTES","SNWD","SNWD_ATTRIBUTES","TMAX","TMAX_ATTRIBUTES","TMIN","TMIN_ATTRIBUTES","TAVG","TAVG_ATTRIBUTES"
        "LH000026730","2025-07-01","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  218",",,S",,,"  165","H,,S"
        "LH000026730","2025-07-02","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  273",",,S","  126",",,S","  208","H,,S"
        "LH000026730","2025-07-03","54.6331","25.1","156.0","VILNIUS, LH",,,,,,,"  127",",,S","  235","H,,S"
        "LH000026730","2025-07-04","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  229",",,S",,,"  171","H,,S"
        "LH000026730","2025-07-05","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  219",",,S",,,"  161","H,,S"
        "LH000026730","2025-07-06","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  278",",,S","  148",",,S","  210","H,,S"
        "LH000026730","2025-07-07","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  280",",,S",,,"  208","H,,S"
        "LH000026730","2025-07-08","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  248",",,S","  159",",,S","  197","H,,S"
        "LH000026730","2025-07-09","54.6331","25.1","156.0","VILNIUS, LH","  384","B,,S",,,,,,,"  160","H,,S"
        "LH000026730","2025-07-10","54.6331","25.1","156.0","VILNIUS, LH","   79","B,,S",,,,,"  144",",,S","  159","H,,S"
        "LH000026730","2025-07-11","54.6331","25.1","156.0","VILNIUS, LH","    3","B,,S",,,"  202",",,S",,,"  165","H,,S"
        "LH000026730","2025-07-12","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  248",",,S","  138",",,S","  189","H,,S"
        "LH000026730","2025-07-13","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  265",",,S","  118",",,S","  201","H,,S"
        "LH000026730","2025-07-14","54.6331","25.1","156.0","VILNIUS, LH",,,,,,,"  132",",,S","  189","H,,S"
        "LH000026730","2025-07-15","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  262",",,S","  148",",,S","  182","H,,S"
        "LH000026730","2025-07-16","54.6331","25.1","156.0","VILNIUS, LH","   10","B,,S",,,"  253",",,S",,,"  186","H,,S"
        "LH000026730","2025-07-17","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  233",",,S","  126",",,S","  181","H,,S"
        "LH000026730","2025-07-18","54.6331","25.1","156.0","VILNIUS, LH","   43","B,,S",,,"  264",",,S","  164",",,S","  192","H,,S"
        "LH000026730","2025-07-19","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  258",",,S","  180",",,S","  209","H,,S"
        "LH000026730","2025-07-20","54.6331","25.1","156.0","VILNIUS, LH","  170","B,,S",,,"  249",",,S",,,"  199","H,,S"
        "LH000026730","2025-07-21","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  259",",,S",,,"  204","H,,S"
        "LH000026730","2025-07-22","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  282",",,S",,,"  213","H,,S"
        "LH000026730","2025-07-23","54.6331","25.1","156.0","VILNIUS, LH","   28","B,,S",,,"  226",",,S",,,"  191","H,,S"
        "LH000026730","2025-07-24","54.6331","25.1","156.0","VILNIUS, LH","   13","B,,S",,,"  257",",,S",,,"  182","H,,S"
        "LH000026730","2025-07-25","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  254",",,S",,,"  186","H,,S"
        "LH000026730","2025-07-26","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  256",",,S","  156",",,S","  194","H,,S"
        "LH000026730","2025-07-27","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  270",",,S",,,"  202","H,,S"
        "LH000026730","2025-07-28","54.6331","25.1","156.0","VILNIUS, LH","  191","B,,S",,,"  245",",,S","  177",",,S","  203","H,,S"
        "LH000026730","2025-07-29","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  230",",,S",,,"  199","H,,S"
        "LH000026730","2025-07-30","54.6331","25.1","156.0","VILNIUS, LH","  269","B,,S",,,,,,,"  169","H,,S"
        "LH000026730","2025-07-31","54.6331","25.1","156.0","VILNIUS, LH","  130","B,,S",,,"  170",",,S",,,"  142","H,,S"
        ```

5. Then the same question as a specification, in a second new chat:

    ```text
    LH000026730.csv, NOAA GHCN-Daily: one row per day.
    TMAX is in tenths of °C; an empty TMAX was not measured.
    The second comma-separated field of TMAX_ATTRIBUTES is a quality flag (empty = passed).
    Mean TMAX of July 2025 in °C, flagged and empty values left out.
    Report the days used, the days left out, and the code.
    ```

    What Claude, told to answer as a chat assistant that runs Python,
    answered on 21 December 2026, three new sessions for each prompt
    ([how the runs were made](../checks.md#runs); your chat's words differ):

    ```text
    As asked:            24.7 °C, 26 of 31 days, the blank 3, 9, 10, 14, 30 July left out (three of three);
                         flags not mentioned (two), read at the first place (one)
    As a specification:  24.72 °C, 26 days used, 5 left out, 0 flagged (three of three)
    By hand:             6428 ÷ 26 ÷ 10 ≈ 24.7 °C, 26 of 31 days, 0 flagged
    ```

6. Make `AI_USE.md` in the folder (Side Bar, **New File**) and type its
   first entry. Every later seminar and the project keep this file, one
   entry of four lines per result. Verified: the result was checked against
   its specification. Validated: the specification was checked against the
   question.

    ```text
    # AI use

    ## Mean maximum of July 2025, Vilnius

    - Tool: Claude, told to answer as a chat assistant that runs Python; the file given; 21 December 2026.
    - Predicted: 20 to 30 °C; the five blank days left out.
    - Verified: the days used, 26 of 31; the quality flags at the second place, 0 of 26. Answer 24.7 °C.
    - Validated: 24.7 °C lies in the predicted range; the 5 days not measured can move the mean to 23.5 or 25.3 °C.
    ```

**Notice:** the specification's answer names its days and its flags; the plain question's answers had to be read for them.

**Ask the room:** which of the two answers do you trust, and what would you check first?

??? note "Answer"
    Both gave 24.7 °C here; the second says how. First check the count of
    days (26 of 31: the blanks were left out, not counted as 0, which gives
    20.7 °C), then the place where the quality flag was read. One run read
    it from the first place, which is empty for every `TMAX` of this file:
    the right "no flags" by the wrong rule.

---

### 4. One line with Lithuanian letters, in UTF-8 and in Windows-1257 { #encoding }

<!-- 0:30 · 8 min -->

An encoding is the table from characters to bytes. The same text in another table is other bytes, and bytes read by the wrong table come out garbled.

1. Make `note.txt` (Side Bar, **New File**), type the line, press `Enter`
   once. If the Status Bar, bottom right, reads `CRLF`, click it and pick
   `LF`. Save: `Ctrl+S` (macOS `Cmd+S`). It is the reading of the Šiauliai
   station at 00:00 UTC on 1 October 2025.

    ```text
    Šiaulių AMS: 6 °C
    ```

2. Open it with the Hex Editor.

    ```text
    00000000  C5 A0 69 61 75 6C 69 C5 B3 20 41 4D 53 3A 20 36  ..iauli.. AMS: 6
    00000010  20 C2 B0 43 0A                                    ..C.
    ```

    18 characters with the line end, 21 bytes: in UTF-8 `Š` is `C5 A0`,
    `ų` is `C5 B3`, `°` is `C2 B0`.

3. Write the same text by another table. In the text tab of `note.txt`,
   click `UTF-8` in the Status Bar > **Save with Encoding** > **Baltic
   (Windows 1257)**. Close the Hex Editor tab and open it again.

    ```text
    00000000  D0 69 61 75 6C 69 F8 20 41 4D 53 3A 20 36 20 B0  .iauli. AMS: 6 .
    00000010  43 0A                                            C.
    ```

    18 bytes, one per character: `Š` is `D0`, `ų` is `F8`, `°` is `B0`.

4. The mistake: read these bytes by the UTF-8 table. Status Bar
   `Windows 1257` > **Reopen with Encoding** > **UTF-8**.

    ```text
    �iauli� AMS: 6 �C
    ```

    `D0`, `F8` and `B0` are not UTF-8 on their own: `�` marks each.

5. The fix: **Reopen with Encoding** > **Baltic (Windows 1257)**: the line
   is back. Then **Save with Encoding** > **UTF-8**: 21 bytes again.

**Notice:** **Reopen with Encoding** changes only what is shown; **Save with Encoding** changes the bytes.

**Ask the room:** how many bytes does NOAA's file change when saved with Windows-1257?

??? note "Answer"
    None. Its 6 119 696 bytes are all ASCII (no byte above `7F`), and the
    128 ASCII characters have the same byte in UTF-8 and in Windows-1257.
    Only characters such as `Š` or `°` differ.

---

### 5. A table of the State Data Agency, and the README that describes both files { #sda }

<!-- 0:38 · 19 min -->

A file written by a Lithuanian spreadsheet uses `;` between fields and a decimal comma; the README is where a file's rule is written down.

1. The State Data Agency's mean July temperature in Vilnius, 2018–2023, as
   a Lithuanian export writes it. Make `data/raw/vilnius_july_sda.csv`
   (Side Bar, **New File**, type the path), type the seven lines, press
   `Enter` after the last, set `LF`, then **Save with Encoding** >
   **Baltic (Windows 1257)**.

    ```text
    Metai;Vidutinė temperatūra (°C)
    2018;19,5
    2019;17,1
    2020;17,6
    2021;22,4
    2022;17,7
    2023;18,1
    ```

2. Open it with the Hex Editor: 92 bytes.

    ```text
    00000000  4D 65 74 61 69 3B 56 69 64 75 74 69 6E EB 20 74  Metai;Vidutin. t
    00000010  65 6D 70 65 72 61 74 FB 72 61 20 28 B0 43 29 0A  emperat.ra (.C).
    00000020  32 30 31 38 3B 31 39 2C 35 0A 32 30 31 39 3B 31  2018;19,5.2019;1
    ```

    The separator `;` is `3B`, the decimal comma `2C`; `ė` is `EB`, `ū`
    `FB`, `°` `B0`, one byte each. Saved as UTF-8 the same text is 95
    bytes: `ė` `C4 97`, `ū` `C5 AB`, `°` `C2 B0`.

3. Make `README.md` in the folder and open its preview beside it: `Ctrl+K`,
   release, then `V` (macOS `Cmd+K`, then `V`). Type it; each Markdown
   sign is in the table under it.

    ```text
    # Vilnius in July

    Does NOAA's daily record give the State Data Agency's mean July for Vilnius?

    ## Data

    | | `LH000026730.csv` | `vilnius_july_sda.csv` |
    |--|--|--|
    | Source | [NOAA NCEI, GHCN-Daily](https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv) | [State Data Agency](https://dataportal.gov.lt/en/datasets/sd000231), indicator `S2R003`, typed from it |
    | Licence or terms | none named; cite Menne et al. (2012), doi:10.7289/V5D21VHZ | CC BY 4.0; credit the State Data Agency |
    | Fetched | (today's date) | (today's date) |
    | Unit | `TMAX`, `TAVG`: tenths of °C | °C |
    | Unknown is written | an empty field | – |
    | Separator | `,` | `;` |
    | Decimal sign | none (tenths) | `,` |
    | Encoding | ASCII | Windows-1257 |
    ```

    | You type | The preview shows |
    |--|--|
    | `# Title` | the title of the page |
    | `## Section` | a section heading |
    | `- item` | a list item |
    | `[text](address)` | a link |
    | `| a | b |` and the line `|--|--|` | a table |
    | `` `name` `` | a file name in code type |

**Notice:** the comma means two things in the two files: between fields in NOAA's, inside a number in the agency's.

**Ask the room:** what would a program that expects `,` between fields make of the line `2021;22,4`?

??? note "Answer"
    Two fields, `2021;22` and `4`: the year and the integer part glued
    together by `;`, and the decimal part as a value of its own. Nothing
    fails; the numbers are wrong. The README's "Separator" and "Decimal
    sign" rows say how to read the file.

### 6. Editor card { #card }

<!-- 0:57 · 3 min -->

| To | Windows | macOS |
|--|--|--|
| go to the end of a file | `Ctrl+End` | `Cmd+↓` |
| go to a line by its number | `Ctrl+G` | `Ctrl+G` |
| find, with a counter of the matches | `Ctrl+F` | `Cmd+F` |
| open a file as bytes | right-click > **Open With...** > **Hex Editor** | the same |
| find by text or by hex in the Hex Editor | `Ctrl+F`, then the text or the bytes | `Cmd+F` |
| the line end, the encoding | Status Bar: `LF`, `UTF-8` | the same |
| show the same bytes by another table | Status Bar encoding > **Reopen with Encoding** | the same |
| write the bytes by another table | Status Bar encoding > **Save with Encoding** | the same |
| preview Markdown beside the text | `Ctrl+K`, then `V` | `Cmd+K`, then `V` |
| save a file from a link | right-click > **Save Link As...** | Safari: **Download Linked File As...** |

---

## Part 3 · The problem { #part-3 }

### 7. Does NOAA's record give the State Data Agency's mean July for Vilnius? { #problem }

<!-- 1:00 · 45 min -->

The State Data Agency publishes one mean temperature per July for Vilnius
(indicator `S2R003`; the values are folded below). NOAA's daily record (`data/raw/LH000026730.csv`) has a daily mean,
`TAVG`, for every day of those Julys. Each pair takes one year from the
lecturer. Work in pairs, with any tools, an LLM too: the work is the
reasoning and the checks.

1. **Predict**, before any computing: by how much may two honest sources
   differ for one July, and why? One number, one reason.
2. **Solve.** The agency's value for your July; NOAA's value: the mean of
   the 31 `TAVG` values of that July, divided by 10. With an LLM (paste the
   lines found by a search for `"2021-07-`, with the quote mark, for 2021),
   a spreadsheet, or by hand.
3. **Check the machine's work.**
    - **Verify**, the result against its specification:
        - the days used: how many, and how many the month has;
        - the unit: `TAVG` is in tenths of °C;
        - the column: `TAVG`, not `TMAX`;
        - the quality flag, read as the second place between the commas: in
          `H,,S` it is empty, `H` is the measurement flag;
        - the first five days added by hand, against the machine's sum.
    - **Validate**, the specification against the question:
      NOAA's value against the agency's, and their difference against the
      one you predicted.

    Each result goes into `AI_USE.md` with four lines: the tool, the
    prediction, what was verified, what was validated, each check with its
    number. A kind that was not checked is written "not checked", never
    left out.

4. **Hand in.** In `README.md`, under a heading `## Result`: the two values,
   their difference and how each was obtained. The one result line also on
   the board, for example `2021: agency 22.4 °C, NOAA 22.2 °C, 31 days,
   difference 0.2 °C`. In `AI_USE.md`, the entry of step 3.

??? info "The agency's mean July temperature in Vilnius (°C), from indicator S2R003"
    | Year | July | Year | July | Year | July |
    |--|--|--|--|--|--|
    | 1990 | 15.5 | 2004 | 16.5 | 2014 | 20.1 |
    | 1995 | 18.1 | 2005 | 19.1 | 2015 | 17.3 |
    | 1996 | 15.4 | 2006 | 20.8 | 2016 | 18.2 |
    | 1997 | 17.9 | 2007 | 17.0 | 2017 | 16.7 |
    | 1998 | 16.4 | 2008 | 15.8 | 2018 | 19.5 |
    | 1999 | 20.5 | 2009 | 18.0 | 2019 | 17.1 |
    | 2000 | 15.8 | 2010 | 21.8 | 2020 | 17.6 |
    | 2001 | 20.8 | 2011 | 19.6 | 2021 | 22.4 |
    | 2002 | 20.8 | 2012 | 19.5 | 2022 | 17.7 |
    | 2003 | 19.7 | 2013 | 18.0 | 2023 | 18.1 |

    Every one of these 30 Julys has 31 `TAVG` values in NOAA's file, none
    flagged. 2008, 2021 and 2023 are always given out.

??? tip "Hint 1: where a July starts"
    Search for `"2008-07-01` with the quote mark: the quote stops
    `2008-07-01` matching inside another field. The 31 lines follow it.

??? tip "Hint 2: the unit and the column"
    `TAVG` is the 15th field, followed by its flags. `  178` is 17.8 °C. The
    sum of the 31 values is in tenths; divide by 31, then by 10.

??? note "One solution: three Julys"
    | July | Agency | NOAA: sum of 31 `TAVG` ÷ 31 ÷ 10 | First five days by hand | Line of 1 July |
    |--|--|--|--|--|
    | 2023 | 18.1 °C | 5557 → 17.9 °C | 178 + 158 + 172 + 191 + 192 = 891 | 50 268 |
    | 2021 | 22.4 °C | 6871 → 22.2 °C | 228 + 221 + 206 + 212 + 218 = 1085 | 49 538 |
    | 2008 | 15.8 °C | 5482 → 17.7 °C | 156 + 166 + 177 + 173 + 167 = 839 | 44 793 |

    Every `TAVG` of these Julys carries `H,,S`: measurement flag `H` (the
    average of hourly values), quality flag empty, source `S`. Over the 30
    Julys the two sources differ by at most 0.31 °C in 29 years; in 2008 by
    1.9 °C.

**With your own project data:** the same question for your file: does it
agree with a second, independent source for one number? Write both, their
difference and how each was made.

---

## Part 4 · Show and discuss { #part-4 }

### 8. The board's results { #discuss }

<!-- 1:45 · 15 min -->

Two or three pairs show their line and their check.

**Ask the room:** two honest sources differ by 0.1 to 0.3 °C in most years. Why?

??? note "Answer"
    A day's mean is made in more than one way: NOAA's `TAVG` with `H` is the
    average of hourly values; another maker may average fewer readings a
    day, or the maximum and the minimum. Both are then rounded to one
    decimal. In 15 of the 29 other years the difference lies between 0.1
    and 0.3 °C.

**Ask the room:** what do you do about 2008, where they differ by 1.9 °C?

??? note "Answer"
    Ask a third source, and say which source each number came from. The
    Open-Meteo archive (a reanalysis, CC BY 4.0, "Weather data by
    Open-Meteo.com") at the station's coordinates gives 17.7 °C for July
    2008, and for January 2008 −1.5 °C, against NOAA's −1.8 °C and the
    agency's −0.4 °C. Write all three in the README and a note to the
    table's maker; never edit the raw file.

**Ask the room:** which check caught which machine error in the room?

??? note "Answer"
    Collected on the board: a wrong count of days, `TMAX` taken for `TAVG`,
    the tenths not divided, a flag read at the wrong place. Each is caught
    by one of the checks of step 3, none by reading the answer's tone.

A number from a file is trusted when its rule, its count and a second
source agree with it.

---

## Optional, if the room is fast { #optional }

### 9. The project: a question, a source, `AI_USE.md` { #project }

<!-- 2:00 · 15 min, beyond the session -->

The whole grade is one individual project, on a question and data of your
own, developed through the course in a GitHub repository and presented
after the last lecture. Handed in: the repository with the code and the data (or
a link to them), a one-page report in English, a short video (10–30 s)
linked from the repository, and the presentation. It is graded on the four
aims: a reasoned choice of tools that others can use too; reproducibility
(another person rebuilds the results from the repository); automation (one
command rebuilds them); data and files well organised and documented.

1. A new folder for the project with its own `README.md`: one sentence with
   the question.
2. Its **Data** section: the source with its address, licence or terms,
   date fetched, unit, how "unknown" is written.
3. Its own `AI_USE.md`, the first entry in the four-line form of section 3:
   the tool, the prediction, what was verified, what was validated, each
   check with its number.

---

## Aims practised

- 📁 **Files:** the raw files kept as they arrived, in `data/raw`; rows
  counted against what they should be.
- ♻️ **Reproducibility:** the README says for each file its source, terms,
  date, unit, mark, separator, decimal sign and encoding; `AI_USE.md` says
  how each machine answer was checked.
- 🔧 **Tool-agnosticism:** CSV and Markdown are plain text; the same bytes
  read by another table, or by a program expecting another separator, give
  other text and other numbers.
