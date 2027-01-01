# 1: Information and Data

The lecture has two parts. The first is a seminar about CERN for a general
audience, made of films, 3D scenes, interactive figures and one number per
slide. Its line: thousands of people at CERN rely on one result because of
how the work is done: the tools can be exchanged, programs do the routine
steps, others can repeat the analysis, and the files are kept and
described. These four practices are the aims of this course, and each part
of CERN in the seminar shows one of them:

| Practice (an aim of the course) | Where the seminar shows it | Slides |
|--|--|--|
| Tool-agnosticism | the magnets of three companies; one mass from two detectors; a browser for any computer | 8, 13, 20 |
| Automation | the choice of crossings at LHCb; the tasks of the Grid | 15, 19 |
| Efficient work with data and files | one exabyte on tape; the files of LHCb's open data | 18, 21 |
| Reproducibility | the peaks of 2019, drawn again from published counts; the peak of 2015, measured again | 22, 24 |

The second part starts the course: its four aims, its plan and its one
graded project; then one file, NOAA's daily record of the Vilnius weather
station since 1881, whose mean daily maximum in July 2025 is 24.7 °C from
26 of 31 days, made step by step with the file's rule (the unit, the mark
for "unknown"); then what the file is made of: bits, bytes, characters,
6 119 696 bytes in all; and what has to stand beside the number 24.7 °C.
The quality flags, the check of a machine's answer and the rest of the
parts of a result are among For the Curious, off the main path.

The slides are schematic: films, figures, demos, a formula with its
numbers, one number on its own. The section **Lecture notes** below says
in full sentences what the slides leave to the spoken word.

**Uses:** nothing.
**Used later in:** [Inside a Computer](lecture_2.md) (a
value as bits); [The Command Line](lecture_3.md) (the checksum, derived, and
the remainder); [Python and Environments](lecture_4.md) (the mean as a loop);
[Data Visualisation](lecture_6.md) (the same record, every daily maximum);
[Describing Data and Probability](lecture_7.md) (the mean as a symbol);
[Uncertainty of a Measurement](lecture_8.md) (the ±); [Fitting by Gradient
Descent](lecture_9.md) (the same record, its yearly means); Reproducible
Workflows and Tests (provenance, licences); [Algorithms and Data
Structures](lecture_12.md) (2<sup>k</sup>, read backwards as halvings); [From
a Laptop to the Grid](lecture_13.md) (what a detector keeps of its crossings,
the Grid); Machine Learning (how a language model works; record 328).

## What the lecture covers

1. **The opening** (slides 1–4): the cover; a film from the Faculty of
   Physics out to the galaxy; a film from a person down to the quarks of a
   proton; the radius of a proton, 0.84 fm.
2. **CERN and the LHC** (slides 5–9): CERN's 12 639 users; a proton from
   a hydrogen bottle to the LHC, one machine a click, each with its speed as
   a share of c; a film into the LHC, its ring of 27 km; the 1 232 dipole
   magnets; 30 000 000 crossings a second in LHCb.
3. **The detectors** (slides 10–13): one crossing slowed down (film); LHCb,
   21 m long; the layers of a detector and the particles each records
   (demo); the Higgs boson's mass from ATLAS and from CMS (film).
4. **The data** (slides 14–21): 5 TB a second read out of LHCb; what LHCb
   keeps of 30 million crossings (demo); 10 GB a second written to storage;
   the CERN Data Centre (film); one exabyte stored; the Grid, 2 million
   tasks a day; the first website and the browser for any computer; the
   files of LHCb's open data.
5. **What the data showed** (slides 22–24): the pentaquark peaks of 2019
   (film), 7.3 σ; a pentaquark, five quarks; the peak of 2015, seen as two.
6. **CERN's tools elsewhere, and who does the work** (slides 25–29): a
   capacitive touchscreen, 1972; ion beams against cancer, 10 000 patients;
   the first PET image at CERN, 1977; the LHCb collaboration, 1 891 members;
   LHCb Vilnius, a member since 2024.
7. **The course and its project** (slides 30–36): the four practices in the
   student's own project; the course plan; the grade, one project judged on
   the four aims; what is handed in; the course's rule for LLMs; what to
   bring to the seminar.
8. **The file and the number** (slides 37–44): CERN's exabyte beside one file
   of 6.1 MB; the Vilnius station's daily record; one row of it; its mean
   daily maximum in July 2025, 24.7 °C from 26 of 31 days; the blank field;
   the mean step by step; the mean with each step left out (demo).
9. **Information in bits** (slides 45–57): a switch, the patterns of one,
   two and three bulbs; each added bit doubles the patterns, up to the bits
   that number 31 days and 51 041 rows (demo); a new binary place after the
   last pattern; a byte; eight volunteers as one byte (with the room);
   ASCII, with its numbers in hexadecimal; two bytes of the file read by
   hand; one line of the file byte by byte, with its checksum (demo);
   Mariner 4, coloured by hand, and its numbers coloured by the 1965 key and
   by a wrong one (demo); the size of the file in bytes.
10. **What goes with the number** (slide 58), **Recap** (59), **For the
    Curious** (60–116), **Check Yourself** (117–123), Glossary.

For the Curious holds, off the main path: bits and characters (61–67),
reading the file by its rule (68–76), language models (77–79), the
machine check (80–83), the parts of a result (84–92), seven second
examples (93–99), five slides of the CERN part (100–104), ten films to
let run (105–114), the Vilnius record's data card (115) and the credits
of the CERN part (116).

The CERN part shows seven films (slides 2, 3, 7, 10, 13, 17, 22)
and five photographs (5, 20, 25–27). Six **demo** slides of the main
path (12, 15, 44, 48, 54, 56) and five among For the Curious (62, 66,
74, 85, 90) are worked by the lecturer; the room says each number before
the press. One **Quick Check** slide of the main path (53) and three among
For the Curious (63, 75, 88) state a task; the answer appears on a
click.

## Mathematics used for the first time

Each notion enters as a picture, a sentence, its symbols one at a time, a
number from the file pushed through, and a check.

| Notion | Slides | The number |
|--|--|--|
| a power of two, 2<sup>k</sup> | 47, 48; 61, 62 (For the Curious) | 2<sup>8</sup> = 256; 16 bits: 65 536 |
| a place value, from the count of patterns | 49–51; 62 (For the Curious) | 8 = `1000`; 31 = 16 + 8 + 4 + 2 + 1 = `11111` |
| the bits needed to number things | 48; 63 (For the Curious) | 31 days: 5 bits; 51 041 rows: 16 bits; 366 days: 9 bits |
| a checksum (named, not derived) | 54 | 124 bytes add to 5847, hex 16 D7; last byte D7 = 215 |
| a mean, in words | 41, 43, 44; 71, 72 (For the Curious) | 6428 ÷ 26 ÷ 10 ≈ 24.7 °C |
| the fraction bar, ≈; a share | 43; 70, 75 (For the Curious) | 26 ÷ 31 ≈ 0.84 |
| the range the blank days allow | 58; 89, 90 (For the Curious) | 23.5 to 25.3 °C |

## Lecture notes

### The opening (slides 1–4)

The cover is an aerial picture of the Faculty of Physics of Vilnius
University (Google Earth). The lecture asks how people come to rely on one
measurement. Thousands of people at CERN rely on one result because of how the work is done: the tools can be exchanged, programs do
the routine steps, others can repeat the analysis, and the files are kept
and described. These four practices are the aims of this course, and each
part of CERN in the seminar shows one of them. After the seminar come the
course itself and one file of a weather station.

The film of slide 2, 4 min 42 s long, moves out in
steps, each a larger length: the building, Saulėtekis, Vilnius, the Earth,
the Sun among its neighbours, then the whole galaxy, the Milky Way, about
100 000 light-years across; then black (Earth imagery: Google Earth).

