# The site of two editions

Since 23 December 2026 the site `<site>` =
`https://mindaugassarpis.github.io/CERN_lessons_on_data_analysis` holds two editions.
Plan: `docs/superpowers/specs/2026-12-22-course-2027-site-switch-plan.md`, steps 1 to 4.

The parts are named in `course.yml` (`site:`), the front page in `lectures/content/decks.json`
(`front`, `showPrevious`). The build and its checks are `course site …` of the package
presentation-course (`node_modules/presentation-course/README.md`, "A course of decks");
this page says what the site is, and why.

| Address | What | Made from |
|--|--|--|
| `/` | the 2027 list (since the switch of 23 Dec 2026) | a copy of `/2027/index.html` |
| `/2026/` | the 2026 front page, with the line naming the present course | the archive's `index.html` |
| `/01-orientation/` … `/09-…/`, `/all/…`, `/workbook/…`, `/ataskaita/`, `/404.html`, `/assets/` | autumn 2026, as deployed from 81fee1b; `/all/` and the workbook pages with the line naming the present course | the archive `edition-2026.tar.gz` |
| `/ff2026/…` | the student projects of 2026 | the archive `ff2026.tar.gz`, not rebuilt at a deploy |
| `/2027/` | the 2027 list: every lecture open | this tree |
| `/2027/<slug>/` | the 14 decks of 2027, none a draft | the same |
| `/2027/workbook/…` | the 2027 workbook | `lectures/workbook/` |

## The switch of the front page (step 5)

Owner, 23 December 2026: switch now, and a line on the 2026 pages naming the present
course. The field `front` of `lectures/content/decks.json` names the edition of `/`
(`2027`; `2026` or no field: no switch). `course site build` makes, from the archive's
own files:

- `/` = `/2027/index.html`, its assets read from `/2027/assets/`;
- `/2026/` = the archive's front page, its assets read from `/assets/`;
- under the first line of `/2026/` and `/all/`: "The autumn 2026 edition. The present
  course: autumn 2027 →", linked to `/`; on top of each 2026 workbook page the same as an info box
  of mkdocs-material (the two texts: `course.yml` `site.switch`);
- `/2027/` and `/` name the 2026 edition: "The autumn 2026 edition, its lectures and
  workbook: /2026/", until 31 Dec 2026: now `showPrevious`, below.

The archive is not changed: the check compares each of these files with the bytes the switch
makes of the archive's, and every other file with the archive's own. The address check looks
for the old front page at `/2026/`, for the 2027 list at `/`, and follows every link of `/`,
`/2026/`, `/2027/` and `/all/` into the site. The 2026 decks are as built: their ☰ "Course
home" leads to `/`, the 2027 list.
Back: `front: 2026`, deploy.

## The 2026 edition hidden (31 December 2026)

Owner, 31 December 2026: "hide reference to 2026, don't need but keep it accessible just
in case". The field `showPrevious` of `decks.json` (`false`; unset counts as false) makes,
at deploy time:

- no line naming the 2026 edition on `/` and `/2027/`; the 2027 workbook's A–Z glossary
  lists the 2027 decks' terms only;
- every 2026 page at its address as before, with `<meta name="robots" content="noindex">`
  in its head (`/all/` and `/ataskaita/` keep their own robots line); every page of
  `/ff2026/` likewise (`hideWithPrevious` in `course.yml`); the 2026 workbook's
  `sitemap.xml` and `sitemap.xml.gz` stay, with no page listed;
