---
title: "Information and Data"
aims: [tool-agnosticism, reproducibility, automation, data-and-files]
hideInToc: true
class: s01 stage-kit
layout: default
space: { at: galaxy-far, dim: 0, ambient: 0, rest: true }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# Information and **Data**

<img class="bleed title" src="/figures/s01/zoom_first.jpg" alt="The Faculty of Physics of Vilnius University from the air">

<div class="big title"><b>Information and Data</b><span>Best Research and Data Analysis Practices from CERN</span></div>

<div class="by">Google Earth</div>

<!--
**Before the lecture:** eight A4 cards with 128, 64, 32, 16, 8, 4, 2, 1 in large digits (slide 51); a board and a marker (slides 41, 51, 58, 59); the room's sound on for the films and the music. A break fits after slide 29 or before slide 45, if the room wants one.
**If late, skip in this order:** 17 (data-centre film), 53 (Quick Check).
**Ask:** one minute with your neighbour: name a number you rely on and have never checked. Why do you rely on it? Take two answers.
**Ask:** how do thousands of people in many countries come to rely on one measurement?
**Do:** write four words on the board, without explaining them: tools, programs, others, files. One student puts a mark beside a word each time the seminar shows it at work. Slide 31 reads the marks and gives the answer.
**Say:** after the seminar come the course and one file of a weather station.
(~2 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: galaxy-far, dim: 0, ambient: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# From the Faculty of Physics Out to the **Galaxy**

<StageVideoPlayer src="ff_zoom_master.mp4" hq />

<!--
**Say:** this building, Saulėtekis, Vilnius, the Earth, the Sun among its neighbours, and then the whole galaxy, the Milky Way, about 100 000 light-years across; then black. Every step out is a larger length; the film takes 4 min 42 s. The lecture comes back to this building.
**If asked:** Earth imagery: Google Earth.
(~5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: open, dim: 0, ambient: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# From a Person Down to the Quarks of a **Proton**

<StageSoundtrack :src="$s01Music" :level="0.25" start />

<StageVideoPlayer src="s01_atoms.mp4" muted />

<div class="by">CERN, OPEN-VIDEO-2018-007-003</div>

<!--
**Say:** now the other way: a person, skin, a carbon atom, its nucleus, one proton and its quarks. An atom is about 0.1 nm across; its nucleus is 10 000 to 100 000 times smaller. The film takes 2 min.
**If asked:** CERN's animation "Voyage into the world of atoms" (2018, Daniel Dominguez), the version without labels.
(~2.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
clicks: 2
space: { at: open, dim: 0.15 }
radii: ['0.877 ± 0.007 fm', '0.877 ± 0.007 fm', '0.842 ± 0.001 fm']
ways: ['', ', measured before 2010', ', by another method in 2010']
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The Radius of a **Proton**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big">
<b v-click="1" v-text="$frontmatter.radii[
$clicks]"></b>
<span>the radius of a proton<span v-text="$frontmatter.ways[
$clicks]"></span></span>
</div>

<!--
**Ask:** an atom is enlarged to the length of a football pitch. How large is the proton in it? Take three guesses. 2 mm across.
**Do:** click: 0.877 ± 0.007 fm, measured before 2010.
**Say:** ± is read "plus or minus": how far off the number could typically be. The radius is about 60 000 times smaller than an atom. A femtometre is 10⁻¹⁵ m. No microscope reaches this length, so nobody can check the number by eye: people rely on it because of how it was measured.
**Do:** click: 0.842 ± 0.001 fm, by another method in 2010, 4% less.
**Ask:** which would you rely on, and what would you ask for before you decide? Leave it open; slide 13 comes back to it.
**Say:** to study what is this small, people build accelerators and detectors. The laboratory with the largest accelerator is CERN.
**If asked:** an atom's radius is about 0.05 nm: 0.05 nm ÷ 0.84 fm ≈ 60 000. A pitch is 105 m long: 105 m ÷ 60 000 ≈ 1.8 mm.
**If asked:** neither number is CERN's. Before 2010: 0.8768 ± 0.0069 fm from the light of hydrogen, and about the same from electrons scattered on protons. 2010: 0.8418 ± 0.0007 fm from muonic hydrogen, at the Paul Scherrer Institute (R. Pohl et al., Nature 466 (2010) 213). The value recommended today is 0.84075 ± 0.00064 fm (CODATA 2022).
(~2.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: ring, dim: 0, ambient: 0, rest: true }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The Scientists Who Use **CERN**

<img class="bleed under" src="/figures/photo_p01_cern.jpg" alt="CERN and the ring of the LHC drawn on an aerial photograph">

<div class="big low"><b>12 639 users</b><span>of CERN in 2025, from its 25 member states and beyond</span></div>

<div class="by">M. Brice/CERN, CC BY-SA 4.0</div>

<!--
**Say:** CERN: a laboratory on the border of Switzerland and France, founded in 1954, with 25 member states today; Lithuania is an associate member since January 2018. At the end of 2025 it had 12 639 users, scientists who work with its machines and its data, 34 of them Lithuanian. Many of them never meet, and they use one another's numbers. How they can do that is the question of this part. The yellow line is the LHC, under the ground.
**If asked:** source: CERN Personnel Statistics 2025, 31 December 2025.
(~2 min)
-->

---
hideInToc: true
class: s01 stage-kit
clicks: 5
space: { at: chain-source, dim: 0, ambient: 0 }
labelsPose: { at: [3.4, 0, 1.6], dist: 61, yaw: 0, pitch: 40 }
shares: ['0.979%', '52%', '94.8%', '99.935%', '99.999 78%', '99.999 999 05%']
places: ['leaving the source', 'leaving Linac4', 'leaving the PSB', 'leaving the PS', 'leaving the SPS', 'in the LHC']
steps: { det: 0, pq: 0, globe: 0, crossing: 0 }
---

# A Proton from a Hydrogen Bottle to the **LHC**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<StageSteps :set="{ chain: 1 }" :clicks="{ 1: { chain: 2 }, 2: { chain: 3 }, 3: { chain: 4 }, 4: { chain: 5 }, 5: { chain: 6 } }" />
<StagePose :at="1" :pose="'chain-linac4'" /> <StagePose :at="2" :pose="'chain-psb'" /> <StagePose :at="3" :pose="'chain-ps'" /> <StagePose :at="4" :pose="'chain-sps'" /> <StagePose :at="5" :pose="'chain-lhc'" />
<VisualLabels :of="'chain'" unit="accel-chain" :step="$clicks + 1"
  :pose="$frontmatter.labelsPose"
  :class="{ whole: $clicks > 4 }" />

<div class="note-text head">eV: the energy one electron gains across 1 volt. c: the speed of light.</div>

<div class="big low">
<b v-text="$frontmatter.shares[
$clicks]"></b>
<span>of c, <span v-text="$frontmatter.places[
$clicks]"></span></span>
</div>

