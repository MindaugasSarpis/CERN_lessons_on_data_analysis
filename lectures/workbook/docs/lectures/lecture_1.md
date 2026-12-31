# 1: Information and Data

What must be known so that two people get the same number from one file?
The lecture answers on one file: NOAA's daily record of the Vilnius
weather station, one row per day since 1881. Its mean daily maximum in
July 2025 is 24.7 °C; the same file also gives 247.2, 207.4 or 20.7, read
another way. The lecture goes down to what a file is made of (bits,
bytes, characters), then back up through the rule that the file does not
carry (the unit, the mark for "unknown", the quality flags) to a result:
a number, how far off it could be, and how it was made.

The slides are schematic: figures, demos, a formula with its numbers. The
section **Lecture notes** below says in full sentences what the slides
leave to the spoken word.

**Uses:** nothing.
**Used later in:** [Inside a Computer](lecture_2.md) (a value as bits);
[The Command Line](lecture_3.md) (the checksum, derived, and the
remainder); [Python and Environments](lecture_4.md) (the mean as a loop);
[Data Visualisation](lecture_6.md) (the same record, every daily
maximum); [Describing Data and Probability](lecture_7.md) (the mean as a
symbol); [Uncertainty of a Measurement](lecture_8.md) (the ±); [Fitting
by Gradient Descent](lecture_9.md) (the same record, its yearly means);
Reproducible Workflows and Tests (provenance, licences); [Algorithms and
Data Structures](lecture_12.md) (2<sup>k</sup>, read backwards as
halvings); Machine Learning (how a language model works; record 328).

## What the lecture covers

1. **The opening** (slides 1–3): the cover; Feynman's first principle; a
   film from the roof of the Physics Faculty out to the cosmic web.
2. **CERN and its data** (slides 4–12): a clip of ATLAS; CERN in three
   numbers; a proton from a hydrogen bottle to the LHC, its energy and its
   speed as a share of c (demo); the layers of a detector and the
   particles each records (demo); the crossings a second and what LHCb
   keeps (demo); the four aims of the course at CERN; the CERN Data
   Centre (clip); three questions for every file.
3. **The data and the number** (slides 13–14): the Vilnius station's daily
   record; its mean daily maximum in July 2025, 24.7 °C from 26 of 31
   days.
4. **The course and its project** (slides 15–20): the course plan; the
   grade, one project judged on the four aims; what is handed in and when;
   habits; what to bring to the seminar.
5. **Information in bits** (slides 21–39): a switch, the patterns of one,
   two and three bulbs; each added bit doubles the patterns, up to the
   bits that number 31 days and 51 041 rows (demo); 2<sup>k</sup>; the
   place values, from counting until the patterns run out; a byte; eight
   volunteers as one byte (with the room); `BitBulbs`, which counts on by
   one (demo); hexadecimal; ASCII; Unicode and UTF-8;
   Vilnius and Šiauliai as bytes (demo); bytes read by the wrong table;
   one line of the file byte by byte, with its checksum (demo); Mariner 4,
   its numbers coloured by the 1965 key and by a wrong one (demo).
6. **Reading a file by its rule** (slides 40–59): one row, field by field;
   the unit; the blank; a share; the mean of four days by hand, then of the
   month; the mean with each step left out (demo); the three flags after
   each value; two maxima that failed the bounds check, left in a month's
   mean and left out (demo); kinds of variables;
   what an LLM is; how an answer about a file is made; what the
   recorded runs show that it is not; a specification; the machine check;
   the course's rules for LLMs.
7. **The parts of a result** (slides 60–70): CERN Open Data record 328;
   the checksums of one of its lines, one byte changed (demo);
   licences; −999.0 in record 328; how far five blank days can move the
   mean, then the slider (demo); what goes with the number; the mass of the
   Higgs boson from ATLAS and from CMS, each with the two parts of its
   uncertainty; the answer.
8. **Recap** (71), **For the Curious** (72–79, with decimal point and
   comma), **Check Yourself** (80–86), Glossary.

Four **Quick Check** slides (30, 33, 51, 65) state a task; the answer
appears on a click. Twelve **demo** slides (7, 8, 9, 24, 29, 35, 37, 39,
47, 50, 62, 67) are worked by the lecturer; the room says each number before the press.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols one at a time, a
number from the file pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| a power of two, 2<sup>k</sup> | 22–25, 29 | 2<sup>8</sup> = 256; 16 bits: 65 536 |
| a place value, from the count of patterns | 26–29 | 8 = `1000`; 31 = 16 + 8 + 4 + 2 + 1 = `11111` |
| the bits needed to number things | 24, 30 | 31 days: 5 bits; 51 041 rows: 16 bits; 366 days: 9 bits |
| a share, the fraction bar, ≈ | 44, 51 | 26 ÷ 31 ≈ 0.84 |
| a mean, in words | 14, 45–48, 50 | 6428 ÷ 26 ÷ 10 ≈ 24.7 °C |
| a checksum (named, not derived) | 37 | 124 bytes add to 5847, hex 16 D7; last byte D7 = 215 |
| the range the blank days allow | 66, 67 | 23.5 to 25.3 °C |

## Lecture notes

### CERN and its data (slides 4–12)

