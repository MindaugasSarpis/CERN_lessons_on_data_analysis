# Inventory: what the course holds that the toolkit has or should have

Made 31 December 2026 on branch `r27-s2`. Toolkit states read: `style-v0.1.3` (presentation-style), `v1.0.0-rc.11`
(slidev-addon-stage, slidev-addon-explain3d, root slidev-addon-videos), `visuals-v0.13.0`, `course-v0.2.0`
(presentation-course). Each "the tools have it" claim was checked by a diff against the tag's files.
`theme/look-s2.ts` and `theme/styles/look-s2.css` are the proposal itself; they shrink to the course settings file.

## 1. Summary

- 73 items: **18 delete**, **33 move to tools**, **22 keep**.
- Lines that leave the course: about 11 900. About 4 300 can go now (the tools have them at the tags above). The other
  7 600 go once the toolkit changes in section 3 are released.
- All 24 tracked font files leave the course (900 KB). The tools already hold 2 of them, byte for byte.
- Twelve theme files are byte-identical to `presentation-style/slidev` at `style-v0.1.3`: the theme was copied into the
  toolkit on 22 Dec (fixture `test/fixtures/ff2027-2c8f433`). Everything the course added after that commit, and all
  of the 2027 look, is missing from the toolkit.
- The explain3d patch is in no toolkit tag or branch. The explain3d at `v1.0.0-rc.11` equals `v0.12.1`, apart from
  the version number and one README line. A pin bump alone does not remove the patch.

## 2. Tables

### Theme (`lectures/content/theme/`)

| Item (path, lines) | What it does | Tools counterpart | Verdict | Goes to |
|--|--|--|--|--|
| styles/animations.css 105, code.css 83, custom-slides.css 968, layouts.css 226, mermaid-styles.css 56, monaco.css 228 | 2026 slide classes, code, Monaco frame, Mermaid edges | presentation-style `slidev/styles/*.css`, style-v0.1.3: identical | delete | — |
| setup/monaco.ts 14, layoutHelper.ts 38 | editor size; layout background helper | presentation-style `slidev/setup/monaco.ts`, `slidev/layoutHelper.ts`: identical | delete | — |
| layouts/center-bkg 29, fact 21, intro 7, statement 12 | small layouts | presentation-style `slidev/layouts/*.vue`: identical | delete | — |
| styles/tokens.css 47 | colours, faces, backdrop | presentation-style `slidev/styles/tokens.css` (generated): same values; lacks `--mark` | move | presentation-style tokens.json (`mark`) |
| styles/fonts.css 64 | fontsource imports, superscripts of Space Grotesk/Mono | style `slidev/styles/fonts.css` = first 10 lines; the 54 lines of superscript faces are missing | move | presentation-style |
| styles/index.ts 21 | imports the theme's CSS | style `slidev/styles/index.ts`: same base, plus scheme.css and signs.css | keep | settings layer |
| styles/course-2027.css 550 | the 2027 look: tokens, fit sizes, type, tables, cards, slide kinds, menu | none | move | presentation-style `slidev/styles/` |
| styles/fonts-2027-faces.css 25, fonts-2027-signs.css 43 | Lecture Sans/Mono faces; Noto signs under the Lecture Sans name | style `signs/signs.css` declares the same two files under 'Space Grotesk', other ranges | move | presentation-style |
| layouts/cover.vue 343 | 2026 cover from markdown; 2027 cover from `courseTerm`, `courseWeek`, `aims`, with the course axis | style `layouts/cover.vue` 194: headmatter cover (`speaker`, `course`, `aims`, `status`), no 2027 cover | move | presentation-style |
| layouts/section.vue 213 | 2027 section slide with the lecture's axis and part names | style `layouts/section.vue` 97: the 2026 hero only | move | presentation-style |
| layouts/quote.vue 86 | 2027 quote type (37 lines of CSS) | style `layouts/quote.vue` 49: 2026 only | move | presentation-style |
| axis.ts 38 | the lecture as an axis of its parts | none | move | presentation-style |
| fit.ts 1070 | per-slide text factor `--fit` | none | delete | — (S2 does not run it: `global-top.vue` skips `startFit` for `courseLook: s2`) |
| mermaid-config.md 91 | how the Mermaid look is applied | none | move | presentation-style docs |
| README.md 402 | theme documentation | style README "Slides" | keep | shrinks to a page on the settings |
| package.json 35 | `titleTemplate`, favicon, timer, fonts | style `slidev/package.json`: same defaults without title and favicon | keep | settings layer |
| look-s2.ts 19, styles/look-s2.css 318 | the proposal | — | keep | becomes the course settings file |