<!--
**Do:** opening state, the source, fed from a bottle of hydrogen: 0.979% of c, leaving the source.
**Ask:** before each click, how close to c? The answer is the share that click shows.
**Do:** click, leaving Linac4: 52%.
**Do:** click, leaving the PSB: 94.8%.
**Do:** click, leaving the PS: 99.935%.
**Do:** click, leaving the SPS: 99.999 78%.
**Do:** click, in the LHC: 99.999 999 05%.
**Say:** from the PS to the LHC the energy grows about 260 times and the speed by less than 0.07%: no energy brings a proton to c.
**If asked:** the energies: 45 keV, 160 MeV, 2 GeV, 26 GeV/c, 450 GeV/c, 6.8 TeV; the PS's and the SPS's figures are momenta; at the LHC a proton is 2.85 m/s slower than light. Linac4 accelerates H⁻ ions, a proton with two electrons; a foil at the entrance of the PSB strips the electrons. Run 3 ran at 6.8 TeV; its last beam was on 27 June 2026, and the LHC is now being upgraded. The drawing is a schematic: the rings are not to scale. Source: CERN, home.cern, the pages of the accelerator complex and of each machine.
(~3 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: ring, dim: 0, ambient: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The Way into the LHC: the Ring, the Tunnel, a **Magnet**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<StageVideoPlayer src="s01_way_in.mp4" muted />

<AtClipEnd :lead="6"><div class="big low"><b>27 km</b><span>the ring of the LHC, 100 m under the ground</span></div></AtClipEnd>

<div class="by">CERN</div>

<!--
**Say:** CERN from above, the tunnel, one magnet cut open to its two beam pipes, and into one pipe, pumped out to a vacuum as empty as near the Moon. The ring is 27 km long, about 100 m down: more than five hours on foot.
**If asked:** footage: CERN-FOOTAGE-2022-013-001 and CERN-VIDEO-2019-050-008.
(~2 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: ring, dim: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The 1 232 Dipole Magnets of the **LHC**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big low"><b>1 232 magnets</b><span>three companies, one design</span></div>

<!--
**Say:** the ring as grains of light: two beams, one each way, and 1 232 dipole magnets that bend them. Three companies, in France, Italy and Germany, built the magnets to one design, and the field of their coils was measured. The measurements came out so alike that magnets of different makers can stand side by side in the ring. This is the first practice: a tool can be exchanged for another, and the result stays the same.
**Say:** the magnets work at −271.3 °C, 1.9 degrees above absolute zero.
**If asked:** the space between galaxies is at −270.4 °C. The ring is now warm and open for its upgrade: the last beam was on 27 June 2026. Source: L. Rossi, "The longest journey: the LHC dipoles arrive on time", CERN Courier, 4 October 2006.
(~1.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { path: [[0, { at: [150, -360, 0], dist: 6.5, yaw: 14, pitch: 5 }], [5.6, { at: [150, -360, 0], dist: 6.5, yaw: 10, pitch: 6 }], [10, { at: [154, -360, 0], dist: 11, yaw: -32, pitch: 13 }]], rate: [[0, 1.4], [2.0, 1.4], [2.7, 0.03], [5.6, 0.03], [6.4, 2.2], [8.5, 1]], cameraRate: 1, dim: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0 }
---

# In LHCb, 30 Million Crossings a **Second**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<CollisionRun name="crossing" start />

<div v-click class="big low"><b>30 000 000</b><span>crossings a second in LHCb, 2022 to 2026</span></div>

<!--
**Say:** a beam came in bunches of protons, about 2 500 in each beam, and each bunch went round the ring 11 245 times a second.
**Ask:** how many crossings a second is that, roughly? 11 000 × 2 500: close to 30 million.
**Do:** click: 30 000 000.
**Say:** here is one crossing recorded by LHCb: two bunches run in, and the tracks LHCb measured fly out. In one crossing there were about five collisions, and each made tens of new particles. Nobody can look at each crossing: programs do it, on slide 15.
**Say:** the numbers of this part are those of the run of 2022 to 2026; beams come back after the upgrade.
**If asked:** 11 245 × 2 500 ≈ 28 million; LHCb's papers give the rate as 30 million. The turns and the bunches have their own slides, 101 and 102.
**If asked:** the crossing is LHCb record 28040 of CERN's open data portal (CC0); the picture slows down at the crossing.
(~2.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: det-approach, dim: 0, ambient: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# One Crossing in LHCb, Slowed **Down**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<StageVideoPlayer src="s01_crossing.mp4" muted />

<!--
**Say:** a detector stands round each of the four points where the beams cross. This is LHCb, about 100 m under the ground, drawn as grains of light from its own geometry. A bunch comes in from the left. In reality the new particles cross the whole detector in about 70 billionths of a second; here it takes seconds. They fly to the right through the layers and light what they pass.
**If asked:** the ring above the detector stands for the LHC.
(~1 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { path: [[0, { at: [303, -300.8, 0], dist: 16, yaw: -28, pitch: 12 }], [9, { at: [309, -303.5, 0], dist: 24, yaw: 1, pitch: 4 }]], dim: 0 }
steps: { det: 1, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# LHCb, One of the Four Detectors, 21 m **Long**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big low"><b>21 m</b><span>LHCb from end to end; a person for scale</span></div>

<!--
**Say:** LHCb: 21 m long, 10 m high, 5 600 tonnes. The person stands at the right. The collision happens at the left end; the particles fly to the right through its layers.
**If asked:** drawn from LHCb's own geometry description of Run 3.
(~1.5 min)
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Which Layers of a Detector Record Each **Particle**

<div class="note-text">Inside out: tracker, two calorimeters, magnet, muon chambers. Guess first, then show.</div>

<DetectorLayers src="p01_detector" class="fig-fill mt-sm" />

<!--
**Ask:** before each "show": which layers light up? The answer is on that particle's Do line.
**Do:** electron, "show": tracker and ECAL.
**Do:** photon, "show": ECAL only, no track.
**Do:** muon, "show": tracker and muon chambers, through everything.
**Do:** charged hadron, "show": tracker and HCAL.
**Do:** neutral hadron, "show": HCAL only.
**Do:** neutrino, "show": nothing. Reset.
**Say:** a ring and a thin outline mean a little energy left on the way through: the muon in both calorimeters, the hadrons in the ECAL.
**Say:** the detector records signals in its layers, and the particle is named from several layers together, not from one. A neutrino is found from what the others do not balance.
**If asked:** this is a general detector laid out like CMS; LHCb has the same kinds of layers, in a line and in another order.
(~4 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: open, dim: 0, ambient: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The Higgs Boson's Mass from ATLAS and from **CMS**

<StageVideoPlayer src="ATLAS-VIDEO-2021-001-001-1080p.mp4" />

<AtClipEnd :lead="8"><div class="big low"><b>126.0 and 125.3 GeV</b><span>the Higgs boson's mass, ATLAS and CMS, each ± 0.6</span></div></AtClipEnd>

<div v-click class="note-text head">Difference ÷ uncertainty. Higgs: 0.7 ÷ 0.85 ≈ 0.8. Proton: 0.035 ÷ 0.007 = 5.</div>

<div class="by">CERN / ATLAS</div>

<!--
**Say:** another of the four, ATLAS: 46 m long, 25 m high. CMS, on the other side of the ring, is built to another design and studies the same kind of collisions.
**Do:** let the film run to its end, 49 s; the two numbers come in its last seconds.
**Say:** in July 2012 each of them gave the mass of a new particle, the Higgs boson: 126.0 GeV from ATLAS, 125.3 GeV from CMS. A GeV is a billion of the eV of slide 6. Two detectors, two teams, two sets of programs, and each number could be off by about 0.6 GeV. Both uncertainties are combined, each squared, added, and the root taken: about 0.85. So two such numbers typically lie 0.85 GeV apart by chance alone. These are 0.7 apart: nothing unusual, so they do not disagree. The detector, the team and the analysis were exchanged, and the answer stayed.
**Do:** click, the two ratios.
**Say:** the two radii of slide 4, 0.88 and 0.84 fm, lay 0.035 apart, five times the 0.007 that is typical for their uncertainties. By chance alone that almost never happens, so something was not understood. The proton was measured again, by several methods, and most gave about 0.84.
**If asked:** ATLAS 126.0 ± 0.4 ± 0.4 GeV, CMS 125.3 ± 0.4 ± 0.5 GeV, both in Phys. Lett. B 716 (2012). The two parts of each, combined as √(0.4² + 0.4²) and √(0.4² + 0.5²), give 0.57 and 0.64; for the difference √(0.32 + 0.41) ≈ 0.85, where 0.32 and 0.41 are their squares, and 0.7 ÷ 0.85 ≈ 0.8. For the proton: 0.8768 − 0.8418 = 0.035, √(0.0069² + 0.0007²) ≈ 0.007, and 0.035 ÷ 0.007 = 5. Slide 91 draws the two masses side by side. The film is of ATLAS: home.cern, the ATLAS experiment's page.
(~2.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: open, dim: 0.15 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# What LHCb Read Out Every **Second**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big"><b v-click>5 TB/s</b><span>read out of LHCb: 30 million crossings a second × 170 kB</span></div>

<!--
**Say:** the particles are now bytes, about 170 kB a crossing.
**Ask:** 30 million crossings a second: how many laptop disks of 1 TB fill in one second? Five.
**Do:** click: 5 TB/s.
**Say:** 30 million × 170 000 bytes ≈ 5 × 10¹² bytes, 5 terabytes. What a byte is comes in the second part. Nobody can store that, so a program looks at each crossing and throws most of them away at once.
**If asked:** 5 TB ÷ 30 million ≈ 167 kB. Source: the LHCb Upgrade I paper, arXiv:2305.10515, and arXiv:2412.05041.
(~2 min)
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# What LHCb **Kept** of 30 Million Crossings

<div class="note-text">Each step up the scale is ten times the one below. MHz: a million a second.</div>

<RateFunnel src="p13_trigger_rates" experiment="lhcb" bytes class="fig-fill mt-sm" />

<!--
**Do:** opening state, LHCb: 30 MHz of crossings, 1 MHz after the first level.
**Ask:** keep fewer: how long until a 1 TB disk is full?
**Do:** drag to 1 in 10 000: 3 kHz, 33 min. Reset.
**Say:** a crossing dropped here is gone, so the rule is written and tested before the data come. This is automation: a program makes the same choice, by the same rule, for every crossing.
**If asked:** press "ATLAS": 120 TB a second; press "CMS": 64 TB a second.
**If asked:** LHCb read out 5 TB a second; its first level, software on graphics cards (HLT1), kept 1 in 30: 167 GB a second, a 1 TB disk full in 6 s. These wait on a disk buffer of about 30 PB, and a second program makes the final choice hours to days later. At ATLAS 100 kHz went on, about 6 GB a second stored.
**If asked:** 40 million is every 25 ns slot; at LHCb about 30 million of them a second hold two colliding bunches.
**If asked:** 3.0 MB is the size of an ATLAS crossing before compression; the 120 TB a second is 40 million crossings times 3.0 MB, a product: only 100 000 crossings a second are read out in full. Source: ATLAS Collaboration, JINST 19 (2024) P06029, Fig. 1.
(~2.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: open, dim: 0.15 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The Data LHCb Stored Every **Second**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big"><b>10 GB/s</b><span>kept for analysis: one part in 500 of 5 TB/s</span></div>

<!--
**Say:** after both choices one part in 500 of what was read out was written for analysis.
**Say:** 5000 GB ÷ 500 = 10 GB a second.
**Ask:** how long does a 1 TB disk last now? 1000 GB ÷ 10 GB = 100 seconds.
(~1 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: open, dim: 0, ambient: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The CERN Data **Centre**

<StageVideoPlayer src="CERN_Data_Centre_Drone.mp4" />

<div class="by">CERN</div>

<!--
Skip if late.
**Say:** where it goes first: CERN's data centre, filmed by a drone that flies in from outside and between the racks. Disks for what is being worked on, tape for what is kept. The film takes 2 min 9 s.
(~2.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: open, dim: 0.15 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# One Exabyte of Stored **Data**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big"><b>1 EB</b><span>of LHC data stored: a million 1 TB disks</span></div>

<!--
**Say:** an exabyte is 10¹⁸ bytes. In December 2025 the stored data of the LHC experiments passed that, on about 60 000 tapes.
**Ask:** at LHCb's 10 GB a second, how long does it take to write an exabyte? Three years without a stop.
**Say:** when a file goes to tape, a number computed from all its bytes is computed again and compared, so that a damaged copy is noticed. The files are kept so that a result can be looked at again years later. This is the practice of working with data and files.
**If asked:** 10¹⁸ ÷ 10¹⁰ = 10⁸ s ≈ 3.2 years.
**If asked:** source: home.cern, "CERN hits one exabyte of stored experimental data", 17 December 2025; for the compared number, the checksum, the CERN Tape Archive's report on Run 3.
(~1.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: open, dim: 0.15 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The Tasks of the Worldwide LHC Computing **Grid**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big"><b>2 million tasks</b><span>a day, at 170 sites</span></div>

<!--
**Say:** no single centre analyses this. The Worldwide LHC Computing Grid joins about 170 sites in 42 countries and runs over 2 million tasks a day, about 23 a second, day and night. Programs choose the site, start the task and check how it ended: automation again. A physicist in Vilnius sends a program to the data and does not choose where it runs.
**If asked:** source: home.cern/science/computing/grid; about 1.4 million cores.
(~1.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: globe, dim: 0, ambient: 0, rest: true }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The First Website Ran on This Computer at CERN in **1990**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<img class="bleed under" src="/figures/s01/hero_next.jpg" alt="The NeXT computer that served the first website, with its sticker 'This machine is a server. DO NOT POWER IT DOWN!!'">

<div class="big low"><b>1991</b><span>a web browser for any computer</span></div>

<div class="by">Patrice Loïez/CERN, CC BY-SA 4.0</div>

<!--
**Say:** scientists in many institutes had different computers and had to share information. The web was proposed at CERN in 1989 for that. By Christmas 1990 the first browser, server and site ran on this computer, a NeXT, and that browser needed a NeXT. In 1991 a simpler one followed that could run on any computer: the tool no longer depends on one machine. The internet is older; the web is what CERN added to it.
**If asked:** source: home.cern, "The birth of the web" and "A short history of the web".
(~1.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: open, dim: 0.15 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The Files of LHCb's Open **Data**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big"><b>Over 100 000 files</b><span>LHCb's open data, checked and described</span></div>

<!--
**Say:** and the data do not stay inside CERN. LHCb has released the data of its first run, about 800 TB, on opendata.cern.ch, for anyone. To prepare them, each of more than 100 000 files was found, checked for damage, copied and described. Each data set has a DOI, a lasting address, so that others can find it and repeat an analysis. The LHCb decay candidates used in this course's later lectures come from that portal.
**If asked:** the portal as a whole holds more than 5 PB. The number of files: interview with the lecturer, Vilnius University Library, biblioteka.vu.lt, 5 March 2026.
(~2 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: pq, dim: 0, ambient: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The 2019 Pentaquark Peaks, Built from the **Data**

<StageVideoPlayer src="s01_peaks.mp4" />

<AtClipEnd :lead="5"><div class="big low"><b>7.3 σ</b><span>the first peak; a discovery needs 5 σ</span></div></AtClipEnd>

<!--
**Say:** what such data are for. The film is the lecturer's drawing, made from the counts LHCb published beside its paper, bin by bin: anyone can draw the peaks again. This is reproducibility: another person, with the same files and the same method, gets the same counts and the same peaks.
**Say:** decay candidates land one by one in a histogram, each placed by the mass of two of its products together, a J/ψ and a proton. Three narrow peaks stand above the smooth part. σ measures how hard it is for the random up-and-down of the counts to make such a peak by itself: 7.3 for the first peak, and physicists ask for 5 before they speak of a discovery. The 7.3 comes from LHCb's own analysis of the whole peak, not from this drawing.
**If asked:** the first peak is at 4312 MeV. The picture holds 27 292 candidates between 4250 and 4600 MeV, the part of LHCb's 246 000 decays of the Λb with a K⁻p mass above 1.9 GeV. LHCb, Phys. Rev. Lett. 122 (2019) 222001; bins from HEPData ins1728691, table 2. The 800 TB of slide 21 are of 2011 and 2012; this paper also used data of 2015 to 2018.
(~2.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { path: [[0, { at: [450, -300.2, 0], dist: 22, yaw: -24, pitch: 8 }], [8, { at: [450, -300.2, 0], dist: 13, yaw: 0, pitch: 2 }]], dim: 0 }
steps: { det: 0, pq: 1, globe: 0, chain: 0, crossing: 0 }
---

# A Pentaquark: Five Quarks in One **Particle**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big low"><b>5 quarks</b><span>in one particle: a pentaquark</span></div>

<!--
**Say:** the film from a person inwards ended on the three quarks of a proton. Each of these peaks is read as a particle of five, four quarks and an antiquark. The quark model of 1964 allowed such states; LHCb reported the first in 2015. This is a drawing of the idea: how tightly the five are bound is still argued.
(~2 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: pq, dim: 0, ambient: 0, rest: true }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The Peak of 2015, Seen as Two Peaks in **2019**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<img class="bleed" src="/figures/viz_p01_two_peaks.svg" alt="LHCb's published counts of 2019 against mass, with two peaks, at 4440 and 4457 MeV">

<div class="big low on-chart"><b>2 peaks</b><span>where LHCb reported one in 2015</span></div>

<!--
**Ask:** in 2015 LHCb reported one peak here. Why could nobody see two then? Too few decays: with nine times fewer, the dip between the two is lost in the random up-and-down.
**Say:** LHCb repeated its own analysis in 2019, with nine times more decays, those of 2015 among them. Where it had reported one narrow peak in 2015 there are two, and the one at 4312 MeV is new. The first data had been kept, so they could be analysed again together with the new ones. A result is relied on when it is repeated, also by those who found it.
**If asked:** 4450 MeV in 2015; 4440 and 4457 MeV in 2019, two peaks preferred over one by 5.4 σ. LHCb, Phys. Rev. Lett. 115 (2015) 072001 and 122 (2019) 222001. The picture is drawn from the counts of slide 22, HEPData ins1728691, table 2.
(~2 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: globe, dim: 0, ambient: 0, rest: true }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# A Capacitive Touchscreen for an Accelerator's Control Room, **1972**

<img class="bleed under" src="/figures/s01/hero_stumpe.jpg" alt="Bent Stumpe holding one of his CERN touchscreen panels beside a smartphone">

<div class="big low"><b>1972</b><span>a capacitive touchscreen</span></div>

<div class="by">Sophia Elizabeth Bennett/CERN, CC BY 4.0</div>

<!--
**Say:** three of CERN's tools are used outside physics; the first is from a control room. The SPS, the last ring before the LHC on slide 6, needed more buttons than its control desks could hold. Bent Stumpe proposed a screen of programmable buttons in 1972; it worked in the consoles by 1976. Earlier touchscreens existed; this is an early capacitive one.
**If asked:** source: CERN Courier; CERN Knowledge Transfer.
(~1.25 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: globe, dim: 0, ambient: 0, rest: true }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# Accelerators That Treat **Cancer**

<img class="bleed under" src="/figures/s01/hero_hadron.jpg" alt="The synchrotron of the MedAustron treatment centre">

<div class="big low"><b>10 000 patients</b><span>treated at four European centres by 2020</span></div>

<div class="by">CERN, CERN-HOMEWEB-PHO-2021-020-1</div>

<!--
**Say:** the second is the accelerator. This ring, a source, a linac and a synchrotron as on slide 6, treats patients at MedAustron and is built on CERN's PIMMS design study. Europe's four ion-therapy centres had treated more than 10 000 patients by 2020. A beam of ions stops inside the tumour and spares what lies behind it.
**If asked:** the four are CNAO (Pavia), MedAustron (Wiener Neustadt), HIT (Heidelberg) and MIT (Marburg); CNAO and MedAustron are built on PIMMS. Source: CERN Courier, "CERN takes next step for hadron therapy", 15 December 2020.
(~1.25 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: globe, dim: 0, ambient: 0, rest: true }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The First PET Image at CERN, **1977**

<img class="bleed under" src="/figures/s01/hero_pet.jpg" alt="A PET-CT scanner in a hospital room">

<div class="big low"><b>1977</b><span>the first PET image at CERN</span></div>

<div class="by">A hospital scanner of today. Photo: Romainbehar, CC0</div>

<!--
**Say:** the third is the detector. A PET scanner records photons, as the ECAL of slide 12 does, and a program finds where they came from. PET was invented elsewhere; CERN's detectors and reconstruction programs went into it. The first PET image at CERN, of a mouse, was made in 1977; the scanner in the picture is a hospital one of today. The same detector ideas now count radiation on spacecraft, in the Timepix chip of 2006.
(~1.25 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: globe-wide, dim: 0 }
steps: { det: 0, pq: 0, globe: 1, chain: 0, crossing: 0 }
---

# The LHCb Collaboration: 1 891 **Members**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big low"><b>1 891 members</b><span>of the LHCb collaboration, in 28 countries</span></div>

<!--
**Say:** the people who rely on each other's work. The institutes of LHCb light up from CERN outward: 1 891 members in September 2026. The last light to come on is Vilnius.
**Say:** not every member reads every paper. The group that works on the topic checks an analysis first. Then a review committee, members who did not do it, goes through it. Then the draft goes to the whole collaboration for comments, two weeks and later one week more, and only then to a journal.
**If asked:** the scene lights the institutes from CERN outward, and Vilnius last, after all the others. Institutes from the CERN Greybook.
**If asked:** source of the numbers: T. Gershon, "Report on LHCb", 353rd meeting of CERN's Scientific Policy Committee, 22 September 2026: 1 891 members from 112 institutes in 28 countries.
**If asked:** source of the review: LHCb Editorial Board, "LHCb Publication Procedure" (21 September 2011) and its chart for papers (29 August 2018), lhcb.web.cern.ch. A few institutes are asked to read each draft.
(~2.5 min)
-->

---
hideInToc: true
class: s01 stage-kit
space: { path: [[0, { at: [597.6, -1.3, 0], dist: 12, yaw: 0, pitch: 0 }], [7, { at: [599.2, 1.35, 0], dist: 6.5, yaw: 0, pitch: 2 }]], dim: 0 }
steps: { det: 0, pq: 0, globe: 1, chain: 0, crossing: 0 }
---

# An Associate Member Since **2024**

<StageSoundtrack :src="$s01Music" :level="0.25" />

<div class="big low"><b>2024</b><span>LHCb Vilnius joins the collaboration</span></div>

<!--
**Say:** Vilnius University was accepted by the LHCb Collaboration Board on 2 September 2024 as an associate member institute. The data, the programs and the methods of this course are the ones that group works with, and so are the four practices. Next: the course, and one file that fits on any laptop.
**If asked:** the credits of the films and pictures of this part are on the last slide of For the Curious. Source: Vilnius University Faculty of Physics news, September 2024; LHCb report to the Resources Review Board, 29 April 2025.
(~1.5 min)
-->

---
layout: section
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Course and Its **Project**

How the sessions run, what is graded, what is handed in, what to bring.

<img class="bleed under" src="/figures/s01/zoom_first.jpg" alt="The Faculty of Physics of Vilnius University from the air">

<div class="by">Google Earth</div>

<!--
**Say:** this is the building of slide 1. The course: its four aims, its plan and its project, then one file of a weather station, down to the switches it is made of. Each lecture is followed by its seminar.
(~0.5 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Four Practices in Your **Project**

<div class="card card-primary pad-compact table-compact mt-md">

| Aim | In your project |
|--|--|
| Tool-agnosticism | another program gives the same number |
| Reproducibility | another student gets it from your files |
| Automation | a program makes it, not a hand |
| Data and files | the raw file stays as it came |

</div>

<!--
**Do:** read the marks on the board: where did the room see each of the four?
**Say:** the course is graded on four aims, the four practices just seen at CERN.
**Say:** tool-agnosticism: a result does not depend on one program, as with the two detectors of slide 13. ROOT is CERN's own file format and program; Uproot reads its files in Python without it.
**Say:** reproducibility: another person, with the same files and the same method, gets the same number, as with the peaks of slide 22.
**Say:** automation: a result is made by a command, not by hand, as the choice of crossings on slide 15.
**Say:** efficient work with data and files: the raw file is kept as it came, with its source and licence, and nothing made from it is mixed in.
**If asked:** CERN works towards these practices; not every published result can be run again by anyone today. Uproot: github.com/scikit-hep/uproot5 ("Uproot does not depend on C++ ROOT").
(~3 min)
-->

---
hideInToc: true
class: fill
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Course Plan, Lecture by **Lecture**

<img class="fig fig-fill" src="/figures/viz_p01_course_path.svg">

<!--
**Say:** fourteen lectures, each with its seminar, then the project presentations. Weekly at the Faculty of Physics, in blocks at the Business School.
**Say:** a seminar is about two hours, all of it in class: no homework, and no session needs a file from an earlier one.
(~1.5 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Grade: One Project, Judged on Four **Aims**

<div class="big">
  <b>1 project</b>
  <span>on your own question and data</span>
</div>

<!--
**Say:** the whole grade is one individual project, on a question and data of the student's choice, developed through the course in a GitHub repository. No homework, no test.
**Say:** it is judged on the four aims as far as the lectures given have taken them: another tool gives the same number; someone else rebuilds it; nothing is done by hand; the raw files are kept, with their source.
**Say:** seminars are not graded and attendance is not marked, but the project's steps are done in them.
(~1.5 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# What You Hand **In**

<div class="card card-primary pad-compact table-compact mt-md">

| What | Where |
|--|--|
| the code and the data | on GitHub |
| a one-page report, in English | on GitHub, beside them |
| a 10–30 s video | linked there |
| a presentation | in class |

</div>

<!--
**Say:** the report sits in the project's repository and the video is linked from it; the report, the video and the presentation all describe the one repository.
**Say:** all four are due on the day of the presentation; nothing is due outside class before it. The day is announced in class.
**Say:** a first idea can be talked through at an early seminar.
(~1.5 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Course's Rule for **LLMs**

<div class="big words">
  <b>LLMs are allowed</b>
  <span>large language models; the author checks and can explain every number handed in</span>
</div>

<!--
**Say:** each result an LLM helped make goes into the project's file `AI_USE.md`, with how it was checked: the number expected beforehand, and the check made afterwards. The author must understand the code and explain it; a result its author cannot explain does not count. Personal data, grades and keys stay out of a chat.
**Say:** stuck for 15 minutes: ask the lecturer, a neighbour, the documentation or an AI assistant, as long as you understand what comes back. Ask in class: it takes less time than an evening alone with it.
(~1 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Before the **Seminar**

<div class="big words">
  <b>A charged laptop</b>
  <span>on which you can install programs</span>
</div>

<!--
**Say:** Windows, macOS or Linux; on a university or work laptop, check before the day that you may install. Everything is installed in class and no programming experience is assumed: today's seminar installs VS Code and its Hex Editor; Git, Miniforge and a GitHub account come in Seminars 3, 4 and 5.
**Say:** come to the seminars, do each step yourself, add to the project every week. Catching up at the end rarely works, and "it ran once" does not show that it runs again.
(~1 min)
-->

---
layout: section
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Fundamentals of Data **Analysis**

One file of a weather station: its rows, its mean, its bytes.

<!--
**Say:** the rest of the lecture starts from one file that fits on any laptop: first its rows and one number made from them, then the switches it is made of.
(~0.5 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# CERN's Exabyte and the Vilnius **File**

<div class="big">
  <b>6.1 MB</b>
  <span>one file; 163 billion make an exabyte</span>
</div>

<!--
**Say:** the exabyte of slide 18 is 163 billion files of this size. The questions asked of one are the same: what was recorded, what was left out, by which rule is it read. So are the four practices: another program, another person, a program for each step, and the file kept as it came.
**If asked:** 10¹⁸ ÷ 6 119 696 ≈ 163 billion.
(~1.5 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Data: the Vilnius Station's Daily **Record**

<div class="big">
  <b>51 041 rows</b>
  <span>one a day, 1881 to 2025: the Vilnius weather station, from NOAA</span>
</div>

<!--
**Say:** one weather station, Vilnius, one row a day from 1 January 1881 to 24 August 2025: 51 041 rows in one file of 6.1 MB, from GHCN-Daily, the daily record kept by NOAA's National Centers for Environmental Information.
**Say:** this record comes back twice: all its daily maxima as one picture, and its yearly means with a line through them.
**If asked:** 1790 calendar days have no row: 884 of them from 1915 to 1917, 378 in 1883 and 1884, 300 in 1941 and 1944. The file's card, with its address, licence and columns, is in For the Curious.
(~1 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# One Row of the Vilnius **File**

```text
"LH000026730","1915-07-31","54.6331","25.1","156.0","VILNIUS, LH","    7",",,r",,,"  204",",,E","   95",",,E","  159",",,r"
```

<div class="note-text">CSV: one row per line, fields split by commas. A column: the same field in every row, named on line 1. Shown: 31 July 1915.</div>

<!--
**Do:** read the row aloud: the station's id, the date, the place, its height, its name, then the values, each followed by its flags.
**Say:** `"  204"` is that day's maximum temperature. Its unit is a tenth of a degree: 20.4 °C, by a rule NOAA writes down elsewhere, not in the row.
**If asked:** a comma inside quotation marks belongs to the field. Line 12 191 of the file, 123 characters.
(~1 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Mean Daily Maximum in **July** 2025

<div class="big">
  <b>24.7 °C</b>
  <span>mean daily maximum, Vilnius, July 2025, from 26 of 31 days</span>
</div>

<div class="note-text foot">Mean: the values added, divided by how many there are.</div>

<!--
**Ask:** what must be known so that two people get the same number from one file? Write the answers on the board under three words: which file, what is missing, which rule. Slides 42, 54 and 57 come back to them and slide 58 closes them.
**Say:** five days of July 2025 have an empty `TMAX` field: an empty field is this file's mark for "not measured".
**Say:** CERN's data centre keeps every file with its size in bytes and a checksum, a number computed from its bytes that shows whether a copy is the same file. Of a data file we ask one more thing: what is missing from it. This one: about 6 million bytes, as text; 5 days of July 2025 missing; no checksum given.
**Say:** what follows takes the missing days first and makes the mean without them; then come the bytes a file is made of.
(~2 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# A Blank Marks a Day Not **Measured**

```text
…,"VILNIUS, LH",,,,,,,"  127",",,S","  235","H,,S"
```

<div class="card card-primary pad-compact table-compact mt-sm">

| File | “Unknown” is written |
|--|--|
| This file | an empty field |
| NOAA's fixed-width form | `-9999` |
| Other files | `NA`, `-999` |

</div>

<div class="note-text mt-sm">The row of 3 July 2025: TMAX empty. No maximum on 3, 9, 10, 14 and 30 July. A mark: how a file writes “unknown”.</div>

<!--
**Say:** between two commas there is nothing: that is the mark. Every file has one; it is the first thing to look for.
**Do:** on the board, under "what is missing": 5 days of July 2025.
(~1.5 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Mean Daily Maximum of July 2025, Step by **Step**

<FormulaSteps steps="
  218 + 273 + … + 170 = 6428
  \frac{6428}{26} \approx 247.2
  \frac{247.2}{10} \approx 24.7 \text{ °C}
" />

<div class="note-text mt-md">26 values, in tenths of °C. 6428 over 26 is 6428 ÷ 26. ≈ is read “is about”.</div>

<!--
**Ask:** why by 26 and not by 31? Dividing by 31 would count the five blank days as 0.
**Say:** three steps: add the 26 values, divide by how many there are, divide by 10 for °C. The file states neither the 26 nor the 10: the 26 comes from its mark for a day not measured, the 10 from the unit in NOAA's rule.
**If asked:** four days of the same month, added by hand, are on slide 71. 6428 ÷ 26 = 247.23….
(~2 min)
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Mean with Each Step Left **Out**

<div class="note-text">Sum 6428, in tenths of °C, from 26 of 31 days.</div>

<TwoAnswers src="p01_july2025" class="fig-fill mt-sm" />

<!--
**Do:** opening state 24.7 °C.
**Ask:** divided by all 31 days: higher or lower, and by how much?
**Do:** press "all 31 days": the five blank days stand at 0 and the line drops to 20.7 °C. "then by 10": press "no": 207.4. Press "26 days measured": 247.2. Reset: 24.7 °C.
**Say:** four numbers from one file, and nothing in the file says which is right.
(~3 min)
-->

---
layout: section
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Information in **Bits**

What a file is made of: switches, patterns, numbers, characters.

<!--
**Say:** LHCb's 5 TB a second and the Vilnius file are counted in the same unit, the byte. This section builds it from a switch. Two words on the board need it: which file, which rule. Both are answered in the file's bytes, on slides 54 and 57.
(~0.5 min)
-->

---
hideInToc: true
class: fill
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# A Switch Has Two **States**

<img class="fig fig-fill" src="/figures/viz_p01_switch.svg">

<div class="note-text">A bit (binary digit): one switch, 0 or 1. It holds the answer to one yes-or-no question.</div>

<!--
**Say:** every file and every number in a computer is rows of such switches. Off is written 0, on is written 1. One switch can hold one answer, yes or no: that much information is one bit.
(~1 min)
-->

---
hideInToc: true
class: fill
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Patterns of One, Two and Three **Bulbs**

<div class="grid-3 gap-md mt-sm fig-fill">

<img v-click class="fig fig-fill" src="/figures/viz_p01_patterns_1.svg">

<img v-click class="fig fig-fill" src="/figures/viz_p01_patterns_2.svg">

<img v-click class="fig fig-fill" src="/figures/viz_p01_patterns_3.svg">

</div>

<!--
**Do:** two clicks: one bulb, 2 patterns; two bulbs, 4.
**Ask:** how many patterns with three bulbs? 8.
**Do:** the third click.
**Say:** the third bulb is off for the four old patterns and on for the same four again.
(~2 min)
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Each Added Bit Doubles the Number of **Patterns**

<div class="note-text">One more bit: every old pattern, with the new bit off and again with it on. 3 bits: 2 × 2 × 2 = 8.</div>

<Doublings src="p01_bits" :start="3" class="fig-fill mt-sm" />

<!--
**Do:** opening state: 3 bits, 8 patterns, too few for the 31 days of a month.
**Ask:** before each drag: enough? Answers: 4 bits no, 5 yes; 15 bits no, 16 yes.
**Do:** drag to 4: 16, too few.
**Do:** drag to 5: 32, enough.
**Do:** press "51 041 rows", the rows of the file; the room says when to stop.
**Do:** drag to 15: 32 768, too few.
**Do:** drag to 16: 65 536, enough. Reset: 3 bits.
**If asked:** 32 − 31 = 1 pattern unused; 65 536 − 51 041 = 14 495 unused.
**Say:** k bits give 2ᵏ patterns, 2 multiplied by itself k times: 2⁵ = 32, 2¹⁶ = 65 536.
**Say:** to give each thing its own pattern, keep doubling until the count is reached.
**Do:** one person thinks of a day of July. The room finds it with yes-or-no questions that halve the days left, the first one "after the 16th?": 31, 16, 8, 4, 2, 1.
**Say:** five answers at most, and 5 bits: the information that picks one day out of 31.
(~3.5 min)
-->

---
hideInToc: true
class: fill
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# A New Binary Place After the Last **Pattern**

<div class="grid-2 gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p01_new_place_decimal.svg">

<img v-click class="fig fig-fill" src="/figures/viz_p01_new_place_binary.svg">

</div>

<div class="note-text mt-sm">A new place is worth the number of patterns of the places to its right.</div>

<!--
**Say:** left, counting as we always do: one place writes ten numbers, 0 to 9; the next number, 10, needs a second place, and a 1 there is worth ten. Two places write a hundred, 0 to 99; the third is worth a hundred.
**Ask:** three bulbs write 0 to 7; what does 8 need? A fourth bulb: 1000.
**Do:** one click: the same with bulbs, the patterns of one, two and three bulbs in counting order. 8 needs a fourth bulb: 1000. It is worth 8, the patterns of the three to its right.
(~2 min)
-->

---
hideInToc: true
class: fill
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Eight Bits Are One **Byte**

<img class="fig fig-fill" src="/figures/viz_p01_place_values.svg">

<div class="note-text mt-sm">A byte: 8 bits, 256 patterns, the numbers 0 to 255.</div>

<!--
**Say:** eight places, each worth twice the place to its right, up to 128. To read a byte, add the places whose bulb is on: 4 + 1 = 5, 64 + 1 = 65.
**Say:** the other way round, 26, the days of July 2025 with a maximum: take the largest place that fits. 26 − 16 = 10, then 10 − 8 = 2, then 2 − 2 = 0: 00011010.
**Say:** a file's size is counted in bytes. The 16 bits that number the file's 51 041 rows are two bytes.
(~1.5 min)
-->

---
hideInToc: true
class: room
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Eight Volunteers Show One **Byte**

<div class="note-text">Cards 128 to 1 from the room's left; an arm up is 1.</div>

<div class="card card-primary pad-compact table-compact mt-md">

| Number | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|--|--|--|--|--|--|--|--|--|
| 5 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| 65 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |

</div>

<!--
**Props:** eight A4 cards: 128, 64, 32, 16, 8, 4, 2, 1, in large digits.
**Do:** eight volunteers stand in a row, cards 128 to 1 from the room's left. Call the numbers 0 to 5, one every few seconds.
**Do:** ask for 31, the days of July, and let the row work it out: 16 + 8 + 4 + 2 + 1, `00011111`.
**Do:** the row shows 65, as in the table; write `01000001 = 65` on the board and leave it there.
**Ask:** the row shows 65. Every arm changes, up to down and down to up: which number now? 190, that is 255 − 65.
**If asked:** with fewer than eight volunteers: four, cards 8 … 1, count 0 to 5, then 9.
(~4 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# ASCII: a Number for Each **Character**

<div class="card card-primary pad-compact table-compact mt-md">

| Character | space | `"` | `,` | `0` | `2` | `4` | `A` | `H` | `L` |
|--|--|--|--|--|--|--|--|--|--|
| Number | 32 | 34 | 44 | 48 | 50 | 52 | 65 | 72 | 76 |
| Hex | 20 | 22 | 2C | 30 | 32 | 34 | 41 | 48 | 4C |

</div>

<div class="note-text mt-md">ASCII: 7 bits, the numbers 0 to 127. Above: nine of the characters of one row of the Vilnius file.</div>

<!--
**Say:** a table agreed in 1963 turns numbers into characters. The character `2` is the number 50, not the number 2.
**Say:** the row "Hex" writes the same numbers with sixteen digits, 0 to 9 and A to F: a byte is always two of them, as every view of a file's bytes shows it. 41 is 4 × 16 + 1 = 65.
**Ask:** which character is the 65 on the board? A.
(~2.5 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Two Bytes of the File, Read with the ASCII **Table**

<QuickCheck>
<template #task>

Bytes 2 and 3 of the row are `4C 48`. Read them as characters.

</template>
<template #answer>

`L` (76) and `H` (72): the start of `LH000026730`.

</template>
</QuickCheck>

<!--
Skip if late.
**Do:** give the room a minute with the table of the slide before, then show the answer.
**Say:** byte 1 is `22`, the quotation mark the row starts with.
(~3 min)
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# One Line of the File, Byte by **Byte**

<div class="note-text">The characters <code>204</code> are the bytes <code>32 30 34</code>. That they mean 20.4 °C is not in the file.</div>

<TextBytes mode="line" src="p01_lines" line="1915-07-31" :mark="[83, 89]" checksum-label="checksum (the last byte of the sum)" class="fig-fill mt-sm" />

<!--
**Say:** 123 characters and the line end, 124 bytes; the `TMAX` field `"  204"` is `22 20 20 32 30 34 22`.
**Say:** a checksum is one number computed from all the bytes of a file. Here the bytes are added, the line end too: 5847. That needs two bytes: 5847 = 22 × 256 + 215, hex `16 D7`. The last byte is kept: `D7`, which is 13 × 16 + 7 = 215.
**Ask:** one digit of the file is damaged, 204 becomes 205: does the checksum notice?
**Do:** press "204 → 205": checksum 216, it does. Reset.
**Ask:** and if two digits change places, 240 for 204?
**Do:** type 240: the sum is 5847 again, checksum 215. It does not notice. Reset.
**Say:** a sum does not depend on the order. The checksums used for real files do, so they notice this too.
**Say:** a file is bytes, plus a rule kept somewhere else: on the board, "which rule".
**If asked:** with `205` the sum is 5848, hex `16 D8`. The last cell, `0A`, is the line end: a byte of the file like any other, so it is in the sum.
(~3 min)
-->

---
class: fill
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Mariner 4: Coloured by Hand from 40 000 **Numbers**

<img class="fig fig-fill" src="/figures/photo_p01_mariner4_hand_coloured.jpg">

<div class="note-text">14–15 July 1965: 200 × 200 numbers per picture, a pastel shade for each. Photo: NASA/JPL-Caltech/Dan Goods.</div>

<!--
**Say:** the same in 1965: numbers, and the key to read them kept beside them.
**Say:** Mariner 4 flew past Mars and sent 21 pictures and part of a 22nd as numbers. The numbers arrived before the computer could draw them; Richard Grumm's team at JPL printed them on strips and coloured them by a key from each number to a pastel shade.
**If asked:** sources: NASA's NSSDC page of Mariner 4; Scientific American, "First View of Mars Was a Paint-by-Numbers"; Caltech magazine, "A Planet Painted by Hand".
(~2 min)
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Mariner 4's Numbers, Coloured by a **Key**

<div class="note-text">Numbers read from NASA's digital copy of the first picture (PIA14032): 0 to 63, dark high.</div>

<MarinerKey src="p01_mariner4" class="fig-fill mt-sm" />

<!--
**Do:** opening state: 625 numbers, no key.
**Ask:** what is in the picture? Nobody can tell from the numbers alone.
**Do:** press "1965 key", six crayons after the key of 1965; the bright edge of Mars and dark space.
**Do:** press "wrong key": the crayons reversed, a negative.
**Do:** drag the band width to 1: only 63 to 58 coloured.
**Say:** so far only the key was changed. It is not in the numbers: in 1965 it was a sheet of paper beside them.
**Do:** press "50 × 50": 2500 numbers of the same picture, the same key, a finer picture. Reset.
**If asked:** the 1965 key: six crayons of 9 numbers each, 0 to 9 left uncoloured. The camera's own numbers are archived at NASA, not handed out; these are read from NASA's digital copy, its greys written as 0 to 63. The 1965 key listed its bands in the camera's own numbers, 50–45 down to 25–20.
(~3 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Size of the Vilnius File in **Bytes**

<div class="big words">
  <b v-click>6 119 696 bytes</b>
  <span>LH000026730.csv, fetched 17 December 2026</span>
</div>

<div class="note-text foot">From one row of 124 bytes: 51 041 × 124 ≈ 6.3 million.</div>

<!--
**Ask:** the line of slide 54 has 124 bytes, and 51 041 such rows make 6.3 million. The file has 6.1 million: what is different in the other rows? Many have more empty fields than that one, so a row has 120 bytes on average, 3% less.
**Do:** click: the exact size, 6 119 696.
**Say:** about 6.1 MB, a megabyte being a million bytes. The file is plain ASCII, no byte above 7F, so each character is one byte: 51 041 rows, the line of column names, and 51 042 line ends, each the byte `0A`.
**Say:** LHCb read out as many bytes in 1.2 millionths of a second; this file took 145 years of daily weather.
**If asked:** 6 119 696 ÷ 5 TB a second ≈ 1.2 µs.
**Say:** that is the first of the three words on the board, which file: its name, its date and its size. Whether a copy is the same file needs a checksum; what is missing was read by the file's rule, on slide 42.
(~2.5 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# What Goes with the **Number** 24.7 °C

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **The number**

24.7 °C

</div>

<div v-click="1" class="card card-primary pad-compact">

## **How far off it could be**

23.5 to 25.3 °C, if the blank days were within 17.0 to 28.2 °C

</div>

<div v-click="3" class="card card-primary pad-compact">

## **How it was made**

`LH000026730.csv`, 17 December 2026; ÷ 10; 26 days

</div>

</div>

<div v-click="1" class="mt-md">

<FormulaSteps at="2" steps="
  \text{blank days at 17.0 °C: } \frac{6428 + 5 \times 170}{31 \times 10} \approx 23.5
  \text{blank days at 28.2 °C: } \frac{6428 + 5 \times 282}{31 \times 10} \approx 25.3
" />

</div>

<!--
**Ask:** the five blank days had some temperature. How far could they move the mean? Guess before the click.
**Do:** click, the second card, with the sum for five days as cold as the coldest: 7278 ÷ 310. Click, for five as warm as the warmest: 7838 ÷ 310. 310 is 31 days × 10 for the tenths.
**Say:** the file has no maximum for the five blank days. If none of them was colder than the coldest measured day of the month, 17.0 °C, or warmer than the warmest, 28.2 °C, the mean of all 31 days lies between 23.5 and 25.3 °C.
**Do:** back to the board's answers of slide 41: each belongs in the third card. Click: what is still missing from them?
**Say:** a result is a number with these two beside it: with the third card another person gets 24.7 again; with the second they know how far the five missing days could move it.
**Say:** the range covers the blank days only. How well the thermometer measured is not in the file.
**If asked:** it is an "if": a blank day may have been colder than 17.0 °C. Slides 89 and 90 work out the two ends.
(~2.5 min)
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# **Recap**

<div class="card card-primary pad-compact table-compact mt-md">

| Part | You can now |
|--|--|
| CERN | follow a crossing to a result that others can repeat |
| Course | name the four aims and what is handed in |
| File | read a CSV row; make a mean by its rule |
| Bits | count patterns by doubling; read a byte |
| Characters | read bytes as ASCII; find the rule beside them |

</div>

<!--
**Say:** back to the board. Two people get the same 24.7 from this file only with its rule: `TMAX` is in tenths of a degree, the five days of July 2025 with an empty field are left out, and it is this file, 6 119 696 bytes, fetched 17 December 2026. The unit, and the rule to leave the blanks out, are not in the bytes: they are kept beside the file, as Mariner 4's key was.
**Say:** and the question of slide 1, how people come to rely on one measurement: another tool gives it again, a program makes it, another person gets it, and the files and their rule are kept. The peaks of slide 22 can be drawn again in this way, and 24.7 °C worked out again.
**Say:** the next lecture: how a machine holds a number such as 24.7 in its bits.
(~1.5 min)
-->

---
layout: section
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# For the **Curious**

Derivations and second examples, for after the lecture.

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Repeated Doubling, Written as a **Power**

<FormulaSteps steps="
  2 \times 2 \times 2 = 8
  2^{3} = 8
  2^{8} = 256
  2^{k} \; \text{patterns}
" />

<div class="note-text mt-md">2<sup>k</sup>, read “two to the k”: k bits have 2<sup>k</sup> patterns.</div>

<!--
**Say:** the small raised number counts the twos that are multiplied. k is how many bits.
**If asked:** 2⁰ = 1: no switch, one pattern.
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Switch the Bits of One Byte and Read the **Number**

<div class="note-text">A lit bulb adds its place to the number.</div>

<BitBulbs readouts="binary,decimal" class="fig-fill mt-sm" />

<!--
**Ask:** before each press: what number? The answer is on its Do line.
**Do:** click the bulbs 4, 2 and 1: 7.
**Do:** press "+1": 8.
**Do:** click 16, 4, 2 and 1: 31, the days of July.
**Do:** press "+1": 32.
**Do:** press "16 bits": 65 536 patterns.
**Do:** press "32 bits": 4 294 967 296 patterns. Reset.
**Say:** the readout writes 2⁸ for eight twos multiplied, 2 × 2 × … × 2 = 256; 2¹⁶ is sixteen of them.
**Say:** a new bulb each time all those to its right are on.
**If asked:** 8 is `00001000`, 31 is `00011111`, 32 is `00100000`; from 16 to 32 bits are sixteen more doublings.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Bits That Number the Days of a **Year**

<QuickCheck>
<template #task>

A leap year: 366 days. The fewest bits that give each day its own pattern.

</template>
<template #answer>

9 bits: 2⁸ = 256 too few, 2⁹ = 512 enough.

</template>
</QuickCheck>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Hexadecimal: One Digit for Four **Bits**

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-snug table-compact">

| Decimal | Binary | Hex |
|--|--|--|
| 0 | 0000 | 0 |
| 1 | 0001 | 1 |
| 2 | 0010 | 2 |
| 3 | 0011 | 3 |
| 4 | 0100 | 4 |
| 5 | 0101 | 5 |
| 6 | 0110 | 6 |
| 7 | 0111 | 7 |

</div>

<div class="card card-primary pad-snug table-compact">

| Decimal | Binary | Hex |
|--|--|--|
| 8 | 1000 | 8 |
| 9 | 1001 | 9 |
| 10 | 1010 | A |
| 11 | 1011 | B |
| 12 | 1100 | C |
| 13 | 1101 | D |
| 14 | 1110 | E |
| 15 | 1111 | F |

</div>

</div>

<div class="note-text mt-sm"><code>0100 0001</code> is written <code>41</code>: 4 × 16 + 1 = 65.</div>

<!--
**Say:** sixteen digits, 0 to 9 and A to F. A byte is always two hex digits, the first worth sixteen times the second; every view of a file's bytes writes them so.
**Ask:** `1100`? C, which is 12.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Unicode and UTF-8: the Letters Beyond **ASCII**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

## **Unicode: a number for every character**

| Character | Code point |
|--|--|
| `A` | U+0041 |
| `Š` | U+0160 |
| `°` | U+00B0 |

</div>

<div class="card card-primary pad-compact table-compact">

## **UTF-8: the bytes of a code point**

| Character | Bytes |
|--|--|
| `A` | `41` |
| `Š` | `C5 A0` |
| `°` | `C2 B0` |

</div>

</div>

<div class="note-text mt-md">A character encoding: the table from characters to bytes.</div>

<!--
**Say:** ASCII has no Š. Unicode numbers every letter of every script: its number is the code point, written U+ and at least four hex digits. UTF-8 writes the ASCII characters in one byte, as before, and the others in two to four.
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Vilnius and Šiauliai as **Bytes**

<div class="note-text"><code>Vilnius</code>: 7 characters, 7 bytes. <code>Šiauliai</code>: 8 characters, 9 bytes.</div>

<TextBytes text="Vilnius" class="fig-fill mt-sm" />

<!--
**Do:** opening state `Vilnius`: `56 69 6C 6E 69 75 73`, 7 characters, 7 bytes. Press "Šiauliai": `C5 A0 69 61 75 6C 69 61 69`, 8 characters, 9 bytes, `Š` over two byte cells. Press "Windows-1257": the first two bytes show `Å` and a no-break space, 9 characters. Press "UTF-8". Reset.
**Say:** the bytes did not change, the table did.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Bytes Read by the Wrong **Table**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact table-compact">

## **UTF-8 bytes, read as Windows-1257**

| Written | Shown |
|--|--|
| `Šiauliai` | `Å iauliai` |
| `°C` | `Ā°C` |

</div>

<div class="card card-primary pad-compact table-compact">

## **NOAA's station list: ASCII only**

| Line | Station |
|--|--|
| 41 641 | `SIAULIAI` |
| 41 642 | `PANEVEZYS` |
| 41 657 | `VARENA` |

</div>

</div>

<div class="note-text mt-md">The bytes are right; the file is opened again with the right table. NOAA's list: 133 041 lines, no byte above 7F.</div>

<!--
**Say:** a file does not say which table wrote it. NOAA avoids the question and loses the letters.
**If asked:** Windows-1257 is the one-byte table for the Baltic languages; in it Š is `D0`.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# One Row of July 2025, Field by **Field**

```text
"LH000026730","2025-07-02","54.6331","25.1","156.0","VILNIUS, LH",,,,,"  273",",,S","  126",",,S","  208","H,,S"
```

<div class="card card-primary pad-compact table-compact mt-sm">

| Column | In the row |
|--|--|
| `DATE` | `2025-07-02` |
| `PRCP`, `SNWD` | empty |
| `TMAX` | `  273` |
| `TMAX_ATTRIBUTES` | `,,S` |
| `TMIN` | `  126` |
| `TAVG` | `  208` |

</div>

<div class="note-text mt-sm">CSV: one row (here a day) per line; a column is the same field of every row, named on line 1.</div>

<!--
**Say:** line 50 989 of the file. The first six fields, station to name, are the same on every row.
**Ask:** how warm was it that day? Collect "273" and "27.3" without settling it; the answer, 27.3 °C, needs the unit of the next slide.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Unit of `TMAX` Is Written in NOAA's **Readme**

<div class="card card-primary pad-compact mt-md">

```text
TMAX = Maximum temperature (tenths of degrees C)
```

</div>

<FormulaSteps class="mt-md" steps="
  273 \div 10 = 27.3 \text{ °C}
" />

<div class="note-text mt-md">As °C, 170 to 282 is above boiling; as tenths, 17.0 to 28.2 °C. Unit: what one step is worth.</div>

<!--
**Say:** the rule lives at another address than the file: NOAA's readme, section III. The values confirm it: no afternoon in Vilnius reaches 170 °C.
**If asked:** tenths let NOAA store whole numbers.
**If asked:** the rule is in two places: the units and the flag letters in section III of `readme.txt`, written for another layout of the same record; the order of the three flags in the PDF of the file's own folder, section B.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# 26 of 31 Days, Written as a **Share**

<div class="grid-side gap-md mt-sm">

<img class="fig fig-fill" src="/figures/viz_p01_share_days.svg">

<FormulaSteps steps="
  26 \div 31
  = \frac{26}{31}
  \approx 0.84
  = 84\%
" />

</div>

<div class="note-text mt-sm">A share: the part divided by the whole. 26 over 31 is 26 ÷ 31. ≈ is read “is about”: 0.8387… rounded.</div>

<!--
**Say:** the bar is ÷ with the two numbers where its dots were: the part on top, the whole underneath; read "26 over 31". A share always lies between 0 and 1; 84% is 84 of every 100.
**Ask:** the share of days without a maximum? 5 ÷ 31 ≈ 0.16.
-->

---
class: fill
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Mean of Four Days, by **Hand**

<div class="grid-side gap-md mt-sm fig-fill">

<img class="fig fig-fill" src="/figures/viz_p01_mean_four.svg">

<FormulaSteps steps="
  218 + 273 = 491
  491 + 229 = 720
  720 + 219 = 939
  \frac{939}{4} = 234.75
  \frac{234.75}{10} \approx 23.5 \text{ °C}
" />

</div>

<div class="note-text mt-sm">1 to 5 July 2025, day 3 blank. Add the values, divide by how many there are, then by 10 for °C.</div>

<!--
**Say:** the mean is the level all bars would have if they shared their heights evenly. It must lie between the smallest and the largest, 218 and 273. 23.475 is written 23.5, to one decimal.
**Ask:** why 4 and not 5? Divided by 5 it gives 187.8, which is 18.8 °C.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# What Each Reading of the File Gives for the **Mean**

<div class="card card-primary pad-compact table-compact mt-md">

| Divided by 10 | Blank days | Mean |
|--|--|--|
| yes | left out | **24.7 °C** |
| yes | counted as 0 | 20.7 °C |
| no | left out | 247.2 |
| no | counted as 0 | 207.4 |

</div>

<div class="note-text mt-md">With the column <code>TAVG</code> taken for <code>TMAX</code>: 18.9 °C.</div>

<!--
**Say:** 247.2 and 207.4 are caught at a glance. 20.7 and 18.9 look like July in Vilnius: only the count of days and the name of the column catch them.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Three Flags After Each **Value**

<div class="card card-primary pad-compact table-compact mt-sm">

| Attributes | Measurement | Quality | Source |
|--|--|--|--|
| `,,S` of `TMAX` | empty | empty | `S` |
| `H,,S` of `TAVG` | `H` | empty | `S` |

</div>

<div class="grid-2 gap-md mt-sm">

<div class="card card-primary pad-compact table-compact">

| Quality flag | Maxima |
|--|--|
| empty (passed) | 42 439 |
| `I` | 210 |
| `D` | 62 |
| `N` | 6 |
| `X` | 2 |

</div>

<div class="card card-primary pad-compact table-compact">

| Source flag | Maxima |
|--|--|
| `r` | 26 989 |
| `E` | 11 675 |
| `S` | 4 055 |

</div>

</div>

<div class="note-text mt-sm">The quality flag: the second place. Empty: the value passed NOAA's checks.</div>

<!--
**Say:** three places, separated by commas, each may be empty. A flag is found by its place between the commas, never by counting characters: `,,S` has 3 characters, `H,,S` has 4.
**If asked:** `I` failed the internal consistency check, `D` the duplicate check, `N` the naught check, `X` the bounds check; `r` is the All-Russian institute's archive, `E` the European Climate Assessment, `S` the Global Summary of the Day; `H` on a mean says it is the average of hourly values. No maximum in this file has a measurement flag; 11 635 daily means have `H`.
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Two Maxima That Failed the Bounds **Check**

<div class="note-text">10 July 1904: <code>TMAX</code> <code> 1680</code>, flags <code>,X,E</code>: 168.0 °C. 27 August 1911: <code> 1980</code>, <code>,X,E</code>.</div>

<TwoAnswers src="p01_flagged_months" flags class="fig-fill mt-sm" />

<!--
**Say:** NOAA does not delete a doubtful value; it marks it, with an X in the second place, and leaves the choice to the reader.
**Do:** opening state July 1904, every value in: 23.9 °C from 31 days. **Ask:** a believable July? Yes, it looks like one; July 2025 gave 24.7. Press "left out": 19.1 °C from 30 days. Press "August 1911": 23.0 °C from 29 days. Press "left in": 28.8 °C from 30. Reset.
**Say:** one day in 31 moved the mean from 19.1 to 23.9 °C, and 23.9 looks like a July: only the X catches it.
**If asked:** 19.1 °C is ordinary for those years: with flagged values left out, the July means of 1900 to 1913 run from 18.5 °C (1902) to 24.3 °C (1901). The minima of the two days were 11.0 and 15.5 °C. What was meant is not known. The highest maximum without a flag is 35.4 °C, 13 July 1959.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Share of Maxima with a Quality **Flag**

<QuickCheck>
<template #task>

280 of the 42 719 maxima carry a quality flag. Give the share.

</template>
<template #answer>

280 ÷ 42 719 ≈ 0.0066, 0.66%: 1 value in 153.

</template>
</QuickCheck>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Kinds of **Variables**

<div class="card card-primary pad-compact table-compact mt-md">

| Kind | In this file | A mean? |
|--|--|--|
| continuous | `TMAX`, 20.4 °C | yes |
| discrete (a count) | days measured, 26 | yes |
| nominal (a label) | `STATION`, source flag | no: counted |
| a time | `DATE` | no: put in order |

</div>

<div class="note-text mt-md">A variable: what one column records. <code>LH000026730</code> is a label, not a number.</div>

<!--
**Ask:** which kind is a postcode? A label: its digits are not a quantity.
**Say:** the kind decides which summary and which picture make sense.
**If asked:** a ranked kind, such as a grade, is called ordinal; this file has none.
-->

---
hideInToc: true
class: fill
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# An LLM Continues a **Text**

<img class="fig fig-fill" src="/figures/viz_p01_next_piece.svg">

<div class="note-text">A large language model (LLM): next-piece prediction, learned from a very large text. The prompt: the text it is given.</div>

<!--
**Say:** it writes one piece at a time, each chosen as a likely continuation of everything before it; the piece is added to the text and the model is asked again.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# How an Answer About a File Is **Made**

<div class="card card-primary pad-compact table-compact mt-md">

| The tool | It used | Seen in | Ask for |
|--|--|--|--|
| answered from memory | none of the file | 1 run, no file given | – |
| read pasted lines | those lines only | not tried | the rows read |
| ran code | the whole file | 6 runs, the file given | the code |

</div>

<!--
**Say:** which of the three happened is the first thing to find out. On 21 December 2026 Claude, told to answer as a chat assistant, was given this file in six new sessions: all six ran code on the whole file, so the arithmetic was Python's. On 22 December one session was asked about two other temperature records with no file: it answered from memory. Pasted lines were not tried.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# What Three LLM **Runs** Did with This **File**

<div class="card card-primary pad-compact mt-md">

| Seen | Asked | Answer |
|--|--|--|
| no file given | how much two published temperature records differ in 2024; no file given | numbers from memory, no code |
| three runs, three counts | “Plot the distribution of the daily maximum temperature”; this file, three runs | 42 439 maxima: none flagged<br>42 717, same model: `X` left out<br>42 661, smaller model: own rules |
| a check read from the wrong place | the mean maximum of July 2025; this file | “none of the recorded values carries a quality flag”: true, but read from the wrong place |

</div>

<div class="note-text mt-md">Runs of 21 and 22 December 2026. The file has 42 719 maxima.</div>

<!--
**Say:** each row is what was seen on 21 or 22 December 2026, not a rule about every model. First: one session, no file given; it said itself that the numbers were from memory. With the two files given, three sessions read them.
**Say:** second: one question, three new sessions, three rules for what to leave out. The first two are one model, and they already differ: every flagged value left out, or only the two marked `X`. The third is a smaller model; its rule: a maximum below the day's minimum, or outside −40 to 40 °C.
**Say:** third: one run of three, the smaller model's. The sentence happens to be true, 0 of 26 are flagged, but it was read from the first place, which is empty for all 42 719 maxima, instead of the second. So it checked nothing.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Same Question, Written as a **Specification**

<div class="card card-primary pad-compact">

## **As asked**

```text
What was the mean maximum temperature in July 2025?
```

</div>

<div v-click class="card card-primary pad-compact mt-sm">

## **As a specification**

```text
LH000026730.csv, NOAA GHCN-Daily: one row per day.
TMAX is in tenths of °C; an empty TMAX was not measured.
The second comma-separated field of TMAX_ATTRIBUTES is a quality flag (empty = passed).
Mean TMAX of July 2025 in °C, flagged and empty values left out.
Report the days used, the days left out, and the code.
```

</div>

<div class="note-text mt-sm">A specification: the question with the rule of the file written into it.</div>

<!--
**Say:** the second prompt is the rule of the file, written down. Whatever the first leaves open, the model fills with what is likely in general.
**Ask:** which three facts of the last half hour are in it? The unit, the mark, the quality flag.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Machine's Mean Beside the Hand **Mean**

<MachineCheck
  asked="What was the mean maximum temperature in July 2025?"
  tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
  date="21 December 2026"
  ran="yes, in all three"
  hand="24.7 °C, from 26 of 31 days, 0 flagged"
  machine="24.7 °C in all three, from 26 days; the 5 blank days named and left out"
/>

<!--
**Do:** read the machine's row aloud before the hand's.
**Ask:** which of the numbers of the table of four readings is this? 24.7: the tenths and the blanks were both handled.
**Say:** all three runs used code on the whole file, divided by 10 and left the five blank days out. Two, of one model, said nothing about quality flags; the third, a smaller model, checked them, at the wrong place. The full prompts, code and answers are written down with the date.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Checks of the Machine's **Number**

<MachineCheck part="check"
  verify="the days used; the quality flag, second place"
  validate="15–35 °C for July; 26 days for a month of 31">

| Kind | Check | By hand | The machine |
|--|--|--|--|
| verification | days used | 26 of 31 | 26 of 31, three |
| verification | quality flag, second place | 0 of 26 | 2 unchecked, 1 read the first place |
| validation | July afternoon, 15–35 °C | 24.7 °C | 24.7 °C, three of three |
| validation | 26 days for a month of 31 | 5 blank | 5 blank, named and left out, three |
| | as a specification | 24.7 °C | 24.72 °C, three of three |

</MachineCheck>

<div class="note-text mt-sm">A machine check: the number by hand, the machine's number, and the check that tells them apart.</div>

<!--
**Say:** two kinds of check. Verification sets the result against its specification: were the steps done as written? The specification is ours, the rule of the file from two slides back, whether or not the machine was given it. The days were counted, 26; the flag has its place, the second.
**Say:** validation sets the specification against the question: is the mean of 26 measured days the mean maximum of the month, and is 24.7 °C possible for July afternoons in Vilnius? The fourth row is open: nobody has said how far five blank days can move it.
**If asked:** why is the range validation, if it catches tenths read as degrees? The range is in no file: it is what is known of July here. A check is named by what the number is compared with, not by the mistake it catches.
**Say:** here the tool was right, and the checks are how we know. One run read the quality flag from the first place, which is empty for every maximum of this file: a step done wrong that the number did not show.
**Say:** asked as a specification, all three reported 26 days used, 5 left out, 0 flagged, the flag read at the second place.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Course's Rules for **LLMs**

<div class="card card-primary pad-compact table-compact mt-md">

| Rule | In practice |
|--|--|
| use them | seminars and project |
| say where | `AI_USE.md`: predicted, verified, validated |
| you answer for it | any number, any line |
| the method | the code, never chat |
| keep out | personal data, grades, keys |

</div>

<div class="note-text mt-md"><code>AI_USE.md</code>: a file of the project; one entry per result, the tool named first.</div>

<!--
**Say:** `AI_USE.md` is read for its checks, not for how little the tool was used. A result its author cannot explain does not count. Free tools are enough; a key or a password is never committed.
-->

---
hideInToc: true
class: cern
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# What CERN Open Data Record 328 **Carries**

<div class="card card-primary pad-compact table-compact mt-sm">

| A record carries | Record 328 | The Vilnius file |
|--|--|--|
| title | ATLAS Higgs challenge, 2014 | GHCN-Daily `LH000026730` |
| identifier | DOI `10.7483/OPENDATA.ATLAS.ZBP2.M5T8` | DOI `10.7289/V5D21VHZ` |
| licence | CC0 | none named, not CC0 |
| file | 65 630 848 bytes | 6 119 696 bytes |
| checksum | `adler32:e4717bbe` | none given |
| description | on its page | at two other addresses |

</div>

<div class="note-text mt-sm">Provenance: where a file came from. DOI: an identifier that stays valid. opendata.cern.ch/record/328</div>

<!--
**Say:** read the record before the data. A DOI keeps working when the portal moves. The checksum is the number of the line read byte by byte, made by a better rule: it says whether my copy is the file the record means; the file downloaded on 17 December 2026 gives `e4717bbe`.
**If slide 54 was skipped:** a checksum is one number computed from all the bytes of a file.
**If asked:** the record's full title is "Dataset from the ATLAS Higgs Boson Machine Learning Challenge 2014"; the Vilnius file's DOI names the whole data set, not this station.
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Checksums of One Line of Record **328**

<div class="note-text">Line 2 of the file, EventId 100000. The record's <code>adler32:e4717bbe</code> covers all 65 630 848 bytes.</div>

<TextBytes mode="line" src="p01_record328" line="line2" digest="adler32,sha256" checksum-label="its last byte, hex" class="fig-fill mt-sm" />

<!--
**Do:** opening state: 235 bytes, adler32 `1d042e11`. Press "138.47 → 138.48": one byte, `37` to `38`; adler32 `1de32e12`, and 61 of the 64 hex digits of SHA-256 change. Reset.
**Say:** adler32 is quick and the record's own; SHA-256 is the one to trust when a copy must be the file. A copy that gives `e4717bbe` for the whole download is the file the record names.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Open-Data **Licences**

<div class="grid-2 gap-md mt-md">

<div class="card card-primary pad-compact">

## **CC0, public domain**

No conditions (record 328).

</div>

<div class="card card-primary pad-compact">

## **CC BY**

Credit the source.

</div>

<div class="card card-primary pad-compact">

## **CC BY-SA, ODbL**

Derivatives stay open.

</div>

<div class="card card-primary pad-compact">

## **No licence named, not CC0**

Maker's terms: Vilnius asks a citation.

</div>

</div>

<div class="note-text mt-md">Licence: what may be done with a file.</div>

<!--
**Say:** the licence is checked before a file, or a table made from it, is put online, the project's repository included.
**If asked:** NOAA's record asks for the citation "Menne et al. (2012), doi:10.7289/V5D21VHZ" with the access date and says "In most cases, electronic downloads of the data are free."; it names no licence and is not CC0. Record 328 is CC0 and still asks that its DOI be cited.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Record 328 Writes −999.0 Where a Column Is **Undefined**

```text
EventId,DER_mass_MMC,DER_deltaeta_jet_jet,PRI_jet_num
100000,138.47,0.91,2
100001,160.937,-999.0,1
100002,-999.0,-999.0,1
```

<div class="note-text mt-md"><code>DER_deltaeta_jet_jet</code>, the separation of two jets: −999.0 on 580 253 of 818 238 rows, a share of 0.71.</div>

<!--
**Say:** 4 of the 35 columns of simulated ATLAS collisions. The Vilnius file leaves a field empty when nothing was measured. This file writes a number, and for another reason: a collision with one jet has no separation between two. A mean with the marks in it would be mostly marks.
**If asked:** the record's page calls ten columns "undefined" and does not write −999.0; the number is in the challenge's documentation, record 329: "their value is −999.0, which is outside the normal range of all variables".
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# A Mean with the Mark Read as a **Number**

<QuickCheck>
<template #task>

`DER_mass_MMC`: 138.47, 160.937, −999.0. The mean without the mark, and with it read as a number.

</template>
<template #answer>

299.407 ÷ 2 ≈ 149.7; (299.407 − 999.0) ÷ 3 ≈ −233.2.

</template>
</QuickCheck>

---
class: fill
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# How Far Five Blank Days Can Move the **Mean**

<div class="grid-side gap-md mt-sm fig-fill">

<div>
<img v-if="$clicks < 2" class="fig fig-fill" src="/figures/viz_p01_blank_days_170.svg">
<img v-else class="fig fig-fill" src="/figures/viz_p01_blank_days_282.svg">
</div>

<FormulaSteps steps="
  \frac{6428 + 850}{31} \approx 234.8
  \frac{234.8}{10} \approx 23.5 \text{ °C}
  \frac{6428 + 1410}{31} \approx 252.8
  \frac{252.8}{10} \approx 25.3 \text{ °C}
" />

</div>

<div class="note-text mt-sm">Five days at 17.0 °C, the month's lowest maximum: 5 × 170 = 850. At 28.2 °C, its highest: 5 × 282 = 1410.</div>

<!--
**Say:** nobody knows the five maxima. Suppose none was colder than the coldest measured day or warmer than the warmest: then the mean of all 31 days lies between these two numbers.
**If asked:** it is an "if": a blank day may have been colder than 17.0 °C.
-->

---
hideInToc: true
class: demo
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Mean as the Blank Days Take Each **Value**

<div class="note-text">Mean of 31 days: 23.5 °C at 17.0, 25.3 °C at 28.2.</div>

<TwoAnswers src="p01_july2025" blanks class="fig-fill mt-sm" />

<!--
**Do:** opening state 17.0 °C: 6428 + 5 × 170 = 7278, 23.5 °C. Press the stop 28.2 under the slider: 7838, 25.3 °C. Press the stop 24.7: 7663, 24.7 °C, the mean of the 26 measured days. Reset.
**Say:** whatever the five days were, inside the month's own range, the mean stays between 23.5 and 25.3 °C.
**If asked:** the range is not even on both sides of 24.7 (1.2 below, 0.6 above), because 17.0 is further from 24.7 than 28.2 is.
-->

---
hideInToc: true
class: fill
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# ATLAS and CMS Measure One Mass **Independently**

<img class="fig fig-fill" src="/figures/viz_p01_two_masses.svg">

<div class="note-text">2012: two detectors, two teams, two sets of code. A bar: mass minus and plus that part. GeV: a unit of mass.</div>

<!--
**Say:** July 2012: two results, each a number and how far off it could be, in GeV, the unit used for the mass of particles. Two detectors, two teams of about 2900 authors each, two sets of code at one collider: a second answer, made without looking at the first.
**Say:** each paper names two parts. One comes from how many collisions were counted, and more data make it smaller; the other from the method, such as the detector's energy scale. They stand side by side, as printed: nothing is added up.
**Ask:** 0.7 GeV apart: do the two disagree? The bars overlap: ATLAS's begin at 125.6, CMS's end at 125.7 and 125.8. So these numbers do not show a disagreement; the rule that decides it is part of the uncertainty of a measurement. A bar is not a wall: the true mass may lie outside it.
**If asked:** ATLAS 126.0 ± 0.4 (stat) ± 0.4 (sys) GeV, Phys. Lett. B 716 (2012) 1–29; CMS 125.3 ± 0.4 (stat.) ± 0.5 (syst.) GeV, Phys. Lett. B 716 (2012) 30–61; both submitted on 31 July 2012. In 2015 the two together gave 125.09 ± 0.21 ± 0.11 GeV (Phys. Rev. Lett. 114, 191803), 0.9 below the ATLAS number of 2012: outside both of its bars.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Result for **July** 2025 and How It Was **Made**

<div class="card card-primary pad-compact mt-sm">

## **24.7 °C**

26 of 31 days, none flagged; 23.5 to 25.3 °C as the blank days allow.

```text
TMAX ÷ 10, blanks left out, LH000026730.csv fetched 17 December 2026
```

</div>

<TextBytes text="24.7" static class="mt-md" />

<!--
**Ask:** the opening question again: what must be known so that two people get the same number? The unit, the mark, the flags, the file and its date.
**Say:** written into a file, the result is characters and bytes again: `32 34 2E 37`. With "26 of 31" beside it a reader can tell 24.7 from 20.7.
**Say:** a number is text in a file and bits in a machine; how a machine holds 24.7 in its bits is the course's next step.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# `A` and `a` Differ in One **Bit**

<BitBulbs static :start="65" readouts="binary,decimal,hex,character" class="mt-md" />

<BitBulbs static :start="97" :accent="32" readouts="binary,decimal,hex,character" class="mt-md" />

<div class="note-text mt-md">The room's byte, read as a character; one more bulb, 32, makes the small letter.</div>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# How UTF-8 Packs a Code **Point**

```text {1|2|3|4|5}
Š = U+0160 = 1 0110 0000
as 11 bits:  00101 100000
pattern:     110xxxxx 10xxxxxx
filled:      11000101 10100000
hex:         C5 A0
```

<div class="note-text mt-md">Two bytes: the first starts 110, the second 10, so a reader knows where a character begins.</div>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Same Record in NOAA's Fixed-Width **Form**

```text
LH000026730202507TMAX  218  S  273  S-9999     229  S  219  S  278  S ...
```

<div class="note-text mt-md">One line per month and element, 31 values of 8 characters each: <code>-9999</code> for a day without a value. pub/data/ghcn/daily/all/LH000026730.dly</div>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Five Blank Days, Read from Another **Column**

<div class="card card-primary pad-compact table-compact mt-md">

| July 2025 | 3 | 9 | 10 | 14 | 30 |
|--|--|--|--|--|--|
| `TAVG` (°C) | 23.5 | 16.0 | 15.9 | 18.9 | 16.9 |

</div>

<div class="note-text mt-md">TAVG on the five blank days: 18.2 °C; on the other 26: 19.0 °C. The blank days were cooler: 24.7 °C is more likely too high than too low.</div>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Line Ends: One Byte or **Two**

<div class="card card-primary pad-compact table-compact mt-md">

| Line end | Bytes of the 1915 line | Sum | Last byte |
|--|--|--|--|
| `0A` (this file) | 124 | 5847 | `D7` = 215 |
| `0D 0A` (often on Windows) | 125 | 5860 | `E4` = 228 |

</div>

<div class="note-text mt-md">This file ends each of its 51 042 lines with <code>0A</code> and holds no <code>0D</code>.</div>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Decimal Point and Decimal **Comma**

<div class="grid-3 gap-md mt-md">

<div class="card card-primary pad-compact">

## **English**

`1915-07-31,20.4`

</div>

<div class="card card-primary pad-compact">

## **Lithuanian**

`1915-07-31;20,4`

</div>

<div class="card card-primary pad-compact">

## **This file**

`"1915-07-31",…,"  204"`

</div>

</div>

<div class="note-text mt-md">A file does not say which sign it uses.</div>

<!--
**Say:** with a decimal comma the comma cannot separate the fields, so `;` does. NOAA's tenths need neither sign. A spreadsheet decides from the computer's region settings.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Bits of One Mariner 4 **Picture**

<FormulaSteps steps="
  2^{6} = 64 \; \text{shades}
  40\,000 \times 6 = 240\,000 \; \text{bits}
  \frac{240\,000 \times 3}{25} = 28\,800 \; \text{s} = 8 \; \text{h}
" />

<div class="note-text mt-md">6 bits per value; sent at 8⅓ = 25 ÷ 3 bits per second (NASA NSSDC). Sources disagree on the hours per picture.</div>

---
hideInToc: true
class: s01 stage-kit
space: { path: [[0, { at: [0, 0, 0], dist: 90, yaw: -30, pitch: 14 }], [14, { at: [-4, -3, 0], dist: 30, yaw: 6, pitch: 30 }], [90, { at: [-4, -3, 0], dist: 27, yaw: 50, pitch: 27 }]], dim: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The Milky Way, 100 000 Light-Years **Across**

<div class="big low"><b>100 000 light-years</b><span>across the Milky Way</span></div>

<!--
**Say:** our galaxy: light needs about 100 000 years to cross it. It has 100 to 400 billion stars. One bunch of protons in the LHC, on slide 102, holds about as many.
**If asked:** source: NASA Science, "How big is our galaxy, the Milky Way?".
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: ring-low, dim: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# Turns of a Proton Round the LHC in One **Second**

<div class="big low"><b>11 245</b><span>times round the 27 km ring in one second</span></div>

<!--
**Say:** at the speed of the LHC, 3 m/s slower than light, a proton went round the 27 km 11 245 times a second. Slide 9 multiplies it by the number of bunches.
**If asked:** 11 245 × 26.659 km ≈ 299 780 km in a second. Run 3 ran at 6.8 TeV a beam; the LHC stopped in June 2026 for its upgrade.
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: ring-close, dim: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# The Protons in One Bunch of the **LHC**

<div class="big low"><b>160 000 000 000</b><span>protons in one bunch</span></div>

<!--
**Say:** a beam came in bunches, about 2 500 in each beam, 25 ns apart. One bunch held up to 160 billion protons; the Milky Way has 100 to 400 billion stars.
**If asked:** the design value is 115 billion (1.15×10¹¹); in 2024 fills were limited to 160 billion, and in 2026 bunches were routinely filled to about 180 billion.
**If asked:** source: CERN, "The Large Hadron Collider" key figures (home.cern); CERN EP Newsletter, "LHC Run 3: A Marathon of Progress and Perseverance"; M. Solfaroli, Accelerator Report, home.cern, 15 April 2026.
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: det-approach, dim: 0, ambient: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# Down a Shaft to the Cavern of **LHCb**

<StageVideoPlayer src="s01_lhcb_cavern.mp4" />

<div class="by">CERN / LHCb</div>

<!--
**Say:** one of the four meeting points. From the surface down a shaft, about 100 m, into a cavern, to the detector that stands there: LHCb. A person stands beside it for scale.
-->

---
hideInToc: true
class: s01 stage-kit
space: { at: det-side, dim: 0, ambient: 0 }
steps: { det: 0, pq: 0, globe: 0, chain: 0, crossing: 0 }
---

# One Decay Followed Through **LHCb**

<StageVideoPlayer src="s01_lhcb_decay.mp4" />

<div class="by">CERN, CERN-VIDEO-2025-029-001</div>

<!--
**Say:** CERN's film of one rare decay in LHCb: a B meson turns into a K* meson and two muons, and each layer records what reaches it, as in the demo of slide 12. The muons get furthest.
**Do:** go on at 1:58, before the text on decay angles.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<VideoPlayer src="Cassini_Grand_Finale_NO_VO.mp4" credit="NASA / JPL-Caltech" />

<!--
**Do:** let it run: Cassini at Saturn, its grand finale (3:41).
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<VideoPlayer src="saturn_v_launch_nasa.mp4" credit="NASA" />

<!--
**Do:** let it run: the Saturn V launch, NASA, with sound (2:55).
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<VideoPlayer src="Webb_Reel.mp4" credit="NASA, ESA, CSA, STScI" />

<!--
**Do:** let it run: pictures from the James Webb Space Telescope (2:58).
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<VideoPlayer src="Perseverence_Rover_Landing_NASA.mp4" credit="NASA" />

<!--
**Do:** let it run: Perseverance landing on Mars (3:10).
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<VideoPlayer src="Cloud_Chamber_Audio.mp4" />

<!--
**Do:** let it run: a cloud chamber, particles made visible (2:29).
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<VideoPlayer src="cern_footage_2022_013_001_1080p_lhc.mp4" credit="CERN, CERN-FOOTAGE-2022-013-001" />

<!--
**Do:** let it run: the LHC, CERN footage 2022-013-001, with sound (4:14).
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<VideoPlayer src="cern_footage_2022_042_002.mp4" credit="CERN, CERN-FOOTAGE-2022-042-002" />

<!--
**Do:** let it run: CMS, a 3D fly-in from the LHC ring to the detector (0:39, silent).
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<VideoPlayer src="cern_footage_2022_042_004.mp4" credit="CERN, CERN-FOOTAGE-2022-042-004" />

<!--
**Do:** let it run: ALICE, a 3D fly-in from the LHC ring to the detector (1:10, silent).
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<VideoPlayer src="cern_footage_2022_042_001.mp4" credit="CERN, CERN-FOOTAGE-2022-042-001" />

<!--
**Do:** let it run: LHCb, a 3D fly-in from the LHC ring to the detector (0:56, silent).
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<VideoPlayer src="ATLAS-VIDEO-2021-001-001-1080p.mp4" credit="CERN / ATLAS" />

<!--
**Do:** let it run: the ATLAS detector, its cavern 100 m down, its control room (0:49).
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Vilnius Record's Data **Card**

<DataCard id="ghcn-vilnius" deck="p1" />

<!--
**If asked:** what the file is, who made it, its address and licence, its columns and size, and how it marks what it does not know.
-->

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# The Films, Pictures and Music of the CERN Part: **Credits**

<div class="credits">
<p>Zoom: the lecturer's edit; Earth imagery: Google Earth.</p>
<p>"Voyage into the world of atoms": CERN, 2018, Daniel Dominguez (OPEN-VIDEO-2018-007-003).</p>
<p>The way into the LHC: CERN (CERN-FOOTAGE-2022-013-001, CERN-VIDEO-2019-050-008).</p>
<p>The cavern of LHCb: CERN / LHCb. The decay through LHCb: CERN (CERN-VIDEO-2025-029-001). ATLAS: CERN / ATLAS (ATLAS-VIDEO-2021-001-001). Data centre: CERN.</p>
<p>LHCb geometry: the LHCb Collaboration's DD4hep description (© CERN for the benefit of the LHCb Collaboration), GPL-3.0, converted by HSF Phoenix (Apache-2.0).</p>
<p>J/ψ p spectrum: LHCb, Phys. Rev. Lett. 122:222001 (2019), CC BY 4.0; bins: HEPData ins1728691 (CC0); collision: opendata.cern.ch/record/28040 (CC0); the person: Blender Human Base Meshes (CC0).</p>
<p>Globe: Natural Earth (public domain); LHCb institutes: CERN Greybook.</p>
<p>CERN from the air: M. Brice/CERN, CC BY-SA 4.0. First web server: Patrice Loïez/CERN, CC BY-SA 4.0. Touchscreen: Sophia Elizabeth Bennett/CERN, CC BY 4.0. MedAustron synchrotron: CERN. PET-CT scanner: Romainbehar, CC0.</p>
<p>Music: Scott Buckley, "Age of Wonder" (scottbuckley.com.au), CC BY 4.0, cut.</p>
</div>

---
layout: section
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

# Check **Yourself**

Questions on this lecture, for after it.

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<MCQ
  question="How many patterns do 10 bits have?"
  :options="['20', '100', '512', '1024']"
  :correct="3"
  explanation="Ten doublings: 2¹⁰ = 1024."
/>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<MCQ
  question="A line of a file holds the bytes `32 30 34` (hex). Read with the ASCII table, what do they show?"
  :options="['The number 204, stored in one byte', 'The characters 2, 0 and 4', 'The temperature 20.4 °C', 'Three spaces']"
  :correct="1"
  explanation="Hex 32 is the character 2, 30 is 0, 34 is 4: three characters, three bytes. That they mean 20.4 °C is not in the file."
/>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<MCQ
  question="July 2025 has a daily maximum on 26 of its 31 days. Their mean is the sum of the values divided by what?"
  :options="['31, the days of the month', '26, the days with a value', '5, the days without a value', '24.7, the mean itself']"
  :correct="1"
  explanation="A mean divides the sum by how many values were added: 26. Divided by 31, the five days without a value would count as 0."
/>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<MCQ
  question="Mariner 4's numbers are coloured once by the 1965 key and once by the key reversed. What differs between the two pictures?"
  :options="['The numbers sent from Mars', 'Only the key: the numbers are the same', 'The number of values per picture', 'The camera that took them']"
  :correct="1"
  explanation="The same numbers give a negative under the reversed key: the key is not in the numbers."
/>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<MCQ
  question="LHCb saw 30 million crossings a second. How many bits give each crossing of one second its own pattern?"
  :options="['8', '16', '25', '30']"
  :correct="2"
  explanation="24 bits give 16 777 216 patterns, too few; 25 bits give 33 554 432, enough."
/>

---
hideInToc: true
space: { at: open, dim: 1, ambient: 0, rest: true }
---

<MCQ
  question="You come to every lecture but skip the seminars because you know the ideas already. What does that cost?"
  :options="['Marks for attendance, taken off for each missed seminar', 'Nothing: the seminars repeat the lectures', 'Practice in what the project is graded on', 'A test at the end of the course']"
  :correct="2"
  explanation="Seminars are not graded and attendance is not marked; the project is graded on the four aims, which are learned by doing them in the seminars."
/>