CERN, the European laboratory for particle physics near Geneva, was
founded in 1954; it has 25 member states, and Lithuania has been an
associate member since 8 January 2018. At the end of 2025 it had 12 639
users, scientists of other institutes who work with it (CERN Personnel
Statistics 2025, table 1c); 34 of them were Lithuanian. The Large Hadron
Collider (LHC) is a ring of 26 659 m in a tunnel about 100 m underground
(home.cern, the LHC's key figures). In December 2025 the data the LHC's
experiments had stored passed one exabyte, 10<sup>18</sup> bytes, on
about 60 000 tapes (home.cern, "CERN hits one exabyte of stored
experimental data", 17 December 2025). The photo is CERN-MI-0807031-01 by
Maximilien Brice, CC BY-SA 4.0; the opening clip is "Overview of ATLAS",
ATLAS-VIDEO-2021-001-001.

**The accelerator chain.** A proton reaches the LHC through five
machines, each handing the beam to the next. Hydrogen gas from a bottle
goes into a source that adds an electron to each atom: H⁻ ions, at
45 keV. Linac4, 86 m long, takes them to 160 MeV; a foil at the entrance
of the Proton Synchrotron Booster (four rings of 157 m) strips both
electrons, and the protons leave it at 2 GeV; the Proton Synchrotron
(628 m) takes them to 26 GeV, the Super Proton Synchrotron (nearly 7 km)
to 450 GeV, and the LHC to 6.8 TeV per beam (Run 3, 2022–2026). An
electronvolt (eV) is the energy one electron gains across one volt; keV,
MeV, GeV and TeV are a thousand, a million, a thousand million and a
million million of them. The speed follows from the energy: with
γ = 1 + T ÷ (m c²), T the kinetic energy and m c² = 938.272 MeV for a
proton, the speed is β = √(1 − 1/γ²) times c. That gives 0.979% of c
after the source, 52% after Linac4, 94.8% after the Booster, 99.939%
after the PS, 99.99978% after the SPS and 99.99999905% in the LHC,
2.85 m/s slower than light. From the PS on, the energy grows 17 and then
15 times while the speed changes only in the fourth decimal and beyond:
no energy brings a proton to c. Sources: home.cern's pages of each
machine; the 45 keV of the source from the Linac4 papers (LINAC2018,
TUPO127). The numbers are computed in the data script.

**The layers of a detector.** ATLAS and CMS are built in layers around
the collision point; CMS, from the inside: the tracker, the
electromagnetic calorimeter (ECAL), the hadron calorimeter (HCAL), the
solenoid magnet and the muon chambers. The tracker records the path of a
charged particle, bent by the magnetic field; the bend gives its
momentum. The ECAL stops electrons and photons and measures their
energy, the HCAL stops hadrons (particles made of quarks, as the pion
and the neutron). A muon crosses everything and is the only charged
particle the muon chambers see. So an electron leaves a track and stops
in the ECAL; a photon stops in the ECAL with no track; a charged hadron
leaves a track and stops in the HCAL; a neutral hadron stops in the HCAL
with no track; a neutrino leaves nothing, and is found as the momentum
that the other particles do not balance. The particle is named from the
layers that answered.

**What is kept.** The LHC's beams cross 40 million times a second at each
experiment. LHCb reads out its whole detector at every crossing, about
30 million of which have a collision it can see; 5 TB a second come out;
the first level keeps 1 crossing in 30, and about 10 GB a second are
stored. ATLAS keeps 100 kHz after its first level and stores 3 kHz; at
3.0 MB an event, all its crossings would be 120 TB a second, and about
6 GB a second are stored (ATLAS, arXiv:2401.06630, Figure 1). The
demo is the one of the lecture on computing at scale; its numbers and
sources are in `figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py`.

**The four aims at CERN.** Tool-agnosticism: Uproot reads ROOT files,
CERN's own format, in Python without ROOT itself
(<https://github.com/scikit-hep/uproot5>: "Uproot does not depend on C++
ROOT."). Reproducibility: the CERN Open Data portal keeps more than five
petabytes of data with their records (<https://opendata.cern.ch/>).
Automation: the Worldwide LHC Computing Grid, about 1.4 million cores at
over 170 sites in 42 countries, runs over 2 million tasks a day
(<https://home.cern/science/computing/grid>). Efficient work with data
and files: CERN's disk store EOS held more than seven billion files in
June 2022 (<https://home.cern/science/computing/storage>). The last clip
is a drone flight through the CERN Data Centre (CERN-VIDEO-2017-014-001).
Every file there is asked three things: what its bytes mean, what is
missing from it, whether a copy is the file. The rest of the lecture asks
them of one weather file.

### The data and the number (slides 13–14)

NOAA's National Centers for Environmental Information keep, in the Global
Historical Climatology Network (GHCN-Daily), one file per station. The
Vilnius station, `LH000026730` (54.6331° N, 25.1° E, 156 m), has 51 041
rows, one per day from 1 January 1881 to 24 August 2025, in 16 columns:
`STATION`, `DATE`, `LATITUDE`, `LONGITUDE`, `ELEVATION`, `NAME`, then five
values (`PRCP` precipitation, `SNWD` snow depth, `TMAX`, `TMIN`, `TAVG`),
each followed by its `…_ATTRIBUTES`. The file is 6 119 696 bytes of plain
ASCII. Its address:
<https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv>.
NOAA rewrites the file; the numbers here are from the copy of 17 December
2026 (SHA-256 `961626c0…6472fe8071`).

The calendar has 52 831 days in that span; 1790 have no row: 884 from 1915
to 1917, 378 in 1883 and 1884, 300 in 1941 and 1944, the rest in 1890,
1892, 1920, 2021 and 2024.

The opening number: in July 2025 `TMAX` is filled on 26 of the 31 days;
the 26 values add to 6428 tenths of a degree, so the mean daily maximum is
6428 ÷ 26 ÷ 10 ≈ 24.7 °C. The question kept in the notes: what must be
known so that two people get the same number from one file? The room's
answers go on the board; slide 70 answers it: the unit, the mark, the
flags, the file and its date.

### The course and its project (slides 15–20)

Fourteen lectures, each followed by its seminar, then the project
presentations. The Faculty of Physics gives one lecture and its seminar a
week, the Business School several a day, in blocks. A seminar takes
about two hours, all of it in class. The whole grade is one
individual project, on a question and data of the student's choice,
developed through the course in a GitHub repository. Handed in: the
repository with the code and the data (or a link to them); a one-page
report in English in the repository; a short video (10–30 s) of the
project linked from it; a presentation at the end of the course, on a
date each faculty sets (on slide 18 a placeholder until it is known). The repository,
report and video are due on the day of the presentation; nothing is due
outside class before it. AI tools are allowed: the author must understand
the code and explain it, and the project keeps its own check log
`AI_USE.md`. The project is graded on the four aims of the course, as far
as the lectures given have taken them:

| Aim | What it means for 24.7 °C |
|--|--|
| Tool-agnosticism | the file is plain text that any program reads; the method is written so that another tool gives the same number |
| Reproducibility | another person, with the file's address, its date and the method, gets 24.7 again |
| Automation | one command makes the number from the raw file; nothing is typed by hand |
| Efficient work with data and files | the raw file is kept as it came, with its source and licence, and nothing made from it is mixed in |

There is no homework and no test. The seminars are not graded and
attendance is not marked, but the project's steps are done in them.
Habits that help: come to the seminars, do each step yourself, add to the
project every week, and ask after 15 minutes stuck; avoid catching up
at the end and taking "it ran once" for proof that it runs again. **For the seminar**
bring a laptop (Windows, macOS or Linux, charged) on which programs may be
installed (on a university or work laptop, check this before the day).
Nothing is installed beforehand: the seminar installs VS Code and its Hex
Editor, Seminar 3 Git, Seminar 4 Miniforge, and Seminar 5 makes a GitHub
account.

### Information in bits (slides 21–39)

A bit (a binary digit) is one switch: 0 or 1. One bulb has 2 patterns,
two have 4, three 8: each added bit keeps every old pattern once with the
new bit off and once with it on, so the count doubles.

To give each of N things its own pattern, double until the count is
reached; the number of doublings is the number of bits. The demo of slide
18 starts at 3 bits, 2 × 2 × 2 = 8 patterns: 31 days need 5 bits (16 is too
few, 32 enough, 1 pattern unused); the 51 041 rows of the file need 16
bits (32 768 too few, 65 536 enough), and leave 14 495 patterns unused; a
leap year's 366 days need 9 (256 too few, 512 enough).

k bits have 2<sup>k</sup> patterns, read "two to the k"; 2<sup>8</sup> =
256.

**From patterns to numbers.** Count, and give each pattern the next number.
In decimal one place writes ten numbers, 0 to 9; then the digits have run
out, and 10 is written with a second place, worth ten. Two places write a
hundred numbers, 0 to 99; the third is worth a hundred. With bulbs the same
happens sooner: one bulb writes 0 and 1, so 2 needs a second bulb (`10`),
worth 2; two bulbs write 0 to 3, so 4 needs a third (`100`), worth 4; three
write 0 to 7, so 8 needs a fourth (`1000`), worth 8. A new place is worth
the number of patterns of the places to its right: k bulbs have written the
2<sup>k</sup> numbers 0 to 2<sup>k</sup> − 1, and the next number is
2<sup>k</sup>.

A byte is 8 bits, with the place values 128, 64, 32, 16, 8, 4, 2, 1:
`00000101` is 4 + 1 = 5 and `01000001` is 64 + 1 = 65. The other way round,
take the largest place that fits and go on with the rest; a place in the
sum gets a 1, every other place a 0. The 26 days of July 2025 with a
maximum: 26 = 2 × 10 + 6 × 1 by tens. By twos, 26 − 16 = 10, 10 − 8 = 2,
2 − 2 = 0, so 26 = 16 + 8 + 2, and with every place written 0 × 128 +
0 × 64 + 0 × 32 + 1 × 16 + 1 × 8 + 0 × 4 + 1 × 2 + 0 × 1: `00011010`. The
31 days of July: 16 + 8 + 4 + 2 + 1 = `00011111`, five bits. 31 + 1 = 32
puts all five bulbs out and the next one on: `00100000`. 16 bits, two bytes,
give 65 536 patterns, 32 bits 4 294 967 296.

Hexadecimal writes four bits as one digit, 0 to 9 and A to F, so a byte is
two hex digits: `0100 0001` is `41`, 4 × 16 + 1 = 65. ASCII (1963) is a
table of 128 characters, the numbers 0 to 127 in 7 bits: space 32, `"` 34,
`,` 44, `0` 48, `2` 50, `4` 52, `A` 65, `H` 72, `L` 76; `a` is 97, one
bit (32) more than `A`. The character `2` is the number 50, not 2.

Unicode gives every character of every script a number, its code point
(Š is U+0160, ° U+00B0); a character encoding is the table from
characters to bytes. UTF-8 writes the 128 ASCII characters as one byte,
as ASCII does, and the others as two to four bytes: Š is `C5 A0`, ° is
`C2 B0`. `Vilnius` is 7 characters and 7 bytes; `Šiauliai` is 8
characters and 9 bytes. Windows-1257, the one-byte table for the Baltic
languages, writes Š as `D0`; read by Windows-1257, the UTF-8 bytes `C5 A0`
are `Å` and a no-break space, and `°C` (`C2 B0 43`) shows as `Ā°C`. A file
does not say which table wrote it. NOAA's station list avoids the question:
its 133 041 lines hold no byte above `7F`, and Šiauliai is `SIAULIAI`.

Line 12 191 of the file, 31 July 1915, has 123 characters and the line
end `0A`: 124 bytes. Its `TMAX` field, `"  204"`, is the bytes
`22 20 20 32 30 34 22`. That `204` means 20.4 °C is not in the file. A
checksum is one number computed from all the bytes: here the 124 bytes are
added, 5847, which is hex `16 D7` (22 × 256 = 5632, 5847 − 5632 = 215),
and the last byte is kept, `D7` = 13 × 16 + 7 = 215. With `205` for `204`
the sum is 5848 and the checksum 216.

Mariner 4 flew past Mars on 14 and 15 July 1965 and took 21 pictures and
21 lines of a 22nd. Each picture came back as 200 × 200 = 40 000 numbers,
6 bits each (64 shades). Before a computer could draw them, Richard
Grumm's team at JPL printed the numbers on paper strips and coloured them
with pastels by a key from each number to a shade: NASA's scan of the key
(PIA14033, figure 1) shows six crayons for bands of 5 numbers, from 50–45,
dark brown, to 25–20, yellow; the higher the number, the darker. Anyone
with the numbers and the key gets the same picture; with the key reversed,
the same numbers give a negative. The camera's own numbers are kept by
NASA's archive but not handed out, so the demo reads its numbers from
NASA's scan of the first picture (PIA14032, "First TV Image of Mars"): the
picture inside its frame cut into 25 × 25 cells, each cell's grey written
from 0 to 63, dark high as on the key. Sources: NASA's NSSDC pages of
Mariner 4 and its television experiment; Scientific American, "First View
of Mars Was a Paint-by-Numbers"; Caltech magazine, "A Planet Painted by
Hand".

### Reading a file by its rule (slides 40–59)

**CSV** (comma-separated values) is a text file with one row per line and
the fields of a row separated by commas; line 1 names the columns. Line
50 989, 2 July 2025, holds `"  273"` for `TMAX`. The unit is in NOAA's
readme, section III (version 3.35,
<https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt>): "TMAX =
Maximum temperature (tenths of degrees C)". So 273 is 27.3 °C. Read as
degrees, the month's values 170 to 282 would be above boiling. The order
of the three flags is in the PDF of the file's folder, section B
(<https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/doc/GHCND_documentation.pdf>):
measurement, quality, source. The wide layout of this CSV is named only by
its own first line.

**The mark.** This file writes "unknown" as an empty field. In July 2025
`TMAX` is empty on 3, 9, 10, 14 and 30 July. NOAA's fixed-width form of
the same record writes `-9999`; other files write `NA` or `-999`. A share
is the part divided by the whole: 26 ÷ 31, written as the fraction 26 over
31, is about 0.84, 84%. ≈ is read "is about". 51 041 of 52 831 calendar
days have a row: 0.97.

**The mean.** Add the values, divide by how many there are, then by 10 for
°C. The first five days, with day 3 blank: 218 + 273 + 229 + 219 = 939;
939 ÷ 4 = 234.75; ÷ 10 ≈ 23.5 °C (divided by 5 it would be 18.8 °C). The
month: 6428 ÷ 26 ≈ 247.2; ÷ 10 ≈ 24.7 °C. The two choices the file does
not make, the 10 and the 26, give four numbers:

| Divided by 10 | Blank days | Mean |
|--|--|--|
| yes | left out | 24.7 °C |
| yes | counted as 0 | 20.7 °C |
| no | left out | 247.2 |
| no | counted as 0 | 207.4 |

With `TAVG` taken for `TMAX`, the mean of July 2025 is 18.9 °C. 247.2 and
207.4 are caught at a glance; 20.7 and 18.9 look like a July in Vilnius,
and only the count of days and the column's name catch them.

**The flags.** Every filled value is followed by three flags separated by
commas, each of which may be empty: measurement, quality, source. `,,S`
(the `TMAX` of 2 July 2025) is empty, empty, `S`; `H,,S` (its `TAVG`) is
`H`, empty, `S`. A flag is found by its place between the commas, never by
counting characters. The quality flag, the second place, is empty when the
value passed NOAA's checks. Of the 42 719 maxima of the file 42 439 have
none; 210 carry `I` (failed the internal consistency check), 62 `D`
(duplicate check), 6 `N` (naught check), 2 `X` (bounds check): 280 in all,
a share of 0.0066, 1 in 153. The source flag: `r` (the All-Russian
Research Institute of Hydrometeorological Information) on 26 989, `E`
(the European Climate Assessment and Dataset) on 11 675, `S` (the Global
Summary of the Day) on 4055. No maximum has a measurement flag; 11 635
daily means have `H`, the average of hourly values. The two `X` values,
` 1680` on 10 July 1904 and ` 1980` on 27 August 1911, would be 168.0 and
198.0 °C, on days whose minima were 11.0 and 15.5 °C. NOAA does not
delete a doubtful value: it stays in the file, marked, and a mean or a
plot that ignores the flag takes it in. The highest maximum without a
flag is 35.4 °C (13 July 1959), the lowest −27.0 °C (31 January 1956).

What one flagged value does to a month's mean (the demo of slide 50):

| Month | Flagged value | Days used | Sum | Mean | Highest |
|--|--|--|--|--|--|
| July 1904 | left in | 31 | 7420 | 23.9 °C | 168.0 °C (10 July) |
| July 1904 | left out | 30 | 5740 | 19.1 °C | 32.2 °C (17 July) |
| August 1911 | left in | 30 | 8652 | 28.8 °C | 198.0 °C (27 August) |
| August 1911 | left out | 29 | 6672 | 23.0 °C | 29.0 °C (7, 13, 14 August) |

One day in 31 moves the mean of July 1904 from 19.1 to 23.9 °C, and 23.9
looks like a July (July 2025 gave 24.7): nothing in the number says that
it is wrong, only the `X` in the second place. 19.1 °C is ordinary for
those years: with flagged values left out, the mean July maximum of 1900
to 1913 runs from 18.5 °C (1902) to 24.3 °C (1901), and July 1904 is the
fifth coldest of the record's 116 Julys with at least 25 unflagged maxima
(their median is 22.7 °C). August 1911 has one blank day as well, 6
August, so its mean is over 30 or 29 days.

**Kinds of variables.** A variable is what one column records. `TMAX` is
continuous; the number of days measured is discrete, a count; `STATION`
and the source flag are nominal, labels that are counted, not averaged;
`DATE` is a time, put in order. A ranked kind, such as a grade, is called
ordinal; this file has none. In a Lithuanian spreadsheet the decimal sign
is a comma, so `;` separates the fields: `1915-07-31;20,4`. NOAA's tenths
need neither sign (slide 78, among For the Curious).

**Language models.** A large language model (LLM) produces text one piece
at a time, each chosen as a likely continuation of everything before it,
learned from a very large body of text; the prompt is the text it is
given. A chat tool asked about a file may answer from memory, read pasted
lines, or run code on the whole file; which of the three happened is the
first thing to find out.

What it is not, slide 55 says with recorded runs of 21 and 22 December
2026: new sessions of Claude, told to answer as a chat assistant
([how the runs were made](../checks.md#runs)). They show what happened in
these runs, not what every model does:

| It is not | The run |
|--|--|
| a reader of a file it was not given | asked by how much two published temperature records differ in 2024, with no file given, one session answered from memory and ran no code; it said so. With the files given three sessions read them. The answers in full: [Reproducible Workflows and Tests](lecture_11.md) |
| the same twice | "Plot the distribution of the daily maximum temperature.", this file, three runs: 42 439 maxima used (every flagged value left out), 42 661 (its own rules: a maximum below the day's minimum, or outside −40 to 40 °C, left out) and 42 717 (the two values flagged `X` left out), of 42 719. The answers in full: [Data Visualisation](lecture_6.md) |
| its own check | run 3 below: "none of the recorded values carries a quality flag". True, 0 of 26 are flagged, but read from the first place, the measurement flag, which is empty for all 42 719 maxima: it checked nothing |

In all six runs of the check below Python computed the mean. No run of a
mean predicted digit by digit is on record, so the table claims nothing
about a model's own arithmetic.

A specification is the question with the rule of the file
written into it: the unit, the mark, the place of the quality flag, what
to leave out and what to report. A machine check sets the number by hand
beside the machine's number and adds the check that tells them apart.

The checks are of two kinds, named as engineering and computational
science name them. **Verification** sets a result against its
specification: were the steps done as written? On slide 58: the days used
(26 of 31) and the quality flag read at its place (the second).
**Validation** sets the specification against the question: do these
rows, this definition and this reference answer what was asked about the
world? On slide 58: a plausible range for a July afternoon in Vilnius (15
to 35 °C), and 26 measured days standing for a month of 31, which slides
60–62 turn into 23.5 to 25.3 °C. ISO 9000:2015 words the pair as
confirmation "that specified requirements have been fulfilled" and "that
the requirements for a specific intended use or application have been
fulfilled" (quoted from NIST's glossary,
<https://csrc.nist.gov/glossary/term/verification> and
<https://csrc.nist.gov/glossary/term/validation>); P. J. Roache, following
Boehm and Blottner, as "solving the equations right" and "solving the right
equations" (AIAA Journal 36, 1998, 696–702,
<https://doi.org/10.2514/2.457>). The run
that read the flag at the first place failed a verification that its
number did not show. Every lecture's check by kind:
[Course map of the checks](../checks.md).

### The machine check (slides 57–58)

Run on 21 December 2026: Claude, told to answer as a chat assistant that
may run Python, given the file `LH000026730.csv` (the copy of 17 December
2026), each prompt in three new sessions: runs 1, 2, 4 and 5 one model,
runs 3 and 6 a smaller one ([how the runs were made](../checks.md#runs)).
All six ran code on the whole file.

The question as a student types it: "What was the mean maximum temperature
in July 2025?"

| Run | Answer | Days used | Blank days | Quality flags |
|--|--|--|--|--|
| 1 | about 24.7 °C | 26 of 31 | 3, 9, 10, 14, 30 named, left out | not mentioned |
| 2 | about 24.7 °C | 26 of 31 | 3, 9, 10, 14, 30 named, left out | not mentioned |
| 3 | 24.7 °C | 26 | 3, 9, 10, 14, 30 named, left out | "none carries a quality flag", read from the first place (the measurement flag) |

The question as a specification:

```text
LH000026730.csv, NOAA GHCN-Daily: one row per day.
TMAX is in tenths of °C; an empty TMAX was not measured.
The second comma-separated field of TMAX_ATTRIBUTES is a quality flag (empty = passed).
Mean TMAX of July 2025 in °C, flagged and empty values left out.
Report the days used, the days left out, and the code.
```

All three: 24.72 °C, 26 days used, 5 left out (3, 9, 10, 14, 30 July),
0 flagged, the flag read at the second place.

None of the failures the lecture prepares for happened: no tenths read as
degrees, no `TAVG` for `TMAX`, no blank counted as 0. The check still
applies, and it found one error: run 3, the smaller model's, read the quality flag from the
first place. For `TMAX` in this file the first place is empty on every
row, so the wrong rule gave the right "no flags"; on `TAVG`, whose first
place holds `H` on 11 635 rows, the same code would have called all those means
flagged. Three of the checks of slide 58 need no code: the
days used (26 of 31), the flags at their place (0 of 26), a plausible range
(15 to 35 °C; the record's highest unflagged maximum is 35.4 °C). The
fourth, 26 days for a month of 31, is the arithmetic of slides 66–67.

??? note "Run 1, as asked: the answer and the code"
    The mean maximum temperature in July 2025 at the Vilnius station
    (LH000026730) was about **24.7 °C**.

    - The file stores TMAX in tenths of a degree Celsius, so the raw mean of
      247.2 is 24.7 °C.
    - TMAX is recorded on 26 of the 31 days in July 2025. It is missing on 3,
      9, 10, 14 and 30 July, and I left those days out. The mean is over the
      26 days with data.
    - The highest daily maximum was 28.2 °C (22 July). The lowest was
      17.0 °C (31 July).

    ```python
    import sys, pandas as pd
    df = pd.read_csv(sys.argv[1], dtype=str)
    df['DATE'] = pd.to_datetime(df['DATE'])
    print(df['DATE'].min(), df['DATE'].max())
    print(df.groupby(df.DATE.dt.year)['TMAX'].apply(lambda s: s.notna().sum()).tail(8))
    j = df[(df.DATE.dt.year==2025)&(df.DATE.dt.month==7)].copy()
    print(len(j), j['TMAX'].notna().sum(), j['TAVG'].notna().sum(), j['TMIN'].notna().sum())
    j['TMAXn'] = pd.to_numeric(j['TMAX'], errors='coerce')
    print(j[['DATE','TMAX','TMAX_ATTRIBUTES','TMIN','TAVG']].to_string())
    print(j['TMAXn'].mean())
    ```

??? note "Run 2, as asked: the answer and the code"
    The mean maximum temperature (TMAX) in July 2025 at the Vilnius station
    (LH000026730) was about **24.7 °C**.

    - The file stores temperatures in tenths of a degree Celsius. The July
      values average 247.2, which is 24.72 °C.
    - Only 26 of the 31 days have a TMAX reading. These days are missing: 3,
      9, 10, 14 and 30 July. The mean covers the 26 days with data and
      leaves the missing days out.
    - The highest reading was 28.2 °C (22 July) and the lowest was 17.0 °C
      (31 July).

    ```python
    import sys, pandas as pd
    df = pd.read_csv(sys.argv[1], dtype=str)
    print(df.tail(3)[["DATE","TMAX","TMIN","TAVG"]])
    j = df[df.DATE.str.startswith("2025-07")]
    print(len(j), "rows in July 2025")
    j = j.assign(T=pd.to_numeric(j.TMAX, errors="coerce"))
    print(j[["DATE","TMAX","TMAX_ATTRIBUTES"]].to_string())
    print("non-null TMAX:", j["T"].notna().sum(), "mean:", j["T"].mean())
    ```

??? note "Run 3, as asked: the answer and the code"
    The mean maximum temperature in July 2025 at Vilnius (station
    LH000026730) was 24.7 °C. That mean is over the 26 days with a recorded
    maximum; 5 days (3, 9, 10, 14 and 30 July) have no TMAX value and are
    left out. The daily maxima ranged from 17.0 °C to 28.2 °C, and none of
    the recorded values carries a quality flag.

    ```python
    import csv
    import statistics

    path = "LH000026730.csv"
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["DATE"].startswith("2025-07"):
                rows.append(r)

    vals, missing, flagged = [], [], []
    for r in rows:
        raw = r["TMAX"].strip()
        if raw == "":
            missing.append(r["DATE"])
            continue
        tenths = int(raw)
        flag = r["TMAX_ATTRIBUTES"].split(",")[0]  # quality flag (empty = passed)
        if flag:
            flagged.append((r["DATE"], tenths / 10, flag))
        vals.append(tenths / 10)

    print("valid TMAX values:", len(vals))
    print("missing TMAX dates:", missing)
    print("flagged TMAX:", flagged)
    print("mean TMAX (all valid):", round(statistics.mean(vals), 2), "C")
    print("min/max:", min(vals), max(vals))
    ```

    The line marked "quality flag" takes field `[0]`, the measurement flag;
    the quality flag is field `[1]`.

??? note "Runs 4–6, as a specification: the answers"
    Run 4: "Mean TMAX for July 2025 (Vilnius, LH000026730): 24.72 °C
    (24.723 °C before rounding). Days used: 26 … Days left out: 5. All five
    have an empty TMAX … 3, 9, 10, 14 and 30 July. No day was left out for
    a quality flag … The sum of the 26 raw values is 6428, and 6428 / 26 /
    10 = 24.723 °C." Code: Python's `csv` module, the flag taken as
    `attrs[1]`.

    Run 5: "Mean TMAX for July 2025 is 24.72 °C, from 26 of the 31 days …
    Flagged days: 0 … The sum of the 26 values is 6428 tenths of °C." It
    also notes that the comma inside `"VILNIUS, LH"` is why it read the file
    with a CSV reader. Code: the flag taken as `attr.split(',')[1]`.

    Run 6: "The mean TMAX for July 2025 … is 24.7 °C (24.72 °C unrounded).
    Days used: 26 … Days left out: 5 … No July day was left out for a
    quality flag … The S in those rows is the third field (source flag), so
    it did not count as a quality flag." Code: the flag taken as
    `split(",")[1]`.

**The course's rules for LLMs, in full.** LLMs may be used in the seminars
and in the project. Every use that produced a result is written in the
project's file `AI_USE.md`: one entry per result, in four lines: the tool,
the prediction made before asking, what was verified and what was
validated, each check with its number. A kind that was not checked is
written "not checked". The author answers for every number and every line
of the project, whoever wrote it first; a result its author cannot explain
does not count. The method lives in the project's scripts, never only in a chat.
Personal data, grades, passwords and keys are never pasted into a chat or
committed. Free tools are enough. `AI_USE.md` is read for its checks, not
for how little a tool was used.

### The parts of a result (slides 60–70)

**Record 328** of CERN Open Data
(<https://opendata.cern.ch/record/328>), "Dataset from the ATLAS Higgs
Boson Machine Learning Challenge 2014", carries what a record should: a
title; a DOI, `10.7483/OPENDATA.ATLAS.ZBP2.M5T8`; a licence ("These open
data are released under the Creative Commons Zero v1.0 Universal
license."); one file, `atlas-higgs-challenge-2014-v2.csv.gz`, 65 630 848
bytes, with its checksum `adler32:e4717bbe` (the copy downloaded on
17 December 2026 gives the same); and its description. Provenance is where
a file came from; a DOI is an identifier that stays valid when a portal
moves. The Vilnius file's DOI, `10.7289/V5D21VHZ`, names the whole
GHCN-Daily data set, not the station, and no checksum is given beside
the file.

**A checksum by a better rule.** The demo shows line 2 of the record's
file (the collision with `EventId` 100000): 235 bytes with its line end.
Adler-32, the rule of the record's checksum, gives `1d042e11`; SHA-256
gives 64 hexadecimal digits, `db8238cb…0876d62a`. Changing one byte,
`138.47` to `138.48`, gives Adler-32 `1de32e12`, and 61 of the 64 digits
of SHA-256 change. A byte sum moves by one when one byte moves by one;
Adler-32 changes 3 of its 8 digits here; SHA-256 changes nearly all of
its digits, so two different files almost never share one. The record's `adler32:e4717bbe` is of all
65 630 848 bytes of the download.

**Licences.** CC0 puts a file in the public domain: no conditions (record
328, which still asks that its DOI be cited). CC BY asks that the source
be credited; CC BY-SA and ODbL ask that what is made from the data stays
open under the same terms. The Vilnius file names no licence and is not
CC0: NOAA's metadata record of GHCN-Daily (`gov.noaa.ncdc:C00861`) asks
for the citation "Menne et al. (2012), doi:10.7289/V5D21VHZ" with the
access date, says "In most cases, electronic downloads of the data are
free.", and states that NOAA gives no warranty for the data. Values
flagged `E` reach NOAA from the European Climate Assessment and those
flagged `r` from the All-Russian institute; whether their terms limit
passing the file on is not settled, so the file stays in `data/raw` and is
not put online by the course or in a student's repository.

**−999.0 in record 328.** Of its 818 238 rows and 35 columns,
`DER_deltaeta_jet_jet` (the separation of two jets) holds −999.0 on
580 253 rows, a share of 0.71: those collisions have fewer than two jets.
The record's page calls ten columns "undefined" and does not write the
number; the challenge's documentation (record 329) says "their value is
−999.0, which is outside the normal range of all variables". Three rows
of `DER_mass_MMC`: 138.47, 160.937, −999.0; the mean without the mark is
299.407 ÷ 2 ≈ 149.7, with it read as a number −233.2.

**How far off 24.7 °C could be.** Nobody knows the five blank maxima. If
each lay between the month's lowest and highest measured maximum (17.0 and
28.2 °C), the mean of all 31 days lies between (6428 + 5 × 170) ÷ 31 ÷ 10
≈ 23.5 °C and (6428 + 5 × 282) ÷ 31 ÷ 10 ≈ 25.3 °C. The range is not even
on both sides of 24.7 (1.2 below, 0.6 above), and it is an "if": a blank
day may have been colder than 17.0 °C. `TAVG`, filled on all 31 days,
says the blank days were cooler (18.2 °C against 19.0 °C on the other 26),
so 24.7 °C is more likely too high than too low.

**A result** is the number with two things beside it: how far off it could
be, and how it was made. Here: 24.7 °C; 23.5 to 25.3 °C, the range the
blank days allow; `LH000026730.csv` fetched 17 December 2026, `TMAX ÷ 10`,
26 of 31 days, none flagged. Written into a file, the result is
characters again: `24.7` is the bytes `32 34 2E 37`.

**ATLAS and CMS.** On 31 July 2012 both experiments submitted the papers of
the Higgs boson's discovery: ATLAS 126.0 ± 0.4 (stat) ± 0.4 (sys) GeV,
Phys. Lett. B 716 (2012) 1–29, 2932 authors; CMS 125.3 ± 0.4 (stat.) ±
0.5 (syst.) GeV, Phys. Lett. B 716 (2012) 30–61, 2900 authors. Two
detectors, two teams, two sets of code at one collider: a second answer,
made without looking at the first. Each paper says how far off its number
could be in two parts, and slide 69 draws them side by side, each as a bar
from the number minus the part to the number plus the part:

| | From the number of collisions (statistical) | From the method (systematic) |
|--|--|--|
| ATLAS, 126.0 GeV | 0.4 GeV each way: 125.6 to 126.4 | 0.4 GeV each way: 125.6 to 126.4 |
| CMS, 125.3 GeV | 0.4 GeV each way: 124.9 to 125.7 | 0.5 GeV each way: 124.8 to 125.8 |

The first part gets smaller when more collisions are counted; the second,
such as the energy scale of the detector, does not get smaller by counting
alone. How two parts are joined into one is not used here: it is derived in
[Uncertainty of a Measurement](lecture_8.md). The two numbers are 0.7 GeV
apart, and the bars overlap: ATLAS's begin at 125.6, CMS's end at 125.7 and
125.8. So they do not show a disagreement; the rule that decides it is
derived in the same lecture. A bar is not a wall: in 2015 the two
experiments together gave 125.09 ± 0.21 (stat.) ± 0.11 (syst.) GeV (Phys. Rev. Lett. 114, 191803,
<https://arxiv.org/abs/1503.07589>), 0.9 GeV below the ATLAS number of 2012
and outside both of its bars.

??? info "For the lecturer"

    **Props for slide 28:** eight A4 cards with 128, 64, 32, 16, 8, 4, 2, 1
    in large digits. Fewer than eight volunteers: four, cards 8 … 1, count
    0 to 5, then 9. Nothing has to be bought.

    **Skip list, in this order:** slide 19 (habits, 1 min);
    slide 51 (a quick check); slides 64–65
    (record 328's −999.0).

    **The machine check** must start by minute 107 (slide 57). A minute added
    before it is taken out before it; the first cut on hand is slide 51.

    **The demos** (slides 7, 8, 9, 24, 29, 35, 37, 39, 47, 50, 62, 67): each note's **Do:**
    line gives the presses and the numbers they show. Slide 35 offers
    `Vilnius`, `Šiauliai` and `°C` as buttons, slide 37 the change `204 →
    205`; both also take typed text. While the text field has the keyboard
    the arrow keys do not turn the slides: Enter or Esc gives it back. On
    slide 67 the numbers under the slider are presses too. Every demo shows the same state in the presenter's window
    and on the screen, and "reset" gives the opening state back.

    **A Business School block** takes "Reading a file by its rule" (slides
    40–59) with slides 13–14 (it needs only "tenths"), and of "The parts of a
    result" slides 61–63; slides 66–68 and 70 need "Reading a file by its rule".
    The physics-specific slides are 4–12 (CERN), 61–62 and 64–65 (record
    328) and 69 (ATLAS and CMS); the dates on slide 18 differ between the
    two.

    **Before the lecture:** run the student's prompt on the room's own chat
    tools (the recorded runs used no chat
    product, and another tool may answer otherwise) and replace
    the machine's row of slide 57 if the answer differs;
    check that NOAA's file still has the SHA-256 above (the data script
    `figures/src/data2027/p1_01_information_and_data.py` stops if not).

## Check yourself

1. 1024: ten doublings, 2<sup>10</sup>.
2. NOAA's readme, which gives `TMAX` in tenths of °C.
3. 24.7 °C: 6428 ÷ 26 ÷ 10.
4. The bytes are right and were read by another table than the one that
   wrote them.
5. The number of days it used, and its code.
6. Practice in what the project is graded on. Seminars are not graded
   and attendance is not marked; the four aims are learned by doing them.

## Paired seminar

[Seminar 1 · Data](../seminars/seminar_01.md): VS Code and its Hex Editor;
the lecture's file opened by line and by byte, and its question asked of
an LLM live; one line in two encodings; a table of the State Data Agency
described in a README; then a problem: does NOAA's record give the State
Data Agency's mean July for Vilnius?