### Fonts

The course ships 24 font files, 900 272 bytes. presentation-style ships Space Grotesk and Space Mono through its
`@fontsource` dependencies, `signs-greek`/`signs-math` (Noto), Figure Serif (3 files) and LM Roman (3 files, notes).

| Item (path, size) | What it does | Tools counterpart | Verdict | Goes to |
|--|--|--|--|--|
| theme/styles/fonts/signs-greek.woff2, signs-math.woff2, OFL-NotoSigns.txt (61 KB) | signs Lecture Sans lacks | style `slidev/styles/signs/`: byte-identical | delete | — |
| fonts/SpaceGrotesk-Superscripts-{400..700}, SpaceMono-Superscripts-{400,700}.woff2, OFL-SpaceGrotesk.txt, OFL-SpaceMono.txt (8.5 KB) | ⁰ ⁴–⁹ ⁺ ⁻ ⁿ drawn from the two faces themselves | style `signs-greek.woff2` covers U+2070–208E for Space Grotesk, but with Noto Sans glyphs; nothing for Space Mono | move | presentation-style |
| fonts/LectureSans-* (5), LectureMono-* (3), make-lecture-fonts.py 173, OFL-IBMPlex.txt (195 KB) | IBM Plex cut and completed (⁺ ⁻ ⁿ), renamed per OFL | none | move | presentation-style (S2 sets code in Lecture Mono; Lecture Sans is its fallback) |
| components/figure-look/FigureSerif-{Regular,Italic,Bold}.woff2, OFL.txt (125 KB) | STIX General as the web face of plots | style `slidev/figure-look/`: older cut. The course files changed in 38eea11f (22 Dec, after the fixture 2c8f433): superscripts ⁰ ⁴–⁹ ⁺ ⁻, hats over tall letters | move | presentation-style (replace its three files) |
| figures/fonts/SpaceGrotesk-Regular.ttf, git/SpaceGrotesk-{Medium,Bold}.ttf, git/SpaceMono-{Regular,Bold}.ttf (511 KB) | Matplotlib diagram text; source of the superscript cuts | none (fontsource ships woff2 only) | move | presentation-style `mpl/fonts/` |
| package.json devDependencies `@fontsource/space-grotesk`, `@fontsource/space-mono` | the slide faces | presentation-style `dependencies` | delete | — |

### Demos (`lectures/content/components/`)

