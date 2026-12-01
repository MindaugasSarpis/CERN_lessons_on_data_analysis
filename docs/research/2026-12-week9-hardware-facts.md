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