- a check: no page a 2027 reader sees (`/`, `/2027/`, each 2027 deck, each page of the
  2027 workbook's sitemap) links an address outside `/2027/` or names the 2026 edition.

The 2026 pages keep their own lines naming the present course, linked to `/`. The 2026
decks' ☰ "Course home" leads to `/`. Back: `"showPrevious": true`, deploy.

## The build

The job `build` behind `.github/workflows/qa.yml` (the reusable workflow `course-site.yml` of
presentation_tools) runs `course site build`:

1. downloads the release asset `edition-2026.tar.gz` (release `edition-2026`, tag
   `edition-2026` on 81fee1b), checks its SHA-256 against `config/archive-2026.sha256`,
   unpacks it into `dist/`;
2. builds the 2027 edition into `dist/2027/` and switches the front page;
3. copies in `/ff2026/`: the asset `ff2026.tar.gz` of the release `ff2026`, its SHA-256 in
   `config/ff2026.sha256`;
4. runs `course site check`:
   - every address of `config/addresses-2026.json` (570, read from the live site on
     23 Dec 2026) is a file with the same title and, on a workbook page, the same anchors;
   - every file of the two archives has its bytes; no other file lies outside `/2027/` and `/ff2026/`;
   - `/2027/` links each 2027 deck of `decks.json`; each deck has its title and the ☰ menu
     of the 2027 decks; every page of the 2027 workbook's sitemap is there;
   - the site is at most 0.9 GB unpacked (`site.maxGB`).

   One failure and nothing is uploaded: the site stays as it was.

Locally (the archive file from the release, or `gh` logged in):

```bash
export PATH=~/micromamba/envs/outreach_talks/bin:$PATH
render-slot pnpm site:build --out .site-dist [--archive-file edition-2026.tar.gz] [--part-file ff2026=ff2026.tar.gz]
```

The workbook's MkDocs is `$MKDOCS`, else the `mkdocs` on the PATH when it has
mkdocs-material, else the one of the micromamba environment `workbook`.

After a deploy, on the live site (each 2026 address 200 with its title and anchors,
the 2027 list, decks, menus and workbook pages):

```bash
pnpm site:check https://mindaugassarpis.github.io/CERN_lessons_on_data_analysis
```

## Figures

Slidev copies all of `public/figures/` into every deck. The build then deletes from each
deck the figures its own built files do not name (`course slides build --no-prune` keeps
them). A 2027 deck keeps 0.5 to 8.5 MB of figures instead of 75 MB.
The fidelity gate runs on the pruned decks and fails a missing image.

Size: the deploy of 81fee1b was 1.135 GB unpacked (346 MB as the zipped Pages
artifact) and was published, so GitHub does not refuse a site above 1 GB unpacked. The
gate stays at 0.9 GB unpacked all the same.

## The 2026 archive

Made on 23 December 2026 from the Pages artifact of run 51149194348 (CI's build of
81fee1b, the site live then): unpacked, `ff2026/` taken out, figures pruned
(each of the 16 decks kept exactly the figures its sources at 81fee1b
name), and packed reproducibly: the same tree gives the same bytes (now
`pnpm exec course site archive pack <dir>`). 0.35 GB unpacked, 98.2 MB packed. Before packing, all 471 of its
addresses in the list had the bytes the live site served.

A 2026 page is never rebuilt from the tree: a change of theme, component, patch or Slidev
version for 2027 cannot reach it (the 3D axis patch of 22 Dec 2026 leaves the 2026 decks
08, 10 and 11 as they were).

**A correction to 2026**: a branch from the tag `edition-2026`, built with the scripts of
that tag (`scripts/build-all.mjs --base /<repo> --review --all all`, without `--ff2026`),
`pnpm exec course site archive pack <dir>` here, a new release asset, the new
`config/archive-2026.sha256` committed; re-collect the address list only if an address or a
title changes on purpose.

**A correction to `/ff2026/`**: `scripts/build-ff2026.py` and `scripts/check-ff2026.mjs`
(`ff2026/README.md`), then `pnpm exec course site archive pack <dir> --part ff2026`, a new
release asset, the new `config/ff2026.sha256` committed.

**A move of the videos**: the 2027 decks read the address at build time,
`VITE_VIDEO_BASE=<url>` (default: the release `videos`); set it in the build step of
`qa.yml`. The archive holds the old address in five built files:
`pnpm exec course site archive fetch /tmp/a`, then
`pnpm exec course site archive pack /tmp/a --video-base <url>` writes a new archive and its
checksum; upload it as the release asset (`gh release upload edition-2026 edition-2026.tar.gz --clobber`)
and commit `config/archive-2026.sha256` in the same push. The address list stays valid
(titles and anchors do not change).

**If the repository becomes private**: `gh release download` in CI uses the workflow's
token and keeps working; the Pages site stays public.