| Item (path, lines) | What it does | Tools counterpart | Verdict | Goes to |
|--|--|--|--|--|
| demo/demo.css 369 | look of the demo kit: series colours, side column, sizes | none | move | presentation-style `slidev/components/demo/` |
| demo/DemoFrame 50, DemoPlot 92, DemoAxes 34, DemoSlider 94, DemoButtons 64, DemoReadout 37, DemoSym 68 | the chrome every 2027 demo shares | none | move | presentation-style `slidev/components/demo/` |
| demo/useAxis.js 147 | scales and frame of a demo plot in the figure look | style `figure-look.css` has the CSS only | move | presentation-style |
| demo/useDemoSync.js 104 | one demo state in presenter and audience windows (Slidev shared state) | explain3d `engine/sync.js` does this for explainers only, over BroadcastChannel | move | presentation-style (with the kit) |
| demo/usePlay.js 45 | play button on a logarithmic clock | none | move | presentation-style (with the kit) |
| demo/DemoScene3D.vue 360 | an explain3d surface inside a demo | explain3d has `Explain3D.vue`, no embeddable scene | move | slidev-addon-explain3d |
| demo/fmt.js 158 | numbers as the style guide writes them (−, thin spaces, ±) | style lint checks the minus only | move | presentation-style |
| demo/rng.js 48, stats.js 150, fits.js 152 | seeded draws, erf and histograms, least squares | stage `random.js` is a keyed stream with another API | keep | course |
| demo/useData.js 48 | loads `data2027/<name>.json` | none | keep | course |
| demo/gitDiagram.js 51, git-diagram.css 166 | week 5 diagrams | none | keep | course |
| figure-look/figure-look.css 71 | figure classes for SVG plots | style `slidev/figure-look/figure-look.css`: same rules, comments differ | delete | — |

### Figures (`figures/src/`)

| Item (path, lines) | What it does | Tools counterpart | Verdict | Goes to |
|--|--|--|--|--|
| style.py 745 | reads tokens.css; rcParams; completes STIX (thin spaces, sub- and superscripts, italic symbols); `save()` refuses bitmaps and titles, fits crowded ticks; diagram helpers in Space Grotesk; `thousands`, `pm`, `signed`; `edition()` | style `mpl/lecture.mplstyle`, `pstyle.py` (`DARK`, `rc`, `use`): same rc values and the 2027 series. Its README says the completion, refusals and diagrams "stay in the course". | move | presentation-style `mpl/` (about 625 lines); keep paths, `SIZES`, `LEGACY_TITLES`, `edition()` |
| web_fonts.py 212 | writes Figure Serif and the superscript woff2 files | none | move | presentation-style |
| palette_check.py 88 | OKLab distances of the series colours for normal, protan, deutan readers | style `test/generate.test.mjs` computes the same distances for tokens.json | delete | — |

### Global layers and deck setup

| Item (path, lines) | What it does | Tools counterpart | Verdict | Goes to |
|--|--|--|--|--|
| global-top.vue 439 | ⌂ and ☰ menu from `lectures.json`; sets `course-2027`/`look-s2`; foot axis; starts fit | style `slidev/global-top.vue`: the `where:` band only | keep | the menu stays; class, axis and fit go with the theme |
| global-bottom.vue | — | — | — | none in the course |
| setup/mermaid.ts 262 | Mermaid colours and `themeCSS` from the tokens | style has `mermaid-styles.css`, no Mermaid config | move | presentation-style `slidev/setup/` |
| setup/transformers.ts 50 | strips fills from the semantic classDefs | none | move | presentation-style (with mermaid.ts) |
| setup/shiki.ts 82 | runtime grammars; the code colour theme on the tokens | none | move | colour theme to presentation-style; grammar list stays |
| setup/monaco.ts 32, setup/code-runners.ts 80 | editor behaviour; Pyodide figures and tracebacks | none | keep | course |
| vite.config.mts 103 | chunk split for runner decks; figure hash | none | keep | course |

### Gates (`scripts/`)