Slide 3 goes the other way, in CERN's animation "Voyage into the world of
atoms" (2018, Daniel Dominguez, OPEN-VIDEO-2018-007-003, the version without
labels): a person, skin, a carbon atom, its nucleus, one proton and its
quarks. An atom is about 0.1 nm across; its nucleus is 10 000 to 100 000 times
smaller. Slide 4 gives the size at the end of that film: the radius of a
proton, 0.84 fm, a femtometre being 10⁻¹⁵ m: about 60 000 times smaller than
an atom, whose radius is about 0.05 nm. In an atom enlarged to the length of a
football pitch (105 m) the proton is 105 m ÷ 60 000 ≈ 1.8 mm across. No microscope reaches this
length, so nobody can check the number by eye: people rely on it because of
how it was measured. Before 2010 the measurements gave 0.88 fm (0.8768 ±
0.0069 fm, from the light of hydrogen). In 2010 another method, muonic
hydrogen at the Paul Scherrer Institute, gave 0.8418 ± 0.0007 fm, 4% less
(R. Pohl et al., Nature 466 (2010) 213). ±, read "plus or minus", says how far off a number could
typically be. The two lie 0.035 fm apart, five
times the 0.007 fm typical for their two uncertainties, so the proton was
measured again, by several methods; most of those measurements gave about 0.84 fm, and
the value recommended today is 0.84075 ± 0.00064 fm (CODATA 2022,
<https://physics.nist.gov/cgi-bin/cuu/Value?rp>). None of these numbers is
CERN's. To study what is this small, people build accelerators and detectors;
the laboratory with the largest accelerator is CERN.

### CERN and the LHC (slides 5–9)

**CERN** is a laboratory on the border of Switzerland and France, near
Geneva, founded in 1954, with 25 member states today; Lithuania has been an
associate member since January 2018. On 31 December 2025 it had 12 639
users, scientists who work with its machines and its data, 34 of them
Lithuanian (CERN Personnel Statistics 2025). Many of them never meet, and
they use one another's numbers; how they can do that is the question of the
seminar. On the aerial photograph of slide 5 (M. Brice/CERN, CC BY-SA 4.0)
the yellow line is the LHC, under the ground.

**The accelerator chain** (slide 6). Energy is given in electronvolts (eV):
the energy one electron gains across 1 volt; c is the speed of light. A proton
reaches the LHC through five machines, drawn in light one a click (a
schematic: the rings are not to scale). The slide opens at the source, fed
from a bottle of hydrogen: 45 keV, 0.979% of c. Each click adds one machine
with its beam and the speed at which a proton leaves it: Linac4, 160 MeV, 52%
of c; the Proton Synchrotron Booster (PSB), 2 GeV, 94.8%; the Proton
Synchrotron (PS), 26 GeV/c, 99.935%; the Super Proton Synchrotron (SPS), 450
GeV/c, 99.99978%. In the LHC, at 6.8 TeV, it is 99.999 999 05%, 2.85 m/s
slower than light. The PS's and the SPS's figures are momenta, as CERN gives
them. From the PS to the LHC the energy grows about 260 times and the speed by
less than 0.07%: no energy brings a proton to c. Linac4 accelerates H⁻ ions, a
proton with two electrons; a foil at the entrance of the PSB strips the
electrons. Run 3 ran at 6.8 TeV a beam; its last beam was on 27 June 2026, and
the LHC stopped then for its upgrade.

**The ring.** The film of slide 7 goes from CERN seen from above into the
tunnel, to one magnet cut open to its two beam pipes, and into one pipe,
pumped out to a vacuum as empty as near the Moon (CERN-FOOTAGE-2022-013-001
and CERN-VIDEO-2019-050-008). The ring is 27 km long, more than five hours on
foot, and about 100 m under the ground. Slide 8 draws it as grains of light,
with two beams, one each way, bent by 1 232 dipole magnets. Three companies,
in France, Italy and Germany, built them to one design, and the field of their
coils was measured; the measurements came out so alike that magnets of
different makers can stand side by side in the ring (L. Rossi, "The longest
journey: the LHC dipoles arrive on time", CERN Courier, 4 October 2006). This
is the first practice: a tool can be exchanged for another, and the result
stays the same. The magnets work at −271.3 °C, 1.9 degrees above absolute
zero; the space between galaxies is at −270.4 °C. In 2027 the ring is warm and
open for its upgrade: the last beam was on 27 June 2026, and the numbers below
are those of the run of 2022 to 2026.

**The crossings.** A beam came in bunches of protons, about 2 500 in each
beam, and each bunch went round the ring 11 245 times a second. Where the
two beams met in LHCb there were 30 million crossings a second (slide 9,
which plays one crossing recorded by LHCb, record 28040 of CERN's open
data: two bunches run in, and the measured tracks fly out): 11 245 turns a
second with about 2 500 bunches give about 28 million, and LHCb's papers
give the rate as 30 million. In one crossing there were about five
collisions, and each made tens of new particles. Nobody can look at each
crossing; programs do it (slide 15). A detector stands round each of the
four meeting points.

### The detectors (slides 10–13)

Slide 10 draws LHCb, one of the four detectors, about 100 m under the ground,
as grains of light from its own geometry: a bunch comes in from the left. In
reality the new particles cross the whole detector in about 70 billionths of a
second (21 m at nearly the speed of light); in the film it takes seconds. They
fly to the right through the layers and light what they pass; the ring above
the detector stands for the LHC. Slide 11 stops on it: LHCb is 21 m long, 10 m
high and weighs 5 600 tonnes, in a cavern 100 m down; the collision happens at
the left end, and the person at the right shows the scale. The drawing is made
from LHCb's geometry description of Run 3.

**Which layers record each particle** (slide 12, demo). From the inside out, a
detector has a tracker, two calorimeters (the electromagnetic, ECAL, and the
hadron calorimeter, HCAL), a magnet and the muon chambers. The room says which
layers light up before each "show". An electron leaves a signal in the tracker
and the ECAL; a photon in the ECAL only, with no track; a muon in the tracker
and the muon chambers, through everything; a charged hadron in the tracker and
the HCAL; a neutral hadron in the HCAL only; a neutrino in nothing. A ring and
a thin outline in the demo mean a little energy left on the way through: the
muon in both calorimeters, the hadrons in the ECAL. The detector records
signals in its layers, and the particle is named from several layers together,
not from one; a neutrino is found from what the other particles do not
balance. The demo's detector is a general one laid out like CMS, with the
magnet outside the calorimeters; LHCb has the same kinds of layers, in a line
and in another order.

**One mass from two detectors** (slide 13). The film (ATLAS-VIDEO-2021-001-001)
shows another of the four, ATLAS: 46 m long, 25 m high, the largest. CMS,
on the other side of the ring, is built to another design and studies the
same kind of collisions. In July 2012 each of them gave the mass of a new
particle, the Higgs boson: 126.0 GeV from ATLAS and 125.3 GeV from CMS (a
GeV is a billion eV). Two detectors, two teams, two sets of programs, and
each number could be off by about 0.6 GeV: 0.57 for ATLAS, √(0.4² + 0.4²),
and 0.64 for CMS, √(0.4² + 0.5²). Two such numbers typically
lie √(0.32 + 0.41) ≈ 0.85 GeV apart by chance alone, 0.32 and 0.41 being the two
uncertainties squared. These are 0.7 GeV
apart, 0.7 ÷ 0.85 ≈ 0.8 of that, so they do not disagree, unlike the two proton radii of slide 4, 0.035 ÷ 0.007 = 5 (Phys. Lett. B 716 (2012) 1 and 30; slide 91 draws them side by side, with
their uncertainties). The detector, the team and the analysis were
exchanged, and the answer stayed.

### The data (slides 14–21)

**Read out, kept, written.** LHCb read out every crossing: 5 terabytes a
second, about 170 kB for each of 30 million crossings (slide 14; a byte is on
slide 50; the LHCb Upgrade I paper, arXiv:2305.10515, and arXiv:2412.05041).
It would fill five laptop disks of 1 TB every second: 30 million × 170 000 bytes ≈ 5 × 10¹²
bytes. Nobody can store that,
so a program looked at each crossing and threw most of them away at once. The
demo of slide 15 shows how much is kept, on a scale where each step up is ten
times the one below (MHz: a million a second). It opens on LHCb: 30 MHz of
crossings, 5 TB a second read out; the first level, software on graphics cards
(HLT1), keeps 1 crossing in 30: 1 MHz, 167 GB a second, which fills a 1 TB
disk in 6 s. These wait on a disk buffer of about 30 PB, and a second program
makes the final choice hours to days later. A dropped crossing is gone, so the
rule is written and tested before the data come. This is automation: a program
makes the same choice, by the same rule, for every crossing. Dragged to 1 in
10 000, the rate is 3 kHz and the disk lasts 33 min. ATLAS: 40 MHz × 3.0 MB =
120 TB a second, of which 100 kHz go on and about 6 GB a second are stored.
The 3.0 MB is the size of an ATLAS crossing before compression, and the 120 TB
a second is a product, 40 million crossings times 3.0 MB: only 100 000
crossings a second are read out in full (ATLAS Collaboration, JINST 19 (2024)
P06029, Fig. 1). The 40 million is every 25 ns slot; at LHCb about 30 million
of them a second hold two colliding bunches. CMS: 64 TB a second. What LHCb
kept in the end was written as bytes, about 10 GB a second (slide 16): of 30
million crossings a second about one million passed the first selection, and
the 10 GB a second are one part in 500 of what was read out: 5000 GB ÷ 500.

**Stored.** The film of slide 17 (CERN) flies a drone between the racks of the
CERN Data Centre, from outside and back, where the data go first: disks for
what is being worked on, tape for what is kept. An exabyte (EB) is 10¹⁸ bytes,
a million disks of 1 TB; in December 2025 the stored data of the LHC
experiments passed one exabyte, on about 60 000 tapes (slide 18; home.cern,
"CERN hits one exabyte of stored experimental data", 17 December 2025). At
LHCb's 10 GB a second it takes about three years without a stop to write as
much. When a file goes to tape, a number computed from all its bytes, its
checksum (slide 54), is computed again and compared, so that a damaged copy is
noticed (the CERN Tape Archive's report on Run 3). The files are kept so that
a result can be looked at again years later: the practice of working with data
and files.

**Shared.** No single centre analyses this. The Worldwide LHC Computing
Grid joins about 170 sites in 42 countries, about 1.4 million cores, and
runs over 2 million tasks a day, about 23 a second (slide 19;
<https://home.cern/science/computing/grid>). Programs choose the site,
start the task and check how it ended: automation again. A physicist in
Vilnius sends a program to the data and does not choose where it runs.

**The web** (slide 20) was made for scientists in many institutes who had
different computers and had to share information. It was proposed at CERN in
1989, with the first browser, server and site running by Christmas 1990 on
the computer in the photograph, a NeXT (Patrice Loïez/CERN, CC BY-SA 4.0),
whose sticker reads "This machine is a server. DO NOT POWER IT DOWN!!".
That browser needed a NeXT; in 1991 a simpler one followed that could run
on any computer, so the tool no longer depended on one machine. The
internet is older; the web is what CERN added to it (home.cern, "The birth
of the web" and "A short history of the web").

**Open.** The data do not stay inside CERN: LHCb has released the data of its
first run, about 800 TB, on opendata.cern.ch, for anyone. To prepare them,
each of more than 100 000 files was found, checked for damage, copied and
described (slide 21; interview with the lecturer, Vilnius University Library,
5 March 2026,
<https://biblioteka.vu.lt/apie/naujienos/2720-budami-atviri-bendradarbiavimui-mes-tik-islosime-interviu-su-dr-mindaugu-sarpiu>).
Each data set has a DOI, a lasting address, so that others can find it and
repeat an analysis; the portal as a whole holds more than 5 PB. The LHCb decay
candidates used in this course's later lectures come from that portal.

### What the data showed (slides 22–24)

In the film of slide 22, decay candidates land
one by one in a histogram of the mass of a J/ψ and a proton: 27 292 candidates
between 4250 and 4600 MeV, the part of LHCb's 246 000 decays of the Λb with
a K⁻p mass above 1.9 GeV. Three narrow peaks stand above the smooth part; the
first, at 4312 MeV, stands out by 7.3 standard deviations (7.3 σ) (LHCb,
Phys. Rev. Lett. 122 (2019) 222001; the bins from HEPData ins1728691). σ,
a standard deviation, measures how hard it is for the random up-and-down of
the counts to make such a peak by itself; the 7.3 comes from LHCb's own
analysis of the whole peak, not from the drawing; physicists ask for 5 before they speak of a discovery. The film is the
lecturer's drawing, made from the counts LHCb published beside its paper,
bin by bin (<https://www.hepdata.net/record/ins1728691>, table 2), so
anyone can draw the peaks again. This is reproducibility: another person,
with the same files and the same method, gets the same counts and the same
peaks. The 800 TB of
slide 21 are of 2011 and 2012; the 2019 paper also used data of 2015 to
2018.

Each peak is read as a state of five quarks, a pentaquark: four quarks and
an antiquark; a proton has three. The quark model of 1964 allowed such
states, and LHCb reported the first in 2015. Slide 23 is a drawing of the
idea; how tightly the five are bound is still argued.

**The peak of 2015, measured again** (slide 24). In 2019 LHCb repeated its
own analysis with nine times more decays, those of 2015 among them. Where
it had reported one narrow peak, at 4450 MeV, there are two, at 4440 and
4457 MeV, preferred over one by 5.4 σ, and the peak at 4312 MeV is new
(LHCb, Phys. Rev. Lett. 115 (2015) 072001 and 122 (2019) 222001). The first
data had been kept, so they could be analysed again together with the new
ones. A result is relied on when it is repeated, also by those who found
it. The picture is drawn from the
same published counts as the film of slide 22.

### CERN's tools elsewhere, and who does the work (slides 25–29)

Three of CERN's tools are used outside physics. **A touchscreen** (slide 25):
the control room of the SPS needed more buttons than its desks could hold;
Bent Stumpe proposed a screen of programmable buttons in 1972, and it worked
in the consoles by 1976. Earlier touchscreens existed; this is an early
capacitive one (CERN Courier; CERN Knowledge Transfer; photo Sophia Elizabeth
Bennett/CERN, CC BY 4.0). **Ion beams against cancer** (slide 26), made by a
source, a linac and a synchrotron as on slide 6: Europe's four ion-therapy
centres, CNAO (Pavia), MedAustron (Wiener Neustadt), HIT (Heidelberg) and MIT
(Marburg), had treated more than 10 000 patients by 2020; two of them, CNAO
and MedAustron, whose accelerator is in the photograph, are built on CERN's
PIMMS design study (CERN Courier, "CERN takes next step for hadron therapy",
15 December 2020). A beam of ions stops inside the tumour and spares what lies
behind it (photo CERN-HOMEWEB-PHO-2021-020-1). **PET** (slide 27) records
photons, as the ECAL of slide 12 does, and a program finds where they came
from. It was invented elsewhere; CERN's detectors and reconstruction programs
went into it. The first PET image at CERN, of a mouse, was made in 1977; the
photograph shows a hospital scanner of today. The same detector ideas now
count radiation on spacecraft, in the Timepix chip of 2006 (photo of a PET-CT
scanner: Romainbehar, CC0).

**The people.** On the globe of slide 28 the institutes of the LHCb
collaboration light up from CERN outward: 1 891 members from 112
institutes in 28 countries in September 2026 (T. Gershon, "Report on
LHCb", 353rd meeting of CERN's Scientific Policy Committee, 22 September
2026; institutes from the CERN Greybook). The last light to come on is
Vilnius, after all the others.

Not every member reads every paper. The working group on the topic checks an
analysis first. Then a review committee, members who did not do it, goes
through it. Then the draft goes to the whole collaboration for comments, two
weeks and later one week more, with a few institutes asked to read it, and
only then to a journal (LHCb Editorial Board, "LHCb Publication Procedure", 21
September 2011,
<https://lhcb.web.cern.ch/lhcb_page/collaboration/organization/editorial_board/PublicationProcedureNovember2011.pdf>,
and its chart for papers, 29 August 2018,
<https://lhcb.web.cern.ch/lhcb_page/collaboration/organization/editorial_board/lhcbpub.pdf>).

Vilnius University was accepted by the LHCb Collaboration Board on 2 September
2024 as an associate member institute (slide 29; Vilnius University Faculty of
Physics news, September 2024; LHCb report to the Resources Review Board, 29
April 2025). The data, the programs and the methods of this course are the
ones that group works with, and so are the four practices. The credits of the
films, pictures and music of the CERN part are on slide 116.

### The course and its project (slides 30–36)

The course is graded on four aims, the four practices of the seminar; slide
31 says what each means in the student's own project.

| Aim | In your project | At CERN |
|--|--|--|
| Tool-agnosticism | another program gives the same number | ROOT is CERN's own file format and program; Uproot reads ROOT files in Python without it (<https://github.com/scikit-hep/uproot5>: "Uproot does not depend on C++ ROOT.") |
| Reproducibility | another student gets it from your files | the peaks of slide 22, drawn again from the published counts |
| Automation | a program makes it, not a hand | the choice of crossings on slide 15; the tasks of the Grid, slide 19 |
| Efficient work with data and files | the raw file stays as it came, with its source and licence, and nothing made from it is mixed in | EOS, the disk store in the data centre of slide 17, held more than seven billion files in June 2022, almost one for each person on Earth (<https://eos-docs.web.cern.ch/diopside/introduction/>) |

CERN works towards these practices; not every published result can be run
again by anyone today.

Fourteen lectures, each followed by its seminar, then the project
presentations (slide 32). The Faculty of Physics gives one lecture and its
seminar a week, the Business School several a day, in blocks. A seminar takes
about two hours, all of it in class: there is no homework, and no session
needs a file from an earlier one. The whole grade is one individual project,
on a question and data of the student's choice, developed through the course
in a GitHub repository (slide 33). Handed in (slide 34): the repository with
the code and the data (or a link to them); a one-page report in English in the
repository; a short video (10–30 s) of the project linked from it; a
presentation in class at the end of the course, on a day announced in class.
The report, the video and the presentation all describe the one repository;
the repository, report and video are due on the day of the presentation, and
nothing is due outside class before it. A first idea can be talked through at
an early seminar. The project is graded on the four aims of the course, as far
as the lectures given have taken them:

| Aim | What it means for 24.7 °C |
|--|--|
| Tool-agnosticism | the file is plain text that any program reads; the method is written so that another tool gives the same number |
| Reproducibility | another person, with the file's address, its date and the method, gets 24.7 again |
| Automation | one command makes the number from the raw file; nothing is typed by hand |
| Efficient work with data and files | the raw file is kept as it came, with its source and licence, and nothing made from it is mixed in |

There is no homework and no test. The seminars are not graded and
attendance is not marked, but the project's steps are done in them.

**LLMs** (large language models) are allowed (slide 35). The author must
understand the code and explain it: the author answers for every number,
and a result its author cannot explain does not count. Each result an LLM
helped make goes into the project's file `AI_USE.md`, with how it was
checked: the number expected beforehand, and the check made afterwards
(the rules in full are under For the Curious, slide 83, below). Personal
data, grades and keys stay out of a chat. Stuck for 15 minutes: ask the
lecturer, a neighbour, the documentation or an AI assistant, as long as
you understand what comes back; a five-minute question in class saves an
evening at home.

**For the seminar** (slide 36) bring a charged laptop (Windows, macOS or
Linux) on which programs may be installed (on a university or work laptop,
check this before the day). Nothing is installed beforehand and no
programming experience is assumed: the seminar installs VS Code and its
Hex Editor, Seminar 3 Git, Seminar 4 Miniforge, and Seminar 5 makes a
GitHub account. Habits that help: come to the seminars, do each step
yourself, add to the project every week; avoid catching up at the end and
taking "it ran once" for proof that it runs again.

### The file and the number (slides 37–44)

The rest of the lecture starts from one file that fits on any laptop, 6.1 MB: CERN's
exabyte (slide 18) is 163 billion files of this size, 10¹⁸ ÷ 6 119 696
(slide 38). The questions asked of one are the same: what was recorded, what
was left out, by which rule it is read. So are the four practices.

NOAA's National Centers for Environmental Information keep, in the Global
Historical Climatology Network (GHCN-Daily), one file per station. The Vilnius
station, `LH000026730` (54.6331° N, 25.1° E, 156 m), has 51 041 rows, one per
day from 1 January 1881 to 24 August 2025, in 16 columns: `STATION`, `DATE`,
`LATITUDE`, `LONGITUDE`, `ELEVATION`, `NAME`, then five values (`PRCP`
precipitation, `SNWD` snow depth, `TMAX`, `TMIN`, `TAVG`), each followed by
its `…_ATTRIBUTES`. The file is 6 119 696 bytes of plain ASCII. Its address:
<https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv>.
NOAA rewrites the file; the numbers here are from the copy of 17 December 2026
(SHA-256 `961626c0…6472fe8071`). This record comes back twice in the course:
all its daily maxima as one picture, and its yearly means with a line through
them. Slide 39 shows the number of rows; the file's card is slide 115.

The calendar has 52 831 days in that span; 1790 have no row: 884 from 1915
to 1917, 378 in 1883 and 1884, 300 in 1941 and 1944, the rest in 1890,
1892, 1920, 2021 and 2024.

**One row** (slide 40). **CSV** (comma-separated values) is a text file
with one row per line and the fields of a row separated by commas; a
comma inside quotation marks belongs to the field. A **column** is the same
field of every row, named on line 1 of the file. Line 12 191 of the file,
123 characters, is 31 July 1915: the station's id, the date, the place,
its height, its name, then the values, each followed by its flags. Its
`TMAX` field, `"  204"`, is that day's maximum temperature. Its **unit** is
a tenth of a degree: 20.4 °C, by a rule NOAA writes down elsewhere, not in
the row.

**The opening number** (slide 41): in July 2025 `TMAX` is filled on 26 of the
31 days; the 26 values add to 6428 tenths of a degree, so the mean daily
maximum, the values added and divided by how many there are, is 6428 ÷ 26 ÷ 10
≈ 24.7 °C. The five other days of July 2025 have an empty `TMAX` field: an
empty field is this file's **mark** for "not measured". Slide 41 asks the room
what must be known so that two people get the same number from one file; two
answers go on the board under three words, which file, what is missing, which
rule; slides 42, 54 and 57 come back to them and slide 58 closes them. CERN's
data centre keeps every file with its size in bytes and a checksum, a number
computed from its bytes that shows whether a copy is the same file. Of a data
file we ask one more thing: what is missing from it. For this one: 6 119 696
bytes, as text; 5 days of July 2025 missing; no checksum given. The missing
days come first, then the bytes the file is made of.

**The mark** (slide 42). This file writes "unknown" as an empty field. In
July 2025 `TMAX` is empty on 3, 9, 10, 14 and 30 July. NOAA's fixed-width
form of the same record writes `-9999` (slide 95); other files write `NA`
or `-999`. Every file has a mark, and it is the first thing to look for.

**The mean, step by step** (slide 43). Add the 26 values, divide by how
many there are, then by 10 for °C: 6428 ÷ 26 ≈ 247.2; ÷ 10 ≈ 24.7 °C. ≈ is
read "is about", and a number over another with a bar between them is the
first divided by the second. The file states neither
the 26 nor the 10: the 26 comes from its mark for a day not measured, the 10
from the unit in NOAA's rule. Used or not, they give four numbers (the demo of slide 44,
and the table of slide 72):

| Divided by 10 | Blank days | Mean |
|--|--|--|
| yes | left out | 24.7 °C |
| yes | counted as 0 | 20.7 °C |
| no | left out | 247.2 |
| no | counted as 0 | 207.4 |

Nothing in the file says which of the four is right.

### Information in bits, and the recap (slides 45–59)

A bit (a binary digit) is one switch: 0 or 1, off written 0 and on written
1. It can hold the answer to one yes-or-no question: that much information
is one bit. Every file and every number in a computer is rows of such switches. One
bulb has 2 patterns, two have 4, three 8: each added bit keeps every old
pattern once with the new bit off and once with it on, so the count
doubles.

To give each of N things its own pattern, double until the count is
reached; the number of doublings is the number of bits. The demo of slide
48 starts at 3 bits, 2 × 2 × 2 = 8 patterns: 31 days need 5 bits (16 is too
few, 32 enough, 1 pattern unused); the 51 041 rows of the file need 16
bits (32 768 too few, 65 536 enough), and leave 14 495 patterns unused.

The same count, as questions: one person thinks of a day of July, and the
room asks yes-or-no questions that halve the days left. After the first at
most 16 are left, then 8, 4, 2, 1. Five answers pick one day out of 31, so
that choice holds at most 5 bits of information.

**From patterns to numbers** (slide 49). Count, and give each pattern the
next number. In decimal one place writes ten numbers, 0 to 9; then the
digits have run out, and 10 is written with a second place, worth ten. Two
places write a hundred numbers, 0 to 99; the third is worth a hundred.
With bulbs the same happens sooner: one bulb writes 0 and 1, so 2 needs a
second bulb (`10`), worth 2; two bulbs write 0 to 3, so 4 needs a third
(`100`), worth 4; three write 0 to 7, so 8 needs a fourth (`1000`), worth
8. A new place is worth the number of patterns of the places to its right:
k bulbs have written the 2<sup>k</sup> numbers 0 to 2<sup>k</sup> − 1, and
the next number is 2<sup>k</sup> (the power is written out on slide 61).

A byte (slide 50) is 8 bits, with the place values 128, 64, 32, 16, 8, 4,
2, 1: 256 patterns, the numbers 0 to 255. `00000101` is 4 + 1 = 5 and
`01000001` is 64 + 1 = 65. The other way round, take the largest place
that fits and go on with the rest; a place in the sum gets a 1, every other
place a 0. The 26 days of July 2025 with a maximum: 26 = 2 × 10 + 6 × 1 by
tens. By twos, 26 − 16 = 10, 10 − 8 = 2, 2 − 2 = 0, so 26 = 16 + 8 + 2,
and with every place written 0 × 128 + 0 × 64 + 0 × 32 + 1 × 16 + 1 × 8 +
0 × 4 + 1 × 2 + 0 × 1: `00011010`. A file's size is counted in bytes; the
16 bits that number the file's 51 041 rows are two bytes.

On slide 51 eight volunteers stand in a row, each with a card, 128 to 1 from
the room's left; an arm up is 1. They show 0 to 5, then work out 31,
the days of July, `00011111`; then they show 65, `01000001`, as in the slide's
table, and it goes on the board; with every arm up the row shows 255. When every
arm of the 65 changes, the row shows 255 − 65 = 190.
**Characters** (slide 52). ASCII (1963) is a table of 128 characters, the
numbers 0 to 127 in 7 bits: space 32, `"` 34, `,` 44, `0` 48, `2` 50, `4` 52,
`A` 65, `H` 72, `L` 76: nine of the characters of one row of the Vilnius file.
The character `2` is the number 50, not 2. The table's row "Hex" writes the
same numbers in hexadecimal, with sixteen digits, 0 to 9 and A to F: four bits
are one digit, so a byte is always two hex digits, as every view of a file's
bytes shows it; `0100 0001` is `41`, 4 × 16 + 1 = 65. The Quick Check of slide
53 reads bytes 2 and 3 of the row, `4C 48`: `L` (76) and `H` (72), the start
of `LH000026730`; byte 1 is `22`, the quotation mark the row starts with.

**A line byte by byte** (slide 54). Line 12 191 of the file, 31 July 1915,
has 123 characters and the line end `0A`: 124 bytes. Its `TMAX` field,
`"  204"`, is the bytes `22 20 20 32 30 34 22`. That `204` means 20.4 °C
is not in the file. A checksum is one number computed from all the bytes:
here the 124 bytes are added, the line end too (it is a byte of the file
like any other), 5847, which is hex `16 D7` (22 × 256 = 5632, 5847 − 5632
= 215), and the last byte is kept, `D7` = 13 × 16 + 7 = 215. With `205`
for `204` the sum is 5848, hex `16 D8`, and the checksum 216: the damage
shows. With `240`, two digits exchanged, the sum is 5847 again and the
checksum 215: a sum does not depend on the order, so this damage does not
show. The checksums used for real files depend on the order too. A file is
bytes, plus a rule kept somewhere else.

**Mariner 4** flew past Mars on 14 and 15 July 1965 and took 21 pictures and
21 lines of a 22nd. Each picture came back as 200 × 200 = 40 000 numbers, 6
bits each (64 shades). The numbers arrived before a computer could draw them,
so Richard Grumm's team at JPL printed them on paper strips and coloured them
with pastels by a key from each number to a shade (slide 55, photo
NASA/JPL-Caltech/Dan Goods): NASA's scan of the key (PIA14033, figure 1) shows
six crayons for bands of 5 numbers, from 50–45, dark brown, to 25–20, yellow;
the higher the number, the darker. Anyone with the numbers and the key gets
the same picture; with the key reversed, the same numbers give a negative. The
camera's own numbers are kept by NASA's archive but not handed out, so the
demo of slide 56 reads its numbers from NASA's scan of the first picture
(PIA14032, "First TV Image of Mars"): the picture inside its frame cut into 25
× 25 = 625 cells, each cell's grey written from 0 to 63, dark high as on the
key. The demo opens on the 625 numbers with no key. The 1965 key, six crayons
of 9 numbers each, 0 to 9 left uncoloured, shows the bright edge of Mars and
dark space; the wrong key, the crayons reversed, shows the same numbers as a
negative; with the band width at 1 only 63 to 58 are coloured; "50 × 50" gives
2500 numbers of the same picture, the same key, a finer picture. Only the key
was changed. It is not in the numbers: in 1965 it was a sheet of paper beside
them. Sources: NASA's NSSDC pages of Mariner 4 and its television experiment;
Scientific American, "First View of Mars Was a Paint-by-Numbers"; Caltech
magazine, "A Planet Painted by Hand".

**The size of the file** (slide 57): `LH000026730.csv`, fetched 17
December 2026, is 6 119 696 bytes, about 6.1 MB, a megabyte being a
million bytes. The line of slide 54 has 124 bytes; 51 041 rows of that length
would be 51 041 × 124 = 6 329 084 bytes, about 6.3 million. The file is 3%
smaller: a row has 120 bytes on average, because many rows have more empty
fields than that one. The file is plain ASCII, no byte above `7F`, so each
character is one byte: 51 041 rows, the line of column names, and 51 042
line ends, each the byte `0A`. LHCb read out as many bytes in 1.2 millionths
of a second (6 119 696 ÷ 5 TB a second); this file took 145 years of daily
weather. That is the first of the three words of
slide 41, which file: its name, its date and its size. Whether a copy is the same file needs a
checksum; what is missing was read by the file's rule (slide 42).

**What goes with the number** (slide 58). A result is the number with two
things beside it: how far off it could be, and how it was made. Here: 24.7
°C; 23.5 to 25.3 °C, the range the blank days allow; `LH000026730.csv`
fetched 17 December 2026, `TMAX ÷ 10`, 26 of 31 days. The board's answers
from slide 41 go into the third card. With the third, another person gets
24.7 again; with the second, they know how far the five missing days could move it. The file has no
maximum for the five blank days. If none of them was colder than the coldest
measured day of the month, 17.0 °C, or warmer than the warmest, 28.2 °C, the
mean of all 31 days lies between (6428 + 5 × 170) ÷ 31 ÷ 10 ≈ 23.5 °C and
(6428 + 5 × 282) ÷ 31 ÷ 10 ≈ 25.3 °C; slides 89–90 take the two ends step by
step. It is an "if": a blank day may have been colder than 17.0 °C. The
range covers the blank days only; how well the thermometer measured is not in
the file.

The Recap (slide 59) lists, part by part, what the room can now do:
follow a crossing to a result that others can repeat; name the four aims and what is
handed in; read a CSV row and make a mean by its rule; count patterns by
doubling and read a byte; read bytes as ASCII and find the rule beside
them. It closes the question of slide 41: two people get the same 24.7
from this file only with its rule. `TMAX` is in tenths of a degree, the
five days of July 2025 with an empty field are left out, and it is this
file, 6 119 696 bytes, fetched 17 December 2026. The unit, and the
rule to leave the blanks out, are not in the bytes: they are kept beside the
file, as Mariner 4's key was. It also
comes back to the question of slide 1, how people come to rely on one
measurement: another tool gives it again, a program makes it, another person
gets it, and the files and their rule are kept. The next lecture: how
a machine holds a number such as 24.7 in its bits.

### For the curious (slides 60–116)

Derivations and second examples, for after the lecture; 0 minutes in the
lecture's plan.

#### Bits and characters (slides 61–67)

k bits have 2<sup>k</sup> patterns, read "two to the k": the small raised
number counts the twos that are multiplied, 2 × 2 × 2 = 2<sup>3</sup> = 8,
2<sup>8</sup> = 256, and 2<sup>0</sup> = 1: no switch, one pattern (slide
61). A leap year's 366 days need 9 bits: 2<sup>8</sup> = 256 is too few,
2<sup>9</sup> = 512 enough (slide 63). Slide 64 is the table of the
sixteen hex digits beside their four bits: `1100` is C, which is 12.

On slide 62 (`BitBulbs`) a lit bulb adds its place to the number: 4, 2 and
1 lit are 7; "+1" gives 8, `00001000`, three bulbs out and the next one on.
The 31 days of July are 16 + 8 + 4 + 2 + 1 = `00011111`, five bits; 31 + 1 =
32 puts all five bulbs out and the next one on: `00100000`. A new bulb comes
on each time all those to its right are on. 16 bits, two bytes, give 65 536
patterns, 32 bits 4 294 967 296: sixteen more doublings. The readout writes
2⁸ for eight twos multiplied, 2 × 2 × … × 2 = 256; 2¹⁶ is sixteen of them.

Unicode (slide 65) gives every character of every script a number, its
code point, written U+ and at least four hex digits (`A` is U+0041, Š U+0160, °
U+00B0); a character encoding is the table from characters to bytes.
UTF-8 writes the 128 ASCII characters as one byte, as ASCII does, and the
others as two to four bytes: Š is `C5 A0`, ° is `C2 B0`. In the demo of
slide 66, `Vilnius` is `56 69 6C 6E 69 75 73`, 7 characters and 7 bytes;
`Šiauliai` is `C5 A0 69 61 75 6C 69 61 69`, 8 characters and 9 bytes.
Windows-1257, the one-byte table for the Baltic languages, writes Š as
`D0`; read by Windows-1257, the UTF-8 bytes `C5 A0` are `Å` and a no-break
space, and `°C` (`C2 B0 43`) shows as `Ā°C` (slide 67). The bytes did not
change, the table did: the file is opened again with the right table. A
file does not say which table wrote it. NOAA's station list avoids the
question and loses the letters: its 133 041 lines hold no byte above `7F`,
and Šiauliai is `SIAULIAI` (line 41 641), beside `PANEVEZYS` and `VARENA`.

#### Reading the file by its rule (slides 68–76)

**One row, field by field** (slide 68). A column is the same field of every
row, named on line 1. Line 50 989, 2 July 2025, holds `"  273"` for `TMAX`,
`,,S` for its attributes, `"  126"` for `TMIN` and `"  208"` for `TAVG`;
`PRCP` and `SNWD` are empty. The unit is in NOAA's readme, section III
(version 3.35, <https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt>):
"TMAX = Maximum temperature (tenths of degrees C)" (slide 69). So 273 is 27.3
°C. Read as degrees, the month's values 170 to 282 would be above boiling; as
tenths they are 17.0 to 28.2 °C. Tenths let NOAA store whole numbers. The
readme's section III, written for another layout of the same record, also
gives the flag letters; the order of the three flags is in the PDF of the
file's own folder, section B
(<https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/doc/GHCND_documentation.pdf>):
measurement, quality, source. The wide layout of this CSV is named only by its
own first line.

A share (slide 70) is the part divided by the whole: 26 ÷ 31, written as
the fraction 26 over 31, the part on top and the whole underneath, is
about 0.84, 84%. ≈ is read "is about". A share always lies between 0 and
1; the share of days without a maximum is 5 ÷ 31 ≈ 0.16. 51 041 of 52 831
calendar days have a row: 0.97.

**The mean of four days** (slide 71). The first five days of the month, with
day 3 blank: 218 + 273 + 229 + 219 = 939; 939 ÷ 4 = 234.75; ÷ 10 ≈ 23.5 °C
(divided by 5 it would be 18.8 °C). The mean is the level all bars would
have if they shared their heights evenly, so it lies between the smallest
and the largest, 218 and 273. Slide 72 sets the four means of slide 44 in a
table.

With `TAVG` taken for `TMAX`, the mean of July 2025 is 18.9 °C. 247.2 and
207.4 are caught at a glance; 20.7 and 18.9 look like a July in Vilnius,
and only the count of days and the column's name catch them.

**The flags** (slide 73). Every filled value is followed by three flags
separated by commas, each of which may be empty: measurement, quality,
source. `,,S` (the `TMAX` of 2 July 2025) is empty, empty, `S`; `H,,S` (its
`TAVG`) is `H`, empty, `S`. A flag is found by its place between the
commas, never by counting characters: `,,S` has 3 characters, `H,,S` has
4. The quality flag, the second place, is empty when the value passed
NOAA's checks. Of the 42 719 maxima of the file 42 439 have none; 210
carry `I` (failed the internal consistency check), 62 `D` (duplicate
check), 6 `N` (naught check), 2 `X` (bounds check): 280 in all, a share of
280 ÷ 42 719 ≈ 0.0066, 1 in 153 (the Quick Check of slide 75). The source
flag: `r` (the All-Russian Research Institute of Hydrometeorological
Information) on 26 989, `E` (the European Climate Assessment and Dataset)
on 11 675, `S` (the Global Summary of the Day) on 4 055. No maximum has a
measurement flag; 11 635 daily means have `H`, the average of hourly
values. The two `X` values, ` 1680` on 10 July 1904 and ` 1980` on 27
August 1911, both with the flags `,X,E`, would be 168.0 and 198.0 °C, on
days whose minima were 11.0 and 15.5 °C; what was meant is not known. NOAA
does not delete a doubtful value: it stays in the file, marked, and a mean
or a plot that ignores the flag takes it in. The highest maximum without a
flag is 35.4 °C (13 July 1959), the lowest −27.0 °C (31 January 1956).

What one flagged value does to a month's mean (the demo of slide 74):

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

**Kinds of variables** (slide 76). A variable is what one column records.
`TMAX` is continuous; the number of days measured is discrete, a count;
`STATION` and the source flag are nominal, labels that are counted, not
averaged (`LH000026730` is a label, not a number, as a postcode is);
`DATE` is a time, put in order. A ranked kind, such as a grade, is called
ordinal; this file has none. The kind decides which summary and which
picture make sense.

#### Language models (slides 77–79)

**Language models** (slides 77–78). A large language model (LLM) produces
text one piece at a time, each chosen as a likely continuation of
everything before it, learned from a very large body of text; the piece is
added to the text and the model is asked again. The prompt is the text it
is given. A chat tool asked about a file may answer from memory, read
pasted lines, or run code on the whole file; which of the three happened
is the first thing to find out. In the recorded runs one session, given no
file, answered from memory; six sessions given this file all ran code on
the whole file, so the arithmetic was Python's; pasted lines were not
tried.

What it is not, slide 79 says with recorded runs of 21 and 22 December
2026: new sessions of Claude, told to answer as a chat assistant
([how the runs were made](../checks.md#runs)). They show what happened in
these runs, not what every model does:

| It is not | The run |
|--|--|
| a reader of a file it was not given | asked by how much two published temperature records differ in 2024, with no file given, one session answered from memory and ran no code; it said so. With the files given three sessions read them. The answers in full: [Reproducible Workflows and Tests](lecture_11.md) |
| the same twice | "Plot the distribution of the daily maximum temperature.", this file, three runs: 42 439 maxima used (every flagged value left out), 42 661 (its own rules: a maximum below the day's minimum, or outside −40 to 40 °C, left out) and 42 717 (the two values flagged `X` left out), of 42 719. The answers in full: [Data Visualisation](lecture_6.md) |
| its own check | run 3 below: "none of the recorded values carries a quality flag". True, 0 of 26 are flagged, but read from the first place, the measurement flag, which is empty for all 42 719 maxima: it checked nothing |

In all six runs of the check below Python computed the mean. No run of a
mean predicted digit by digit is on record, so the table claims nothing
about a model's own arithmetic.

#### The machine check (slides 80–83)

A specification (slide 80) is the question with the rule of the file
written into it: the unit, the mark, the place of the quality flag, what
to leave out and what to report. Whatever the question as asked leaves
open, the model fills with what is likely in general. A machine check
sets the number by hand beside the machine's number and adds the check
that tells them apart.

The checks are of two kinds, named as engineering and computational science
name them. **Verification** sets a result against its specification: were the
steps done as written? On slide 82: the days used (26 of 31) and the quality
flag read at its place (the second). **Validation** sets the specification
against the question: do these rows, this definition and this reference answer
what was asked about the world? On slide 82: a plausible range for a July
afternoon in Vilnius (15 to 35 °C), and 26 measured days standing for a month
of 31, which slides 89 and 90 turn into 23.5 to 25.3 °C. The range is
validation, though it would catch tenths read as degrees: it is in no file, it
is what is known of July here, and a check is named by what the number is
compared with, not by the mistake it catches. ISO 9000:2015 words the pair as
confirmation "that specified requirements have been fulfilled" and "that the
requirements for a specific intended use or application have been fulfilled"
(quoted from NIST's glossary,
<https://csrc.nist.gov/glossary/term/verification> and
<https://csrc.nist.gov/glossary/term/validation>); P. J. Roache, following
Boehm and Blottner, as "solving the equations right" and "solving the right
equations" (AIAA Journal 36, 1998, 696–702, <https://doi.org/10.2514/2.457>).
The run that read the flag at the first place failed a verification that its
number did not show. Every lecture's check by kind: [Course map of the
checks](../checks.md).

The runs of slides 81 and 82 were made on 21 December 2026: Claude, told to
answer as a chat assistant that may run Python, given the file
`LH000026730.csv` (the copy of 17 December 2026), each prompt in three new
sessions: runs 1, 2, 4 and 5 one model, runs 3 and 6 a smaller one ([how the
runs were made](../checks.md#runs)). All six ran code on the whole file.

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
applies, and it found one error: run 3, the smaller model's, read the
quality flag from the first place. For `TMAX` in this file the first place
is empty on every row, so the wrong rule gave the right "no flags"; on
`TAVG`, whose first place holds `H` on 11 635 rows, the same code would
have called all those means flagged. Three of the checks of slide 82 need
no code: the days used (26 of 31), the flags at their place (0 of 26), a
plausible range (15 to 35 °C; the record's highest unflagged maximum is
35.4 °C). The fourth, 26 days for a month of 31, is the arithmetic of
slides 89–90.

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

**The course's rules for LLMs, in full** (slide 83). LLMs may be used in
the seminars and in the project. Every use that produced a result is
written in the project's file `AI_USE.md`: one entry per result, in four
lines: the tool, the prediction made before asking, what was verified and
what was validated, each check with its number. A kind that was not
checked is written "not checked". The author answers for every number and
every line of the project, whoever wrote it first; a result its author
cannot explain does not count. The method lives in the project's scripts,
never only in a chat. Personal data, grades, passwords and keys are never
pasted into a chat or committed. Free tools are enough. `AI_USE.md` is
read for its checks, not for how little a tool was used.

#### The parts of a result (slides 84–92)

**Record 328** of CERN Open Data (<https://opendata.cern.ch/record/328>),
"Dataset from the ATLAS Higgs Boson Machine Learning Challenge 2014", carries
what a record should (slide 84): a title; a DOI,
`10.7483/OPENDATA.ATLAS.ZBP2.M5T8`; a licence ("These open data are released
under the Creative Commons Zero v1.0 Universal license."); one file,
`atlas-higgs-challenge-2014-v2.csv.gz`, 65 630 848 bytes, with its checksum
`adler32:e4717bbe` (the copy downloaded on 17 December 2026 gives the same);
and its description. Provenance is where a file came from; a DOI is an
identifier that stays valid when a portal moves. The record is read before the
data. The Vilnius file's DOI, `10.7289/V5D21VHZ`, names the whole GHCN-Daily
data set, not the station, and no checksum is given beside the file; its
description is at two other addresses.

**A checksum by a better rule** (slide 85, demo). The demo shows line 2 of
the record's file (the collision with `EventId` 100000): 235 bytes with
its line end. Adler-32, the rule of the record's checksum, gives
`1d042e11`; SHA-256 gives 64 hexadecimal digits, `db8238cb…0876d62a`.
Changing one byte, `138.47` to `138.48` (`37` to `38`), gives Adler-32
`1de32e12`, and 61 of the 64 digits of SHA-256 change. A byte sum moves by
one when one byte moves by one; Adler-32 changes 3 of its 8 digits here;
SHA-256 changes nearly all of its digits, so two different files almost
never share one. Adler-32 is quick and the record's own; SHA-256 is the
one to trust when a copy must be the file. The record's `adler32:e4717bbe`
is of all 65 630 848 bytes of the download: a copy that gives it is the
file the record names.

**Licences** (slide 86). A licence says what may be done with a file. CC0
puts a file in the public domain: no conditions (record 328, which still
asks that its DOI be cited). CC BY asks that the source be credited; CC
BY-SA and ODbL ask that what is made from the data stays open under the
same terms. The Vilnius file names no licence and is not CC0: NOAA's
metadata record of GHCN-Daily (`gov.noaa.ncdc:C00861`) asks for the
citation "Menne et al. (2012), doi:10.7289/V5D21VHZ" with the access date,
says "In most cases, electronic downloads of the data are free.", and
states that NOAA gives no warranty for the data. Values flagged `E` reach
NOAA from the European Climate Assessment and those flagged `r` from the
All-Russian institute; whether their terms limit passing the file on is
not settled, so the file stays in `data/raw` and is not put online by the
course or in a student's repository. The licence is checked before a
file, or a table made from it, is put online, the project's repository
included.

**−999.0 in record 328** (slides 87–88). Of its 818 238 rows and 35
columns of simulated ATLAS collisions, `DER_deltaeta_jet_jet` (the
separation of two jets) holds −999.0 on 580 253 rows, a share of 0.71:
those collisions have fewer than two jets. The Vilnius file leaves a field
empty when nothing was measured; this file writes a number, and for
another reason: a collision with one jet has no separation between two.
The record's page calls ten columns "undefined" and does not write the
number; the challenge's documentation (record 329) says "their value is
−999.0, which is outside the normal range of all variables". Three rows of
`DER_mass_MMC`: 138.47, 160.937, −999.0; the mean without the mark is
299.407 ÷ 2 ≈ 149.7, with it read as a number (299.407 − 999.0) ÷ 3 ≈
−233.2.

**How far off 24.7 °C could be** (slides 89–90). Nobody knows the five
blank maxima. If each lay between the month's lowest and highest measured
maximum (17.0 and 28.2 °C), the mean of all 31 days lies between
(6428 + 5 × 170) ÷ 31 ÷ 10 ≈ 23.5 °C and (6428 + 5 × 282) ÷ 31 ÷ 10 ≈
25.3 °C. In the demo of slide 90 the five days take each value of the
slider: at 17.0 °C the sum is 7278 and the mean 23.5 °C, at 28.2 °C 7838
and 25.3 °C, at 24.7 °C 7663 and 24.7 °C, the mean of the 26 measured
days. The range is not even on both sides of 24.7 (1.2 below, 0.6 above),
because 17.0 is further from 24.7 than 28.2 is, and it is an "if": a
blank day may have been colder than 17.0 °C. `TAVG` tells more about the
blank days (slide 96).

The range also closes the validation left open at the machine check: 26
measured days stand for the month to within 23.5 to 25.3 °C, if no blank day
lay outside the month's own range. It is the second card of slide 58.

**ATLAS and CMS** (slide 91). On 31 July 2012 both experiments submitted
the papers of the Higgs boson's discovery: ATLAS 126.0 ± 0.4 (stat) ±
0.4 (sys) GeV, Phys. Lett. B 716 (2012) 1–29, 2932 authors; CMS 125.3 ±
0.4 (stat.) ± 0.5 (syst.) GeV, Phys. Lett. B 716 (2012) 30–61, 2900
authors. GeV is the unit used for the mass of particles. Two detectors,
two teams, two sets of code at one collider: a second answer, made without
looking at the first. Each paper says how far off its number could be in
two parts, and slide 91 draws them side by side, each as a bar from the
number minus the part to the number plus the part:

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
experiments together gave 125.09 ± 0.21 (stat.) ± 0.11 (syst.) GeV (Phys.
Rev. Lett. 114, 191803, <https://arxiv.org/abs/1503.07589>), 0.9 GeV below
the ATLAS number of 2012 and outside both of its bars.

**The result for July 2025** (slide 92): 24.7 °C, 26 of 31 days, none
flagged; 23.5 to 25.3 °C as the blank days allow; `TMAX ÷ 10`, blanks left
out, `LH000026730.csv` fetched 17 December 2026. The answer to the opening
question of slide 41: the unit, the mark, the flags, the file and its date.
Written into a file, the result is characters again: `24.7` is the bytes
`32 34 2E 37`. With "26 of 31" beside it a reader can tell 24.7 from 20.7.
How a machine holds 24.7 in its bits is the course's next step.

#### Second examples (slides 93–99)

**`A` and `a`** (slide 93): `A` is 65, `01000001`, the room's byte of
slide 51; `a` is 97, one bulb more, the 32: the small letter differs from
the capital in one bit.

**How UTF-8 packs a code point** (slide 94): Š is U+0160, the binary
1 0110 0000, which is 11 bits, `00101 100000`. A two-byte UTF-8 character
has the pattern `110xxxxx 10xxxxxx`; filled, `11000101 10100000`, hex
`C5 A0`. The first byte starts 110 and the second 10, so a reader knows
where a character begins.

**NOAA's fixed-width form** (slide 95) of the same record,
`pub/data/ghcn/daily/all/LH000026730.dly`, has one line per month and
element, 31 values of 8 characters each, and writes `-9999` for a day
without a value:

```text
LH000026730202507TMAX  218  S  273  S-9999     229  S  219  S  278  S ...
```

**The five blank days, read from another column** (slide 96). `TAVG` is
filled on all 31 days of July 2025; on the five days without a maximum it
reads 23.5, 16.0, 15.9, 18.9 and 16.9 °C (3, 9, 10, 14, 30 July), 18.2 °C on
average, against 19.0 °C on the other 26. The blank days were cooler, so
24.7 °C is more likely too high than too low.

**Line ends** (slide 97). This file ends each of its 51 042 lines with
`0A` and holds no `0D`. With `0D 0A`, the line end often used on Windows,
the 1915 line of slide 54 would be 125 bytes, sum 5860, last byte `E4` =
228, instead of 124 bytes, 5847 and `D7` = 215.

**Decimal point and decimal comma** (slide 98). In English the line is
`1915-07-31,20.4`; in a Lithuanian spreadsheet the decimal sign is a
comma, so the comma cannot separate the fields and `;` does:
`1915-07-31;20,4`. NOAA's tenths, `"  204"`, need neither sign. A file
does not say which sign it uses; a spreadsheet decides from the computer's
region settings.

**The bits of one Mariner 4 picture** (slide 99): 6 bits a value give
2<sup>6</sup> = 64 shades; 40 000 values × 6 = 240 000 bits; sent at 8⅓ =
25 ÷ 3 bits per second (NASA NSSDC), 240 000 × 3 ÷ 25 = 28 800 s = 8 h.
Sources disagree on the hours per picture.

#### Five slides of the CERN part (slides 100–104)

**The Milky Way** (slide 100) is about 100 000 light-years across and holds 100
to 400 billion stars (NASA Science, "How big is our galaxy, the Milky
Way?").

**Turns and bunches.** At the speed of the LHC, 3 m/s slower than light, a
proton went round the 27 km 11 245 times a second (slide 101; 11 245 ×
26.659 km ≈ 299 780 km in a second). The bunches of a beam were 25 ns apart,
and one held up to 160 billion protons, about as many as the Milky Way has
stars (slide 102; home.cern, the LHC's facts and figures). The design value is
115 billion (1.15×10¹¹); in 2024 fills were limited to 160 billion, and in
2026 bunches were routinely filled to about 180 billion (CERN EP Newsletter,
"LHC Run 3: A Marathon of Progress and Perseverance"; M. Solfaroli,
Accelerator Report, home.cern, 15 April 2026).

**Two films of LHCb.** The film of slide 103 (CERN / LHCb) goes from the
surface down a shaft, about 100 m, into the cavern of LHCb, with a person
beside the detector for scale. CERN's film of slide 104
(CERN-VIDEO-2025-029-001, two and a half minutes) follows one rare decay, a
B meson turning into a K* meson and two muons, through LHCb, layer by layer;
from 1:58 on it is text on the decay's angles.

#### Films, the data card and credits (slides 105–116)

Ten films to let run: Cassini at Saturn, its grand finale (3:41); the
Saturn V launch, NASA, with sound (2:55); pictures from the James Webb
Space Telescope (2:58); Perseverance landing on Mars, NASA (3:10); a cloud
chamber, particles made visible (2:29); the LHC, CERN-FOOTAGE-2022-013-001,
with sound (4:14); 3D fly-ins from the LHC ring to CMS
(CERN-FOOTAGE-2022-042-002, 0:39), ALICE (CERN-FOOTAGE-2022-042-004, 1:10)
and LHCb (CERN-FOOTAGE-2022-042-001, 0:56), silent; the ATLAS detector,
its cavern 100 m down and its control room (ATLAS-VIDEO-2021-001-001,
0:49).

Slide 115 is the Vilnius record's data card: what the file is, who made
it, its address and licence, its columns and size, and how it marks what
it does not know.

Slide 116 lists the credits of the CERN part: the zoom (the lecturer's
edit; Earth imagery: Google Earth); CERN's films (OPEN-VIDEO-2018-007-003,
CERN-FOOTAGE-2022-013-001, CERN-VIDEO-2019-050-008,
CERN-VIDEO-2025-029-001, ATLAS-VIDEO-2021-001-001, the cavern of LHCb and
the data centre); the LHCb geometry, the LHCb Collaboration's DD4hep
description (© CERN for the benefit of the LHCb Collaboration), GPL-3.0,
converted by HSF Phoenix (Apache-2.0); the J/ψ p spectrum, LHCb, Phys.
Rev. Lett. 122:222001 (2019), CC BY 4.0, its bins from HEPData ins1728691
(CC0), the collision from opendata.cern.ch/record/28040 (CC0), the person
from Blender Human Base Meshes (CC0); the globe from Natural Earth (public
domain), the LHCb institutes from the CERN Greybook; the photographs as
named above; the music, Scott Buckley, "Age of Wonder"
(scottbuckley.com.au), CC BY 4.0, cut.

??? info "For the lecturer"

    **Props for slide 51:** eight A4 cards with 128, 64, 32, 16, 8, 4, 2, 1
    in large digits. Fewer than eight volunteers: four, cards 8 … 1, count
    0 to 5, then 9. Nothing has to be bought. The row works out 31, then
    shows 65 from the slide's table: write `01000001 = 65` on the board and
    leave it there: slide 52 asks which character it is.

    **A break** has no slide of its own: it fits after slide 29, the end of the
    CERN part, or before slide 45, where the bits begin.

    **If late, skip in this order:** 17 (data-centre film), 53 (Quick
    Check); nothing after them depends on them.

    **The board.** At slide 1 write four words: tools, programs, others,
    files. A student puts a mark beside a word each time the seminar shows
    it; slide 31 reads the marks. The answers of slide 41 stand on the board
    until slides 58 and 59.

    **Numbers that wait for a click**, after the room has guessed or worked
    them out: slides 4, 9, 14, 57 and 58.

    **The demos** (slides 6, 12, 15, 44, 48, 54, 56; among For the Curious
    62, 66, 74, 85, 90): each note's **Do:** line gives the presses and the
    numbers they show. Slide 66 offers `Vilnius`, `Šiauliai` and `°C` as
    buttons, slide 54 the change `204 → 205`; both also take typed text.
    While the text field has the keyboard the arrow keys do not turn the
    slides: Enter or Esc gives it back. On slide 90 the numbers under the
    slider are presses too. Every demo shows the same state in the
    presenter's window and on the screen, and "reset" gives the opening
    state back.

    **A Business School block** takes "Reading the file by its rule" (slides
    68–76), language models and the machine check (77–83), with slides
    39–44 (it needs only "tenths"), and of "The parts of a result" slides
    84–86; slides 89, 90 and 92 need "Reading the file by its rule". The
    physics-specific slides are 1–29 (CERN), 84–85 and 87–88 (record
    328) and 91 (ATLAS and CMS); the day of the presentations differs between
    the two.

    **Before the lecture:** run the student's prompt on the room's own chat
    tools (the recorded runs used no chat product, and another tool may
    answer otherwise) and replace the machine's row of slide 81 if the
    answer differs; check that NOAA's file still has the SHA-256 above (the
    data script `figures/src/data2027/p1_01_information_and_data.py` stops
    if not).

## Check yourself

1. 1024 patterns: each of the ten bits doubles the count, 2<sup>10</sup> =
   1024.
2. The characters 2, 0 and 4: in the ASCII table hex `32` is the character
   `2`, `30` is `0` and `34` is `4`, one byte each, and that they mean
   20.4 °C is not in the file.
3. By 26, the days with a value: a mean divides the sum by how many values
   were added, and dividing by 31 would count the five days without a value
   as 0.
4. Only the key: the numbers sent from Mars are the same in both pictures,
   and the reversed key turns them into a negative because the key is not
   in the numbers.
5. 25 bits: 24 bits give 16 777 216 patterns, too few for 30 million,
   and 25 bits give 33 554 432, enough.
6. Practice in what the project is graded on: seminars are not graded and
   attendance is not marked, but the project is judged on the four aims,
   which are learned by doing them in the seminars.

## Paired seminar

[Seminar 1 · Data](../seminars/seminar_01.md): VS Code and its Hex Editor; the
lecture's file opened by line and by byte, and its question asked of an LLM
live; one line in two encodings; a table of the State Data Agency described in
a README; then a problem: does NOAA's record give the State Data Agency's mean
July for Vilnius?