# Q1 integration log, course 2027 (31 Dec 2026)

Branch `blocks-2027`; Home's grant: merge into it and push. Nothing to `main`, nothing deployed, no tags.

## Merged (first-parent commits)

| Commit | Branch @ head |
|--|--|
| e4bb2103 | r27-s1 @4a0048a4 (style, phase 1) |
| 7ce28bbc | r27-l01 |
| 203724e9 · 2fa7bbdd · b28005e6 · 27a11eea | r27-l02 @63a7df97 · l03 @3d350cd7 · l04 @c00d5dcc · l05 @22686bd2 |
| f828c82b · c9cb0a5f · afa8c991 · 61327f05 | r27-l07 @9f83e3e4 · l08 @f0577e49 · l10 @f914c248 · l11 @e553cdd8 |
| feb86dc0 · 93b82eab · f4ff9116 | r27-l12 @d6a80057 · l13 @07732d1c · l14 @52acbf05 |
| 79599094 | terms.json weeks follow the merged glossaries; L10 "set" as a plain word |
| 0faeac98 | r27-l06 @53ee5b76 (spread, contour in Lecture 6) |
| 2a70993a | r27-l09 @f32dd761 (DemoScene3D: L06's tap + placer() and L09's keyAt both kept) |
| 6c4dc173 | kit gallery: L09's DescentValley pair |
| bf35abfc · 5e2eb4b9 | r27-s1 @61643b10 · @bb2315aa |
| b3380c1d | r27-l04 @2dacd1b3 (error lines in mono) |
| 771342b6 | r27-l11b @ab810a04 (slide 28's worked steps) |
| b53a5411 | r27-l13b @929622a5 (Curious slides 65–68: sourced tables) |
| d91ac970 | r27-s1b @0a2364f8 (Lecture Sans renders; font gate `scripts/check-fonts.mjs` in qa) |

Only the generated `glossary.md` conflicted otherwise; it was regenerated (`scripts/gen-entries.mjs`).

## Gates on b3380c1d

Full `pnpm qa:shots` (run `--alone`) 0; check-demos all decks 0 (1490 states, 172 slides, at bf35abfc) and 04 at b3380c1d; `pnpm timing:check` 0; `mkdocs build --strict` 0; `pnpm curriculum:check` 0 forward uses. Contact sheets before (e097d51) / after (b3380c1d) in the owner's Downloads `r27-merged`. Preview: `pnpm preview 2027` on :4827.

**Caveat (T1, 31 Dec):** Lecture Sans never rendered in Chromium (`fonts-2027-signs.css` declares weight ranges against single-weight Plex faces), so these contact sheets and the first visual review show the system fallback font, not Plex. After S1's font fix (first r27-s1b commit): full qa:shots `--alone`, check-demos on all 14, new after sheets, preview rebuilt, a second Opus medium review.

## Next merges (each when Home says it is ready)

r27-s1b (layout, code size, part-bar labels, accent colours) · r27-t1 (typesetting: minus signs, underscores, Σ, "K doublings"; may change terms.json) · S1's style-guide.md changes (applied here). Each: merge `--no-ff`, regenerate, qa + check-demos on the touched decks, push, `node scripts/preview.mjs 2027 --build --only <slugs>` for the preview, report to Home.

## How the checks run

- `render-slot --tree <worktree>` for a job in another worktree: render-slot locks by the cwd's worktree.
- The final qa `--alone`: with 12 runs at once the landing pass-5 click times out at 5 s.
- A full qa takes ~40 min: run it detached (nohup), not under a tool timeout.
- Helper: `~/.cache/r27/q1-merge.sh <branch> <slug> [extra slugs]`.

## Gates on d91ac970 (real font)

Full `pnpm qa:shots` `--alone` 0, the font check included; check-demos all decks 0 (1490 states, 172 slides, the same count as before); timing:check 0; mkdocs --strict 0; curriculum:check 0. New after sheets in `r27-merged`; full preview rebuilt; review 2 in `survey-2026-12-31/visual-review-2-real-font.md`.

## Follow-ups merged after review 2

| Commit | Branch @ head | Checked |
|--|--|--|
| (L09b merge) | r27-l09b @ece06dcc (slide 54 LogAxes wording) | qa + demos 09, kit-gallery |
| 9370d7d0 | r27-l05b @ada5cdba | qa + demos 05 |
| 79b71b64 | r27-l10b @fe8d39ca (contains 7ae787be) | qa + demos 10 |
| 411bb1b3 | r27-l12b @f43ca805 | qa 12, demos 12 + 06 |
| (next) | style-guide.md §4: `--mark`, accent, series c2–c6 (S1's sentence) | docs only |

| 643b68f2 | r27-t1 @04bb0251 (typesetting; deck 10 note conflict: L10b's wording with T1's subscripts) | full qa 0, check-demos all 0 (1490 states) |
| (style guide) | §5: thousands with U+202F, U+00A0 before units the theme rule does not list | docs |
| a528c5e1 | notation.json: pair-kinematics (E_K, p_K … in deck 10's For the Curious) | style 10 clean |

Kept T1's commits on my files: 4448e869 (subscripts in terms.json/notation.json), a9f26dec (U+2212 in datasets.json marks), gen-glossary's one-letter-first-word rule. The two remaining notation-early warnings are by design: h (08/61) and ln (09/68) are in For the Curious, as the registry's `first` says; the checker only warns off the main path.

| (S1 phase 2) | r27-s1b @569e1451 (theme rules, layout classes, three overflow checks, figures at measured boxes, `--mark`) | full qa:shots 0, check-demos all 0 (1490) |
| bf95c8a9 | style-guide.md: S1 phase 2 changes (§0 rows, §2 parts, §3 grids and type scale, §5 short pieces, §9 qa row) | docs |
| (L10b) | r27-l10b @426a41e6 (slide 74 label) | qa + demos 10 |

Review 3: `survey-2026-12-31/visual-review-3.md`. After sheets and preview on this state.

## Round 3 (review 3's follow-ups)

| Branch @ head | Checked |
|--|--|
| r27-l08b @dd1d77e0 (08/61 slopes as signs) | qa 08 |
| r27-l11c @614f7c04 (11/27 ToleranceWindow on the palette) | qa + demos 11 |
| r27-l05c @2393331b, r27-l14b @5fffe31f, r27-l09c @8cae110b (terms.json x<sup>k</sup>, reviewed), r27-l12c @299a41ed, r27-l02b @c6175065 | qa 02, 05, 09, 12, 13, 14; demos those + 06 (693 states); mkdocs strict |
| 468b7252 FormulaSteps: thin space after ln, log, exp … before their argument (seen on 12/17 "log₂ 8"); unchanged before ( [ and after an explicit `\,` | in the run above |
| r27-l03b @aa9aae58, r27-l04b @4640645a | qa + demos 03, 04 (153 states) |

| r27-s1c @095f2311 (word spaces + a qa check, code fit, °C in formulas, size floor 0.9) | full qa:shots `--alone` 0; check-demos all 0 (1485 states: demos opening part-played have fewer); 03/42 fits at all five steps (L03's probe: scrollWidth = clientWidth = 829) |
| style guide §3: S1's round-3 type scale | docs |
| r27-l06d @0c23d224 (with l06c), r27-l14c @69474f51, r27-l12d @8943deec, r27-l02c @a0f2ac97 | qa + demos 02, 04, 06, 12, 14 (490 states) |

Round 3 closed. Left to the owner: style.py figures (serif, palette), sizes.json for 74 figures, MachineCheck's accent text (10/42).

## Follow-ups after round 3

r27-l13d @43eb9afd (qa + demos 13), r27-s1c @8304fbfb (README), r27-l06e @225766ae, r27-l03c @e2a8c1aa, r27-l07b @0111d7c2. Full qa:shots `--alone` 0 (31 decks, fonts); check-demos 03, 06, 07, 13: 0 (374 states); 03/42 fits at all five steps. The owner said yes to the deploy; Home fast-forwards main to this branch.

## Deployed, 31 Dec 2026

Home fast-forwarded `main` a7dba823 → 8958ff01; run 52957578834 green (qa, build, deploy); `check-site.mjs` on the live URL passes (570 addresses of 2026, `/2027/` with 14 decks and 35 workbook pages, the front pages). The `draft`/`allOnly` flags do not hide the 2027 edition (see the decisions file). `blocks-2027` stays the working branch; `main` only through Home. Open questions wait for the owner (decisions file, last entry).

## After the deploy

| Branch @ head | Checked |
|--|--|
| r27-l01c @48b07d02 (the Earth zoom-out as slide 3, "The Course and Its Project" on 15–20, the closing LHCb clip cut; check-style: the opening section may follow an opening clip) | qa:shots + demos 01 (91 slides, 80 states), timing:check (L01 141 min), check-style on the 14 decks (clean but the two known For-the-Curious warnings), curriculum, mkdocs strict |

Not deployed: the owner's run-sheet questions (dates, credits, which clip to cut, the zoom length) are open.

## Round 4 (iteration 4 of L02–L14)

d449d585..40a50cc9 (first parent): it4 of L10, L07, L02, L05, L08, L12, L03, L13, L11, L04, L06, L09, L14; r27-l14-lag @1114e767 (the 14/19 lag: v-click targets no longer animate their size); d1cb8b59 (L01d's script commit: a deck's head file and the seminar form; all 31 generated entries unchanged); 77a0bc77 slide-words counts what a slide shows (table cells, components' visible props, DataCard fields; `--prose` = the old count, `--summary`); e3331cc9 PacketRoute and TriggerCut2027 instructions as plain sentences. Each merge: qa:shots + check-demos on its decks.

Gates on 40a50cc9: qa:shots `--alone` 0 (31 decks, no overflow, fonts, word spaces); check-demos all decks 0 (1483 states, 172 slides, 15 decks); timing:check 0; curriculum:check 0; mkdocs strict 0; check-style clean but the two known For-the-Curious warnings (08 h, 09 \ln), tests pass; build-site + check-site 0 (`MKDOCS` must point at the workbook env's mkdocs, or the 2027 workbook is not built and check-site fails).

## R1 (each lecture's first review fixes)

Stacked on 40a50cc9 in the worktree `r1-int`, in Home's queue order: l02-r1 @d424df51, l06 @33fc785a, l05 @2e446b08, l10 @35d4d8e4, l11 @429028be, l03 @dd6f6233, l08 @9d6ac8e9, l09 @6deef13a, l07 @ca1dc961, l04 @71862b6d; f45837c2 (datasets.json: deck 02's DataCard note names its slide "K⁻π⁺ Candidates"); l14 @beb69f63; l02 @58b972d6 (ping 42 ms); l13 @9f5ceea4 (past tense for 2022–2026); l12 @0376da66, then @03206e69 (an If-asked line on 33). No conflicts but the generated glossary. Checks: qa:shots + check-demos 02–11 (1005 states); 14 (92 slides, 141 states); 02 + 13 (183 slides, 181 states); 12 (89 states); timing 02 129, 12 120, 13 125, 14 126 min.

EUV clip (02, `EUV_Machine_3D.mp4`, H.264 High 1920×1080, 2:03, 45 MB in the `videos` release): plays in headless Edge on the live deck (`#/58`) and on a local build of 40a50cc9 served at its base, from the release URL (readyState 4, 1920 px, running). The "Video not available" on 02/35, 37, 58 in the QA shots is Playwright's Chromium, which has no H.264 decoder, with no local copies in a worktree. No fix needed.

Word counts (`slide-words --summary`, what a slide shows, main path): mean 22.6–34.8 words for 01–13, 44.5 for 14; per-deck maxima 96–155, most of them DataCard slides ("The Data: …"); the heaviest is 14/41 "The Room Continues an Answer, One Word Each" (197).

Gates on 877caa3f (all R1 in): qa:shots `--alone` 0 (31 decks + landing, fonts); check-demos all decks 0 (1483 states, 172 slides, 15 decks); timing:check 0; curriculum:check 0; mkdocs strict 0; check-style 0 (the two known warnings), its tests pass; build-site + check-site 0. Then l10-r1 @6e60bcd6 (notes only: the spoken "sigma" alias dropped on 21, the owner's choice): timing 0 (10: 125 min), mkdocs strict 0. blocks-2027 fast-forwarded to this.

## The 2026 edition hidden, Lecture 1 (L01d), deploy 2 (31 Dec 2026)

| Commit | What | Checked |
|--|--|--|
| e021cc58 | the 2026 edition hidden (`showPrevious: false`; `docs/site-editions.md`, decisions file) | check-site on the old build fails 3c five ways (both `/2026/` links, both lines, the glossary); on the new one passes |
| 2cbc5cc9 | merge r27-l01d @90874b4a (Lecture 1 as a public seminar on CERN, then the course's start; seminar01, toolkit pins rc.11 + visuals-v0.13.0) | lockfile: no line removed, explain3d's 4 path entries kept, stage keeps `path: /packages/stage` |

Gates on 2cbc5cc9: qa:shots `--alone` 0 (31 decks + landing, fonts, word spaces; 01/89 flagged on the first pass, cleared on retry, sent to L01d); check-demos all 0 (1483 states, 172 slides, 15 decks); timing 0 (01: 111 min); curriculum 0; mkdocs strict 0; check-style 0 (the two known warnings), tests pass; build-site + check-site 0 (3c: 51 pages). CI path: qa.yml dispatched on blocks-2027, run 53025500222, qa + build green (a fresh `pnpm install --frozen-lockfile` installs seminar01 as a link and the three toolkit packages from codeload), deploy skipped; the 18 clips of deck 01 play from the release in headless Edge on that run's Pages artifact. Deck 01 plays its clips with the course's VideoPlayer (the toolkit's is ignored as a name conflict; Home: until course-plug b2), so the head file's `videos:` keys are unused.

Deployed: Home fast-forwarded `main` 8958ff01 → 2cbc5cc9; run 53036497053 green (qa, build, deploy). `check-site.mjs` on the live URL passes: 570 addresses of 2026 (200, title, anchors), the 2027 edition (14 decks, 35 workbook pages), the front pages, 3c (51 pages). Live: `/2026/`, `/01-orientation/`, `/workbook/`, `/ff2026/` carry the noindex line, `/` and `/2027/` none and no 2026 line; the first 9 clips of deck 01 play from the release (headless Edge). Open: the qa word-space flake on the first slide of each worker page (1 + 22k: fonts still loading when measured; check-slides.mjs waits 4 s for document.fonts.ready), cleared on retry; L01d traced it.

## F1, the font wait, deploy 3 (1 Jan 2027)

| Commit | What | Checked |
|--|--|--|
| e8374656 | check-slides.mjs asks for the faces of each slide's text (`document.fonts.load`) and waits for them, 30 s on a page's first slide, 4 s after. Cause of the first-pass flake on 01: on a fresh page `document.fonts.ready` resolves at once, with 0 of 74 faces loaded; they come in 14–23 s later. A longer cap on `fonts.ready` alone still flaked (23 and 89, one run of two) | no first-pass flake on 01 in two runs (qa on 01 alone; the full qa:shots below) |
| f7a246b6 | merge r27-f1 @cf7a7220: the 29 errors found while reading (14 real, 13 partly real, 2 not real) and a second round of five items; no conflicts, regenerating changed nothing | F1's own gates, then the full set below |

Gates on f7a246b6: qa:shots `--alone` 0 (31 decks + landing, fonts); timing 0 (01 111, 02 129, 03 128, 04 120, 05 126, 06 127, 07 127, 08 119, 09 126, 10 125, 11 116, 12 120, 13 125, 14 126 min); curriculum 0; mkdocs strict 0; check-style 0 (the two known warnings), tests pass. check-demos: the course child's run was cut off by a lost connection, after 01/7 had failed in it ("the demo did not load in the audience window"); Home ran it again: 01 passes alone (80 states), the other 14 decks pass (1403 states, 160 slides). Home puts the 01/7 failure down to a busy machine; it was not traced. build-site + check-site 0 (run by Home).

build-site needs the workbook env first on PATH (mkdocs and jupyter-lite): `PATH=~/micromamba/envs/workbook/bin:$PATH MKDOCS=~/micromamba/envs/workbook/bin/mkdocs`.

Deployed: Home fast-forwarded `main` 2cbc5cc9 → f7a246b6; run 53069050249 green (qa, build, deploy). `check-site.mjs` on the live URL passes: 570 addresses of 2026, the 2027 edition (14 decks, 35 workbook pages), the front pages, 3c (51 pages).

For the owner, from F1 (the first is what the decks say now): 13/7 "at most 5 TB/s" (the Allen paper's maximum) or 4 TB/s nominal, which also changes 13/8 and two numbers of Lecture 1; L13's skip list with four items, or slide 26 back on it; L10's data year 2011 (the portal's page) or 2012 (LHCb's proceedings); 11/36 the difference 0.027 by the deck's yearly baselines, or 0.029 from monthly values.