| Item (path, lines) | What it does | Tools counterpart | Verdict | Goes to |
|--|--|--|--|--|
| check-slides.mjs 586 | built deck: overflow, padding, grid columns, code width and wraps, word spaces, explainers drawn live, formula steps, magic-move steps; screenshots | `course look deck` (presentation-course `lib/look.mjs`): text outside the slide, contrast, figure text size, console errors, picture diff. stage `bin/shots.mjs`: overflow, errors | move | presentation-course `look` |
| check-fonts.mjs 212 | asks Chromium which file drew each text; fails a weight-range rule | none | move | presentation-style (families as an option) |
| check-demos.mjs 319 | presses every demo control; presenter and audience agree; reset; NaN; minus | none | move | presentation-style, with the demo kit |
| check-style.mjs 342, check-style.test.mjs 139 | course style guide: skeleton, notation, demos, quick checks, words, and typography | `presentation-style lint`: minus, unit, filler words, emoji, colours | keep | course rules stay; `minus`, `emoji` use lint; `percent`, `thousands`, `division` move to lint |
| slide-words.mjs 67, slide-load.mjs 378 | words and main elements per main-path slide | none | move | presentation-course (limits stay in the course) |
| timing-model.mjs 118, timing-report.mjs 159 | lecture minutes and countdown | none | keep | course |
| check-fidelity.mjs 68 | every figure a deck shows is vector | none | move | presentation-course `look` |
| check-overview.mjs 132 | overview mounts no video, no backdrop filter | root `test/cover.test.mjs` covers the player's overview placeholder | move | slidev-addon-videos tests, with the player |
| check-runners.mjs 221 | runs every `{monaco-run}` block | none | keep | course |
| check-landing 371, check-site 160, check-ff2026 151, qa-all 137 | the course site and its orchestration | none | keep | course (`qa-all` can call `course check` steps) |

### explain3d pin and patches

| Item (path, lines) | What it does | Tools counterpart | Verdict | Goes to |
|--|--|--|--|--|
| package.json `slidev-addon-explain3d` `#v0.12.1` (package version 0.1.1) | the 3D explainers | `v1.0.0-rc.11` explain3d = v0.12.1 + version bump | keep | settings layer; bump once the patch is released |
| patches/slidev-addon-explain3d@0.1.1.patch 251, `pnpm-workspace.yaml` `patchedDependencies` | axis names clear of tick labels at every view: text widths, quadrilateral gaps, floor-axis names rotated along the edge, height axis may move right, `NAME_T` 20 px above the box, `rotate` passed to Vue and the static SVG | not in rc.11 and not in any toolkit branch (`git log --all -S NAME_T`: none) | move | slidev-addon-explain3d `engine/axes.js`, `scene.js`, `svg.js`, `components/Explain3D.vue` |
| patches/@slidev__client@53.0.0.patch 30, slidev-addon-python-runner@0.1.3.patch 42 | overtime countdown; runner output lines | not toolkit code | keep | course |

### Build, landing, videos, shots

| Item (path, lines) | What it does | Tools counterpart | Verdict | Goes to |
|--|--|--|--|--|
| scripts/gen-entries.mjs 210 | deck entries from decks.json: `theme: ./theme`, hash router, `courseTerm`, `courseWeek`, duration, glossary | none (`talk.py` is in another repo) | keep | course; the `theme:` line becomes a setting |
| build-all 177, build-site 94, build-landing 36, gen-landing 246, dev 67, preview 89, release, week | builds and serves the course site | none | keep | course |
| landing/src core 183, sim 269, fiber 150, rig 62, collisions 216, world 13, shaders 151 | the front-page particle scene | stage `stage/hero/*`, `stage/shaders/*` at rc.11: its descendant; `noise.glsl.js` and `world.js` identical, the rest changed; not exported (`exports` has no `./hero`) | move | slidev-addon-stage: export the hero for a plain page |
| landing/src main.js 120, style.css 164, sound.js 164 | front page; it copies the 2027 colours and imports the course font CSS | none | keep | course; colours and faces from presentation-style |
| components/VideoPlayer.vue 450 | full-bleed clip player | root slidev-addon-videos `components/VideoPlayer.vue` 986: local, HQ, release chain, overview placeholder, volume | delete | — (release address goes to `videos.toml`) |
| scripts/videos.py 579 | sync, fetch, encode, encode-hq, publish, check | `slidev-videos` CLI: the same subcommands on `videos/manifest.toml` | delete | — (check that the manifest keys match first) |
| scripts/shots-diff.py 220, contact-sheets.py 58 | screenshot diff; four slides a sheet | `course look`: diff against accepted pictures, one contact sheet | delete | — (after check-slides moves) |
| .s2-tools/shots.mjs, probe.mjs (untracked) | screenshots for the proposal | stage `bin/shots.mjs` | delete | — |
| render-banner 143, render-gif 154, make-gif.py 81 | landing banner and GIFs | none | keep | course |
| lectures/workbook/docs/stylesheets/course.css 59 | MkDocs colours, typed by hand | style `notes/notes.css` is for MyST | keep | colours from tokens.json |

