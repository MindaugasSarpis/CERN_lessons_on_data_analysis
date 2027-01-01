# Best Research and Data Analysis Practices from CERN

A university course (the 2027 edition: 14 lectures and 14 seminars) delivered as interactive [Slidev](https://sli.dev) decks with a companion [MkDocs](https://www.mkdocs.org) student workbook. The published site is a list page plus **one independently built deck per lecture**, so students (especially on mobile) download only the lecture they open. The autumn 2026 edition stays at its addresses as an archive ([docs/site-editions.md](docs/site-editions.md)).

- **Live site**: https://mindaugassarpis.github.io/CERN_lessons_on_data_analysis; the decks at `<site>/2027/<slug>/`, the workbook at `<site>/2027/workbook/`
- **Deck manifest**: `lectures/content/decks.json`: which lectures exist, their order and their blocks. The decks with `"edition": 2027` are built; those of 2026 are listed only.
- **Course spine**: 🔧 tool-agnosticism · ♻️ reproducibility · ⚙️ automation · 📁 efficient work with data & files.
- **Tools**: this repository holds the content. The theme, the slide components and every build script and gate are packages of [presentation_tools](https://github.com/MindaugasSarpis/presentation_tools), pinned in `package.json`: `presentation-style`, `slidev-addon-course` and `presentation-course` (the `course` command). After `pnpm install` their documentation is in `node_modules/<package>/README.md`; the course's settings are in `course.yml`.

## Setup

Prerequisites: Node.js 22.12+, pnpm (any recent one: it switches itself to the version pinned in `package.json`), and (for the workbook + figure pipeline) micromamba or conda.

```bash
pnpm install                    # Slidev, the packages, Playwright's Chromium
```

Python environments (micromamba): **`figures`** is the canonical one for the figure pipeline (`pnpm figures --only <family> --python ~/micromamba/envs/figures/bin/python`; another env rewrites the SVGs); **`workbook`** builds the MkDocs workbook (found by the build by itself; the check alone: `pnpm exec course slides workbook-check`). `env.yaml` is an older all-in-one env, kept for reference.

## Everyday workflows

### Edit a lecture

```bash
pnpm dev 05-git             # serve one lecture (a slug or a part of it)
pnpm dev                    # list all decks
pnpm check --changed        # the gates on the slides your edit touches, in seconds
pnpm review 07-describing   # one deck: build, overflow gate, screenshots, contact sheets, timing line
pnpm review 07-describing --since prev   # + the slides changed since the run before (or a folder, or a git ref)
pnpm preview 2027           # the whole edition on this machine: http://localhost:4827/
```

Lecture sources live in `lectures/content/slides/NN_Title.md`. Decks are always served/built through a generated entry (`deck.<slug>.md`) that carries the theme, the addons and the look — never run Slidev on a bare `slides/NN_*.md`.

### Quality gates (run before pushing)

```bash
pnpm qa                              # every gate on every deck; before a merge
pnpm qa --only 06-data-visualisation # one deck
pnpm qa --changed-since origin/main  # only the decks whose slides changed vs main (what CI does)
pnpm qa:shots                        # also write .qa-shots/<slug>/slide-NNN.png for visual review
pnpm timing:check                    # every week must fill its 2h lecture + 2h seminar slot
```

**`pnpm qa` (no overflow, vector figures, the style guide, the look, the fonts, the list page) and `pnpm timing:check` (content sized to the slots) are the tests.** Both also run in CI on every push to `main` and on pull requests (`.github/workflows/qa.yml`), with `pnpm qa` scoped to the decks whose slides changed since the last green `main` run; a green run on `main` goes on to deploy the site. Which slides a change touches, and what each gate checks: `node_modules/presentation-course/README.md`.

### Colours

One file sets the colours of decks, figures, list page and workbook: the look named in `course.yml` (`slides.look`). A look of the course's own is `lectures/content/looks/<name>.json`; `pnpm look preview --look course-2027,<name>` puts two side by side, `pnpm look check` finds colours typed by hand.

### Figures, videos, workbook

```bash
pnpm figures --only <family> --python ~/micromamba/envs/figures/bin/python   # figures/src/ → lectures/content/public/figures/viz_*.svg
pnpm figures:lhcb       # regenerate the synthetic LHCb D⁰→K⁻π⁺ spectrum/fit figures
pnpm videos:fetch <url> --name <Name> --used-in LNN    # then videos:encode + videos:publish
pnpm exec course slides workbook-check   # build the workbook strictly; writes its course.css and steps.js
cd lectures/workbook && mkdocs serve     # the workbook while you write (mkdocs + mkdocs-material)
```

Scripted figure outputs are committed; decks never run Python at build time.

### Full build

```bash
pnpm site:build         # the site as deployed → dist/: the 2026 archive, 2027 under /2027/, /ff2026/, then the checks
pnpm site:check <site-url>   # the same checks on the live site
pnpm build --edition 2027    # only the 2027 decks, their list page and the workbook → dist/
pnpm build:landing --edition 2027   # only the list page (WebGL + static fallback)
```

`dist/404.html` of the archive sends old deck addresses on to the decks of 2026.

## Adding or removing a lecture

Everything is driven by `lectures/content/decks.json`, so the checklist is short:

**Add**
1. Create `lectures/content/slides/NN_Title.md` — copy the frontmatter + cover/quote/motivation skeleton from an existing lecture (authoring conventions are in `CLAUDE.md`; `LX_Python_Interactive.md` is the template for interactive-Python slides). The skeleton of a 2027 deck is in `docs/style-guide.md`, section 2.
2. Add `{ "slug": "NN-short-name", "title": "…", "block": "A", "srcs": ["NN_Title.md"], "edition": 2027, "style": 2027, "timing": "notes" }` to `decks.json` (a key of `blocks` for `block`) — array order is delivery order; the landing page, per-deck nav, entries, and timing gate all follow automatically.
3. Write its glossary table `lectures/content/glossary/2027/NN.md`, the seminar brief `lectures/workbook/docs/seminars/seminar_NN.md` (declare **~120 min**) and a workbook page + nav line in `lectures/workbook/mkdocs.yml`.
4. `pnpm dev <slug>` to author, `pnpm check --changed` after an edit, then `pnpm qa --only <slug>` and `pnpm timing:check`.

**Remove**
1. Delete the deck's entry from `decks.json` and delete the slide source (git history keeps it).
2. Delete its seminar brief and the workbook nav line.
3. `pnpm timing:check` — only manifest-listed files gate, so nothing lingers.

## Repository map

```
course.yml                       # settings of the tools: content, look, addons, the site and its frozen parts
config/                          # what the gates read: allowed bitmaps and colours, addresses and checksums of the archives
lectures/content/decks.json      # the manifest: decks, order, blocks, editions
lectures/content/slides/         # one markdown file per lecture, both editions; cut slides in parked/NN_cut_slides.md, whole parked decks in parked/decks/
lectures/content/components/     # the lectures' own demos and figures (shared ones: slidev-addon-course)
lectures/content/looks/          # looks of the course's own
lectures/content/public/figures/ # committed figure assets (viz_*.svg are scripted)
figures/src/                     # the figure families behind `pnpm figures`
landing/                         # the list page's WebGL scene (Three.js + Vite)
scripts/                         # the course's own scripts: videos, the LHCb figures, the student projects page
lectures/workbook/               # MkDocs workbook (seminar pages, lecture pages, overview)
ff2026/                          # source of the student projects page of autumn 2026 (published as a frozen asset)
videos/manifest.toml             # video pipeline manifest (raw/web files are gitignored)
docs/                            # style guide, recipes, delivery log; specs and plans in docs/superpowers/
misc/                            # course admin (grading scripts; grade CSVs are gitignored)
```

## Deployment

One branch: **`main`**. Every push to `main` runs `.github/workflows/qa.yml`, which chains the two gates → build → deploy to GitHub Pages, so a push is live about 8 minutes later **only if the gates pass** — a red run deploys nothing and the previous site stays up. Pull requests run the gates only. To publish:

```bash
git push origin main            # QA gates → build → deploy, ~8 min
```

Keep unfinished edits on a branch and open a PR (the gates run there too). To redeploy without a new commit: `gh workflow run qa.yml --ref main`. The old `ff2026` (work) and `bs2026` (deploy) branches are frozen at the 2026-09-06 cutover; nothing deploys from them.

Every lecture of 2027 is live from the start: each deck with `"edition": 2027` is deployed, whatever its `draft` says. (In 2026 the lectures were released one at a time with the `draft` flag: `docs/authoring.md`, "Releasing lectures during the semester".)
