# Specs, plans and reviews

Design specs (`specs/`), implementation plans (`plans/`) and course reviews
(`reviews/`), by date. A later file can override an earlier one; CLAUDE.md
and `docs/authoring.md` hold the rules in force.

## Specs

| Date | File | What it decides |
|--|--|--|
| 2026-07-01 | [ff2026-master-roadmap-design](specs/2026-07-01-ff2026-master-roadmap-design.md) | the roadmap for the autumn 2026 edition (draft) |
| 2026-07-01 | [ff2026-multi-deck-landing-design](specs/2026-07-01-ff2026-multi-deck-landing-design.md) | one deck per lecture behind a landing page |
| 2026-07-01 | [visual-style-upgrade-design](specs/2026-07-01-visual-style-upgrade-design.md) | a theme-level visual style for the decks |
| 2026-07-03 | [16-lecture-curriculum-design](specs/2026-07-03-16-lecture-curriculum-design.md) | 16 lectures and 16 seminars in blocks |
| 2026-07-03 | [deck-content-enrichment-design](specs/2026-07-03-deck-content-enrichment-design.md) | self-contained, textbook-grounded decks |
| 2026-07-05 | [webgl-landing-design](specs/2026-07-05-webgl-landing-design.md) | the WebGL landing page |
| 2026-07-06 | [course-timing-rebalance-design](specs/2026-07-06-course-timing-rebalance-design.md) | the timing model and the 105–145 min band |
| 2026-07-06 | [dataviz-lecture-overhaul-design](specs/2026-07-06-dataviz-lecture-overhaul-design.md) | the scripted figure pipeline `figures/src/` for the visualisation lecture |
| 2026-07-06 | [landing-fibers-design](specs/2026-07-06-landing-fibers-design.md) | landing copy trim and data fibres |
| 2026-07-06 | [landing-polish-and-video-fetch-design](specs/2026-07-06-landing-polish-and-video-fetch-design.md) | five landing fixes and the video fetch workflow |
| 2026-07-06 | [landing-volumetric-scroll-design](specs/2026-07-06-landing-volumetric-scroll-design.md) | the landing as a 3D scroll |
| 2026-09-01 | [video-pipeline-package-design](specs/2026-09-01-video-pipeline-package-design.md) | the video pipeline as the `slidev-videos` package; L01/L02 re-split |
| 2026-10-04 | [course-rework-first-principles-design](specs/2026-10-04-course-rework-first-principles-design.md) | delivery order, first principles, one standard for every deck |
| 2026-10-05 | [decks-match-landing-design](specs/2026-10-05-decks-match-landing-design.md) | the decks in the landing's design system |
| 2026-10-21 | [lectures-5-6-simple-first-design](specs/2026-10-21-lectures-5-6-simple-first-design.md) | Lectures 5 and 6: simple first, internals for the curious |
| 2026-11-05 | [visualisation-before-numpy-design](specs/2026-11-05-visualisation-before-numpy-design.md) | Data Visualisation becomes Lecture 7, before NumPy |
| 2026-11-09 | [weeks-8-12-ideas-and-tools-design](specs/2026-11-09-weeks-8-12-ideas-and-tools-design.md) | a lecture teaches the idea, a seminar the tools |
| 2026-11-10 | [3d-explainers-design](specs/2026-11-10-3d-explainers-design.md) | 3D explainers built in the toolkit |
| 2026-11-10 | [seminars-showcase-then-problem-design](specs/2026-11-10-seminars-showcase-then-problem-design.md) | a seminar is a showcase, then a problem |
| 2026-12-01 | [week-9-hardware-fitting-reproducibility-design](specs/2026-12-01-week-9-hardware-fitting-reproducibility-design.md) | week 9 is the last lecture; Seminar 9 on Snakemake; Lectures 10–16 parked |
| 2026-12-07 | [lecture-9-two-parts-descent-design](specs/2026-12-07-lecture-9-two-parts-descent-design.md) | Lecture 9 in two parts: hardware, then fitting by walking downhill |

## Plans

| Date | File | What it implements |
|--|--|--|
| 2026-07-01 | [ff2026-workstream-a-multi-deck-shell](plans/2026-07-01-ff2026-workstream-a-multi-deck-shell.md) | the multi-deck build and landing shell |
| 2026-07-01 | [ff2026-workstream-b-video-pipeline-port](plans/2026-07-01-ff2026-workstream-b-video-pipeline-port.md) | the two-tier video pipeline |
| 2026-07-01 | [visual-style-upgrade](plans/2026-07-01-visual-style-upgrade.md) | the visual style, piloted on L01 |
| 2026-07-03 | [16-lecture-blocked-curriculum](plans/2026-07-03-16-lecture-blocked-curriculum.md) | `decks.json`, `build-all.mjs` and the 16 decks |
| 2026-07-03 | [deck-content-enrichment](plans/2026-07-03-deck-content-enrichment.md) | the per-lecture enrichment pipeline |
| 2026-07-05 | [webgl-landing](plans/2026-07-05-webgl-landing.md) | the WebGL landing page |
| 2026-07-06 | [dataviz-overhaul](plans/2026-07-06-dataviz-overhaul.md) | `figures/src/` replaces the third-party figures |
| 2026-07-06 | [landing-volumetric-scroll](plans/2026-07-06-landing-volumetric-scroll.md) | the 3D scroll of the landing |
| 2026-09-01 | [l01-l02-resplit](plans/2026-09-01-l01-l02-resplit.md) | L01 Orientation & Motivation, L02 Introduction to Data |
| 2026-09-02 | [slidev-videos-package](plans/2026-09-02-slidev-videos-package.md) | the `slidev-videos` package v0.1.0 |
| 2026-09-02 | [slidev-videos-package-HANDOFF](plans/2026-09-02-slidev-videos-package-HANDOFF.md) | the state of that work at a handoff |
| 2026-11-09 | [implement-all](plans/2026-11-09-implement-all.md) | the batches of 9–10 November 2026 |
| 2026-12-01 | [week-9-hardware-fitting-reproducibility](plans/2026-12-01-week-9-hardware-fitting-reproducibility.md) | Lecture 9, Seminar 9 and the parking of 10–16 |

## Reviews

| Date | File | What it covers |
|--|--|--|
| 2026-07-02 | [content-review-ledger](2026-07-02-content-review-ledger.md) | review findings left to the owner's decision |
| 2026-07-06 | [content-review](reviews/2026-07-06-content-review.md) | all 16 lectures: facts, flow, pacing |
| 2026-08-27 | [course-review-and-rework](reviews/2026-08-27-course-review-and-rework.md) | L01–L16, source and rendered slides |