## 3. What the tools lack

Each entry is a toolkit change needed before the course can drop its copy. Course paths are relative to the course
repository root.

1. **presentation-style, tokens.json: the 2027 lecture token set.** Course `lectures/content/theme/styles/course-2027.css`
   section 1 sets `--bg #0a0c10`, `--fg #f6f8fa`, `--fg-2 #d5dbe3`, `--dim #9ca7b6`, solid `--hair #2b323e`,
   `--hair-strong #4c5666`, `--panel`/`--surface #141922`, `--surface-2 #1f2633`, `--ink`, `--section-ground`,
   `--section-ink`, `--text 1.125rem`, `--title 2.125rem`, paddings, radii and gaps. tokens.json has none of these.
   Add `mark` (= `c3`, from `theme/styles/tokens.css`). For S2, also the ground `#020203` and the number inks
   `#e8f6ff`/`#9fd8ff` (`theme/styles/look-s2.css`): no toolkit file has them. The stage `classic` ground is
   `#050507`.
2. **presentation-style, `slidev/styles/`: the lecture look CSS.** From `theme/styles/course-2027.css` (550 lines),
   then the S2 rules from `theme/styles/look-s2.css`, under one class the theme sets from a headmatter key.
3. **presentation-style, layouts.** The 2027 cover (from term, lecture number, `aims` and the course axis), the 2027
   section slide with the lecture's axis, the 2027 quote. From `theme/layouts/cover.vue`, `section.vue`, `quote.vue`
   and `theme/axis.ts`. The cover reads the course's deck list (`decks.json`). The tools need a prop or headmatter
   key for that list.
4. **presentation-style, fonts: Lecture Mono and Lecture Sans.** Eight woff2 files, `fonts-2027-faces.css`,
   `fonts-2027-signs.css`, `make-lecture-fonts.py` and `OFL-IBMPlex.txt`, all under
   `lectures/content/theme/styles/`. The signs CSS gives one rule per weight, not a weight range. Under S2, Lecture
   Mono is the code face.
5. **presentation-style, superscripts of Space Grotesk and Space Mono.** The six `*-Superscripts-*.woff2` files and
   their faces in `theme/styles/fonts.css`. The toolkit's `signs-greek.woff2` gives these signs Noto Sans glyphs,
   and gives Space Mono none.
6. **presentation-style, Figure Serif.** Replace `slidev/figure-look/FigureSerif-*.woff2` with the files in
   `lectures/content/components/figure-look/` (commit 38eea11f: superscripts ⁰ ⁴–⁹ ⁺ ⁻, hats over tall letters).
   Take `figures/src/web_fonts.py` along, so the files can be made again.
7. **presentation-style, `mpl/`: the figure library.** From `figures/src/style.py`: the STIX completion
   (`_stix_completed`, `_register_fonts`), `save()` with its bitmap, title and tick checks, `panel_label`,
   `thousands`/`pm`/`signed`, and the diagram helpers (`diagram`, `dtext`, `dcode`, `dbox`, `darrow`). The Space
   Grotesk/Mono TTFs from `figures/fonts/` go with them. `pstyle.py` then reads colours from tokens.json, and the
   course keeps its paths and `edition()`.
8. **presentation-style, `slidev/components/demo/`: the demo kit.** `demo.css`, `DemoFrame`, `DemoPlot`, `DemoAxes`,
   `DemoSlider`, `DemoButtons`, `DemoReadout`, `DemoSym`, `useAxis.js`, `useDemoSync.js`, `usePlay.js` and `fmt.js`,
   all from `lectures/content/components/demo/`. Also `scripts/check-demos.mjs`, as the kit's check, with the deck
   list as an argument.
