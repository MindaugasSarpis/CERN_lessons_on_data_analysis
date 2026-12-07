# Lecture 9, hardware part: the numbers and their sources

Read on 1 December 2026. Each number on a hardware slide of Lecture 9 is here,
with the page it was read on.

| Fact | Value | Source |
|--|--|--|
| LHC bunch crossings | every 25 ns, 40 MHz | ATLAS Run 3 detector paper, [arXiv:2305.16623](https://arxiv.org/abs/2305.16623) ("the 40 MHz bunch-crossing rate") |
| ATLAS Level-1 trigger | hardware (FPGA-based modules), latency below 2.5 µs, accept rate up to 100 kHz | [arXiv:2305.16623](https://arxiv.org/abs/2305.16623); [arXiv:2401.06630](https://arxiv.org/abs/2401.06630) (Run 3 trigger); L1Calo FPGA modules: [LP2025 poster](https://indico.cern.ch/event/1493037/contributions/6597419/) |
| ATLAS software trigger (HLT) | 100 kHz in, about 3 kHz out | [arXiv:2401.06630](https://arxiv.org/abs/2401.06630) |
| CMS Level-1 trigger | FPGAs, fixed latency about 4 µs (3.8 µs), 100 kHz (Run 2), up to 110 kHz (Run 3) | CHEP 2024 talk, [indico 1338689](https://indico.cern.ch/event/1338689/contributions/6076477/); CMS L1 at IEEE 2020, [indico.global 6798](https://indico.global/event/6798/contributions/57473/) |
| LHCb first trigger level since Run 3 (2022) | HLT1 ("Allen") on GPUs, about 500 cards (RTX A5000), every event at 30 MHz, about 5 TB/s | Allen design: Aaij et al., Comput. Softw. Big Sci. 4, 7 (2020), [arXiv:1912.09161](https://arxiv.org/abs/1912.09161); in production: LHCb talk, [indico.slac 9140](https://indico.slac.stanford.edu/event/9140/contributions/11005/) |
| LHCb HLT1 output | the rate cut by a factor 30 to 60, so about 0.5 to 1 MHz | as above ("reduces the rate by a factor of 30-60") |
| A laptop CPU and a graphics card | Apple M2 Pro: 12 CPU cores; Nvidia RTX 4090: 16 384 CUDA cores, 24 GB | the makers' specification pages (apple.com M2 Pro; nvidia.com GeForce RTX 4090), as on Lecture 15's slide of 2026 |

## Added on 7 December 2026: components, GPUs, future hardware

Read on 7 December 2026, for the longer hardware part (lecturer, 7 Dec 2026: "There is too little about hardware, I want to introduce a bit the main components, show something about GPU, show something about future hardware, some videos on transistors or smth"). Where sources disagree, the row says so.

### Transistor counts

| Fact | Value | Source |
|--|--|--|
| Intel 4004 (1971), the first microprocessor | 2 300 transistors, 10 µm line width | Intel, [The Story of the Intel 4004](https://www.intel.com/content/www/us/en/history/museum-story-of-intel-4004.html); same count in the Computer History Museum, [Revolution 285](https://www.computerhistory.org/revolution/digital-logic/12/285). WikiChip gives 2 250: the sources disagree by 50 |
| Intel Pentium (March 1993) | 3.1 million transistors, 0.8 µm BiCMOS, 60 and 66 MHz | Intel press release of March 1993 and Alpert & Avnon, IEEE Micro 13(3), 1993 ("3.1 million transistors in 0.8-µm BiCMOS"); Britannica gives about 3.3 million |
| Apple M2 (2022) and M2 Pro (Jan 2023) | M2: 20 billion; M2 Pro: 40 billion, second-generation 5 nm | Apple Newsroom, 17 Jan 2023, [M2 Pro and M2 Max](https://www.apple.com/newsroom/2023/01/apple-unveils-m2-pro-and-m2-max-next-generation-chips-for-next-level-workflows/) ("40 billion transistors … double the amount in M2") |
| Nvidia GA102 (RTX 3080/3090, 2020) | 28.3 billion transistors, 628.4 mm² | Nvidia, [Ada GPU architecture whitepaper](https://images.nvidia.com/aem-dam/Solutions/geforce/ada/nvidia-ada-gpu-architecture.pdf), table of GA102 vs AD102 (the chip in the video GPU_Inside_GA102.mp4) |
| Nvidia AD102 (RTX 4090, 2022) | 76.3 billion transistors, 608.5 mm², 18 432 CUDA cores on the full chip (16 384 enabled on the RTX 4090) | Nvidia Ada whitepaper (as above) |
| Nvidia H100 (Hopper, 2022) | 80 billion transistors, TSMC 4N | Nvidia, [Hopper announcement, 22 Mar 2022](https://nvidianews.nvidia.com/news/nvidia-announces-hopper-architecture-the-next-generation-of-accelerated-computing) |
| Nvidia B200 (Blackwell, 2024) | 208 billion transistors on two reticle-limited dies (about 104 billion each), joined at 10 TB/s, TSMC 4NP | Nvidia, [Blackwell architecture](https://www.nvidia.com/en-us/data-center/technologies/blackwell-architecture/) |
| Growth 1971 → 2024 | 2 300 → 208 billion: a factor of about 9 × 10⁷ in 53 years, a doubling about every 2 years (log₂(9 × 10⁷) ≈ 26.4 doublings) | computed from the rows above |

### How big a transistor is, and what "3 nm" means

| Fact | Value | Source |
|--|--|--|
| "3 nm" is a name, not a size | the node name "has no direct relation to any actual physical feature (such as gate length, metal pitch, or gate pitch)" | Wikipedia, [3 nm process](https://en.wikipedia.org/wiki/3_nm_process) |
| TSMC N3 / N3E real pitches | contacted gate pitch 45 nm (N3, TSMC at IEDM 2022) or 48 nm (N3E); minimum metal pitch 23 nm (N3E) | TSMC's two IEDM 2022 papers as reported by SemiWiki ("IEDM 2022 – TSMC 3nm") and WikiChip ("TSMC N3, and Challenges Ahead"), both cited in the Wikipedia table above. TechInsights states only "N3 reduces CPP by 6 nm compared with N5", [TSMC Reveals 3nm Process Details](https://www.techinsights.com/blog/tsmc-reveals-3nm-process-details). Sources disagree on 45 vs 48 nm because there are two N3 processes |
| A FinFET in a current desktop CPU (Branch Education's model) | channel 36 × 6 × 52 nm, transistor-to-transistor pitch 57 nm; a 32-bit multiplier of about 44 000 transistors; 17 metal layers | Branch Education, [How are Microchips Made?](https://www.youtube.com/watch?v=dX9CGRZwD-w), 2:31-4:52 (the clip Inside_a_CPU_Zoom.mp4); an educational model, not a measured chip |
| Smallest features made by EUV | "around 10 nanometers or 45 silicon atoms" | Branch Education, [The EUV Photolithography System](https://www.youtube.com/watch?v=B2482h_TNwg), 0:26 and 3:37 (made with ASML's help) |
| Intel 4004 vs today | 10 µm line width (1971) vs a 23 nm metal pitch (2023): about 430 times finer | computed from the rows above |

### Memory and bandwidth

| Fact | Value | Source |
|--|--|--|
| Apple M2 Pro unified memory | 200 GB/s, up to 32 GB (M2: 100 GB/s; M2 Max: 400 GB/s) | Apple Newsroom, 17 Jan 2023 (as above) |
| Nvidia RTX 4090 memory | 24 GB GDDR6X at 21 Gbps on a 384-bit bus: 1008 GB/s (RTX 3090 Ti: also 1008 GB/s) | Nvidia Ada whitepaper (as above); [RTX 4090 page](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/) |
| Nvidia H100 memory | HBM3, 3 TB/s at launch (3.35 TB/s in the later SXM spec table) | Nvidia Hopper announcement (as above); [nvidia.com/H100](https://www.nvidia.com/en-us/data-center/h100/) |
| A fast NVMe SSD | Samsung 990 PRO (PCIe 4.0 x4): up to 7 450 MB/s sequential read, 6 900 MB/s write | Samsung, [990 PRO datasheet Rev. 1.0](https://download.semiconductor.samsung.com/resources/data-sheet/Samsung_NVMe_SSD_990_PRO_Datasheet_Rev.1.0_10129514072296.pdf) |
| Bandwidth ladder | SSD 7.45 GB/s; laptop RAM 200 GB/s (27× the SSD); GPU memory 1008 GB/s (5× the laptop) | computed from the rows above |
| Latency: RAM vs SSD (order of magnitude) | main memory reference about 100 ns; 4 kB random read from flash about 10-150 µs; so an SSD read waits about 1000 times longer than a RAM read | "Latency numbers every programmer should know" (J. Dean, 2010; [gist](https://gist.github.com/jboner/2841832): 100 ns and 150 µs); for current flash about 100 µs and faster flash about 10 µs: [arXiv:2401.03235](https://arxiv.org/abs/2401.03235). Varies by drive; use only the order of magnitude |

### Future hardware

| Fact | Value | Source |
|--|--|--|
| Gate-all-around (nanosheet) transistors, TSMC | N2, TSMC's first nanosheet node, "started volume production in 4Q25 as planned" (Fab 22, Kaohsiung); N2P and A16 planned for 2H 2026 | TSMC, [N2 technology page](https://www.tsmc.com/english/dedicatedFoundry/technology/logic/l_2nm); TechSpot, [N2 enters volume production](https://www.techspot.com/news/110755-tsmc-2nm-n2-process-officially-enters-volume-production.html) |
| Gate-all-around, Intel | Intel 18A: RibbonFET (gate-all-around) + PowerVia (power from the back of the wafer); high-volume production in Fab 52, Arizona, from late 2025 (Panther Lake) | Intel Newsroom, 9 Oct 2025, [Panther Lake on 18A](https://newsroom.intel.com/client-computing/intel-unveils-panther-lake-architecture-first-ai-pc-platform-built-on-18a); Tom's Hardware notes a slower ramp than first announced |
| Chiplets and 3D stacking | AMD Instinct MI300X (Dec 2023): 153 billion transistors in 8 compute dies (5 nm) stacked on 4 I/O dies (6 nm), with 8 HBM3 stacks beside them; AMD calls it "3.5D" packaging | AMD, [CDNA 3 white paper](https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/white-papers/amd-cdna-3-white-paper.pdf); 153 billion: [IEEE Spectrum](https://spectrum.ieee.org/amd-mi300), Tom's Hardware |
| High-NA EUV | ASML TWINSCAN EXE:5000, NA 0.55 (0.33 before), 8 nm resolution, features 1.7× smaller in one exposure; first modules shipped to Intel in December 2023; assembled in Hillsboro, Oregon, April 2024 | ASML, [5 things about High NA EUV](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv) and [EXE:5000 page](https://www.asml.com/products/euv-lithography-systems/twinscan-exe-5000); Intel Newsroom, [High NA EUV](https://newsroom.intel.com/intel-foundry/intel-foundry-opens-new-frontier-chipmaking) |
| Google Willow (9 Dec 2024) | 105 superconducting qubits; T1 about 100 µs (Sycamore about 20 µs); logical error rate halved from 3×3 to 5×5 to 7×7 surface codes ("below threshold", Nature 2024); random circuit sampling in under 5 minutes vs about 10²⁵ years on a supercomputer (Google's estimate) | Google, [Meet Willow](https://blog.google/technology/research/google-willow-quantum-chip/); the video Willow_Quantum_Chip.mp4 |
| IBM's largest processor and roadmap | Condor (4 Dec 2023): 1 121 qubits, the largest IBM chip, but IBM's systems run on smaller chips with lower errors (Heron 133/156 qubits, Nighthawk 120 qubits, 2025); Starling (2029): first fault-tolerant machine, 200 logical qubits, 100 million gates, Poughkeepsie; Blue Jay (2033+): 2 000 logical qubits, 1 billion gates | IBM, [Quantum roadmap](https://www.ibm.com/roadmaps/quantum); IBM blog, [roadmap 2033](https://www.ibm.com/quantum/blog/quantum-roadmap-2033) (Condor, Dec 2023); [Live Science on Condor](https://www.livescience.com/technology/computing/ibm-scientists-built-massive-condor-1000-qubit-quantum-computer-chip-133-qubit-heron-system-two). Starling's physical-qubit count differs between outlets |
| Neuromorphic | Intel Hala Point (April 2024, Sandia): 1 152 Loihi 2 chips, 1.15 billion neurons, 128 billion synapses, 140 544 cores, at most 2 600 W | Intel Newsroom, [World's largest neuromorphic system](https://newsroom.intel.com/artificial-intelligence/intel-builds-worlds-largest-neuromorphic-system-to-enable-more-sustainable-ai); performance figures are Intel's own |
| Photonic | Lightmatter's photonic processor ran ResNet, BERT and Atari reinforcement learning: four 128 × 128 photonic tensor cores (Nature 640, 368-374, April 2025) | Lightmatter, [Universal photonic artificial intelligence acceleration, Nature 2025](https://www.nature.com/articles/s41586-025-08854-x); a company paper, its speed and energy claims not checked independently |

### CERN: the High-Luminosity LHC and computing

| Fact | Value | Source |
|--|--|--|
| Run 3 ended, Long Shutdown 3 began | last LHC beams 27 June 2026 (CERN press release dated 29 June); LS3 lasts up to four years | CERN, [CERN bids farewell to the LHC and enters Long Shutdown 3](https://home.cern/cern-bids-farewell-to-the-lhc-and-enters-long-shutdown-3/); ATLAS and CERN Courier give 27 June, CMS 29 June |
| HL-LHC start | June 2030 (schedule of 4 Oct 2024, about a year later than the plan before it; an older plan said end of 2027) | CERN, [Updated schedule for CERN's accelerators](https://home.cern/updated-schedule-cerns-accelerators) (M. Lamont) |
| HL-LHC conditions | about 200 proton-proton collisions per bunch crossing (about 50-60 in Run 3: average 56 in the 2022 CMS measurement below); 5 to 7.5 × 10³⁴ cm⁻²s⁻¹, five to seven times the LHC design; 3000-4000 fb⁻¹ per experiment | A. Zabi for CMS, [PoS(ICHEP2020)884](https://pos.sissa.it/390/884/pdf) |
| ATLAS Phase-2 trigger | one hardware Level-0 trigger: 40 MHz → 1 MHz (100 kHz in Run 3), latency up to 10 µs (2.5 µs in Run 3); readout 5.2 TB/s; Event Filter farm writes 10 kHz | ATLAS Phase-II TDAQ TDR, CERN-LHCC-2017-020 (ATLAS-TDR-029); summarised in S. Majewski, [ICHEP 2018](https://indico.cern.ch/event/686555/contributions/2976690/) |
| CMS Phase-2 trigger | Level-1 in FPGAs: up to 750 kHz (100 kHz in Run 2, 110 kHz in Run 3), latency 12.5 µs (3.8 µs in Run 2 and 3), with tracker data in Level-1 for the first time; the HLT needs 18 times the computing power and 25 times the throughput (65 GB/s instead of 2.5 GB/s) | CMS L1 TDR, CERN-LHCC-2020-004 (CMS-TDR-021); A. Zabi, [PoS(ICHEP2020)884](https://pos.sissa.it/390/884/pdf) |
| CMS HLT on GPUs since Run 3 | 200 nodes, each two AMD EPYC 7763 + two Nvidia T4 (400 GPUs), in service from 4 July 2022; pixel tracks and vertices, ECAL and HCAL reconstruction on GPUs; time per event 690 ms CPU-only → 398 ms with GPUs | CMS at ACAT 2022, [proceedings](https://indico.cern.ch/event/1106990/papers/4991283/files/11768-ACAT_Proceeding-4.pdf); CMS, [Development of the CMS detector for Run 3, arXiv:2309.05466](https://arxiv.org/abs/2309.05466) |
| CERN Quantum Technology Initiative | approved 2020; phase 2 from January 2024 (2024-2028), four centres of competence: quantum computing and algorithms, networks and communications, quantum technology platforms, collaboration for impact | CERN Knowledge Transfer report 2024, [QTI phase two](https://kt-report-2024.web.cern.ch/qti_phase_two_quantum/); [quantum.web.cern.ch](https://quantum.web.cern.ch/) |

### The other chips of the transistor figure (`viz_hardware_transistors.svg`)

| Fact | Value | Source |
|--|--|--|
| Intel 8086 (1978) | 29 000 transistors | Intel, [Intel Museum: the 8086](https://www.intel.com/content/www/us/en/history/virtual-vault/articles/the-8086-and-the-ibm-pc.html); Wikipedia, [Transistor count](https://en.wikipedia.org/wiki/Transistor_count), table of microprocessors |
| Intel 80386 (1985) | 275 000 | Wikipedia, Transistor count (as above) |
| Intel Pentium 4 "Willamette" (2000) | 42 million | Wikipedia, Transistor count (as above) |
| Intel Core 2 Duo "Conroe" (2006) | 291 million | Wikipedia, Transistor count (as above) |