9. **slidev-addon-explain3d: the axis-name patch.** `patches/slidev-addon-explain3d@0.1.1.patch`, applied to
   `engine/axes.js`, `engine/scene.js`, `engine/svg.js` and `components/Explain3D.vue`. Then a tag the course can pin.
   Add `DemoScene3D.vue` (`lectures/content/components/demo/`) as an embeddable scene component.
10. **presentation-style, Mermaid and code colours.** `lectures/content/setup/mermaid.ts`, `setup/transformers.ts`,
    the colour theme part of `setup/shiki.ts`, and `theme/mermaid-config.md` as documentation.
11. **presentation-style: a font check.** `scripts/check-fonts.mjs`: which file drew each text
    (`CSS.getPlatformFontsForNode`), and a family with both a weight range and single weights. Families should be an
    option.
12. **presentation-style lint: three typography rules.** `percent` (no space before %), `thousands` (thin space from
    five digits) and `division` ("/" between digits), from `scripts/check-style.mjs`.
13. **presentation-course `look deck`: the checks of `scripts/check-slides.mjs`.** Padding, a grid column overflowing
    its cell, code wider than its block, a word or two wrapped alone, word spaces under half width, explainers not
    drawn live, formula steps overlapping, magic-move steps, runner lines wider than the editor. Also the vector-only
    figure rule of `scripts/check-fidelity.mjs`.
14. **presentation-course: slide load.** `scripts/slide-words.mjs` and `scripts/slide-load.mjs` (words, main elements,
    cards, table size, code lines, formula steps per main-path slide). The limits are options.
15. **slidev-addon-stage: export the hero.** `stage/hero/*` and `stage/shaders/*` under a subpath (`./hero`) usable on
    a page without Slidev, so `landing/src/{core,sim,fiber,rig,collisions,world}.js` and `landing/src/shaders/` can go.
16. **slidev-addon-videos (root): the course's player behaviour.** Check that the rc.11 player covers
    `scripts/check-overview.mjs` (no `<video>` in the overview, no media request on opening it), and take the check
    into its tests.

## 4. Course settings layer

What stays in the course once the items above are released:

- `package.json`: pins of presentation-style, slidev-addon-stage, slidev-addon-visuals, slidev-addon-explain3d and
  slidev-addon-videos at tags. Course scripts. No font packages.
- `lectures/content/theme/` is gone. Decks name `theme: ./node_modules/presentation-style/slidev` (set in
  `scripts/gen-entries.mjs`).
- `lectures/content/styles/course.css` (from `look-s2.css`): the look's name and the few values the course chooses
  over the tokens. No colour, face or size the tools define.
- Headmatter keys written by `gen-entries.mjs`: `title`, `titleTemplate`, `favicon`, `courseTerm`, `courseWeek`,
  `duration`, the look key, the deck list for the cover's axis.
- `lectures/content/course-look.json` (new, small): the `aims` words (now `AIM_WORDS` in `cover.vue`), the course
  title and home link.
- `lectures/content/global-top.vue`: the ⌂ and ☰ lecture menu only.
- `lectures/content/setup/`: `monaco.ts` (behaviour), `code-runners.ts`, the grammar list of `shiki.ts`.
- `figures/src/style.py`: output path, `sizes.json`, `legacy_titles.json`, `edition()`, and an import of the
  toolkit's `pstyle`.
- `decks.json` flags (`edition`, `style`, `draft`) and limits for the slide-load and style gates; `course.yml` for
  `course check` and `course look`.
- `videos.toml` and `videos/manifest.toml` for the `slidev-videos` CLI.
- Course content stays as it is: slides, components of single lectures, `rng.js`, `stats.js`, `fits.js`,
  `useData.js`, the git diagrams, data, the landing page, the workbook.
