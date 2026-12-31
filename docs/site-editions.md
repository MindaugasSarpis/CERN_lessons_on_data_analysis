# The site of two editions

Since 23 December 2026 the site `<site>` =
`https://mindaugassarpis.github.io/CERN_lessons_on_data_analysis` holds two editions.
Plan: `docs/superpowers/specs/2026-12-22-course-2027-site-switch-plan.md`, steps 1 to 4.

| Address | What | Made from |
|--|--|--|
| `/` | the 2027 list (since the switch of 23 Dec 2026) | a copy of `/2027/index.html` |
| `/2026/` | the 2026 front page, with the line naming the present course | the archive's `index.html` |
| `/01-orientation/` … `/09-…/`, `/all/…`, `/workbook/…`, `/ataskaita/`, `/404.html`, `/assets/` | autumn 2026, as deployed from 81fee1b; `/all/` and the workbook pages with the line naming the present course | the archive `edition-2026.tar.gz` |
| `/ff2026/…` | the student projects of 2026 | `scripts/build-ff2026.py`, their pinned commit, on every deploy |
| `/2027/` | the 2027 list: every lecture open | this tree, `build-all.mjs --edition 2027` |
| `/2027/<slug>/` | the 14 decks of 2027, none a draft | the same |
| `/2027/workbook/…` | the 2027 workbook | `lectures/workbook/` |

## The switch of the front page (step 5)

Owner, 23 December 2026: switch now, and a line on the 2026 pages naming the present
course. The field `front` of `lectures/content/decks.json` names the edition of `/`
(`2027`; `2026` or no field: no switch). `scripts/edition-switch.mjs` makes, at deploy
time and from the archive's own files:

- `/` = `/2027/index.html`, its assets read from `/2027/assets/`;
- `/2026/` = the archive's front page, its assets read from `/assets/`;
- under the first line of `/2026/` and `/all/`: "The autumn 2026 edition. The present
  course: autumn 2027 →", linked to `/`; on top of each 2026 workbook page the same as an info box
  of mkdocs-material;
- `/2027/` and `/` name the 2026 edition: "The autumn 2026 edition, its lectures and
  workbook: /2026/" (`build-all.mjs --previous`), until 31 Dec 2026: now `showPrevious`, below.

The archive is not changed: `archive-2026.mjs verify` checks each of these files against
the bytes `edition-switch.mjs` makes of the archive's, and every other file against the
archive's own. The address check (`addresses-2026.json`) checks the old front page at
`/2026/`; `check-site.mjs` checks that `/` is the 2027 list and links `/2026/`, and that
every link of `/`, `/2026/`, `/2027/` and `/all/` into the site answers. The 2026 decks
are as built: their ☰ "Course home" leads to `/`, the 2027 list, which links `/2026/`.
Back: `front: 2026`, deploy.

## The 2026 edition hidden (31 December 2026)

Owner, 31 December 2026: "hide reference to 2026, don't need but keep it accessible just
in case". The field `showPrevious` of `decks.json` (`false`; unset counts as false) makes,
at deploy time:

- no line naming the 2026 edition on `/` and `/2027/` (`build-site.mjs` passes no
  `--previous`); the 2027 workbook's A–Z glossary lists the 2027 decks' terms only
  (`gen-glossary.mjs`);
- every 2026 page at its address as before, with `<meta name="robots" content="noindex">`
  in its head (`edition-switch.mjs`, so `archive-2026.mjs verify` checks these bytes as it
  checks the line; `/all/` and `/ataskaita/` keep their own robots line); every page of
  `/ff2026/` likewise (`build-site.mjs`, after its build); the 2026 workbook's
  `sitemap.xml` and `sitemap.xml.gz` stay, with no page listed;
- `check-site.mjs` 3c: no page a 2027 reader sees (`/`, `/2027/`, each 2027 deck, each
  page of the 2027 workbook's sitemap) links an address outside `/2027/` or names the 2026
  edition.

The 2026 pages keep their own lines naming the present course, linked to `/`. The 2026
decks' ☰ "Course home" leads to `/`. Back: `"showPrevious": true`, deploy.

## The build

`.github/workflows/qa.yml`, job `build`: `node scripts/build-site.mjs --out dist --base /<repo>`.

1. Downloads the release asset `edition-2026.tar.gz` (release `edition-2026`, tag
   `edition-2026` on 81fee1b), checks its SHA-256 against `scripts/archive-2026.sha256`,
   unpacks it into `dist/`.
2. Builds the 2027 edition into `dist/2027/`.
3. Builds `/ff2026/`.
4. Runs `scripts/check-site.mjs dist --archive .site-cache/edition-2026`:
   - every address of `scripts/addresses-2026.json` (570, read from the live site on
     23 Dec 2026) is a file with the same title and, on a workbook page, the same anchors;
   - every file of the archive has its bytes; no other file lies outside `/2027/` and `/ff2026/`;
   - `/2027/` links each 2027 deck of `decks.json`; each deck has its title and the ☰ menu
     of the 2027 decks; every page of the 2027 workbook's sitemap is there;
   - the site is at most 0.9 GB unpacked.

   One failure and nothing is uploaded: the site stays as it was.

Locally (the archive file from the release, or `gh` logged in):

```bash
export PATH=~/micromamba/envs/outreach_talks/bin:$PATH
export MKDOCS=~/micromamba/envs/workbook/bin/mkdocs FF2026_PYTHON=~/micromamba/envs/workbook/bin/python
render-slot node scripts/build-site.mjs --out .site-dist [--archive-file edition-2026.tar.gz]
```

After a deploy, on the live site (each 2026 address 200 with its title and anchors,
the 2027 list, decks, menus and workbook pages):

```bash
node scripts/check-site.mjs https://mindaugassarpis.github.io/CERN_lessons_on_data_analysis
```

## Figures

Slidev copies all of `public/figures/` into every deck. `build-all.mjs` then deletes from
each built deck the figures its own built files do not name (`scripts/prune-figures.mjs`;
`--no-prune` keeps them). A 2027 deck keeps 0.5 to 8.5 MB of figures instead of 75 MB.
The fidelity gate runs on the pruned decks and fails a missing image.

Size: the deploy of 81fee1b was 1.135 GB unpacked (346 MB as the zipped Pages
artifact) and was published, so GitHub does not refuse a site above 1 GB unpacked. The
gate stays at 0.9 GB unpacked all the same.

## The 2026 archive

Made on 23 December 2026 from the Pages artifact of run 51149194348 (CI's build of
81fee1b, the site live then): unpacked, `ff2026/` taken out, figures pruned
(`prune-figures.mjs`; each of the 16 decks kept exactly the figures its sources at 81fee1b
name), packed by `node scripts/archive-2026.mjs pack <dir>` (reproducible: the same tree
gives the same bytes). 0.35 GB unpacked, 98.2 MB packed. Before packing, all 471 of its
addresses in the list had the bytes the live site served.

A 2026 page is never rebuilt from the tree: a change of theme, component, patch or Slidev
version for 2027 cannot reach it (the 3D axis patch of 22 Dec 2026 leaves the 2026 decks
08, 10 and 11 as they were).

**A correction to 2026**: a branch from the tag `edition-2026`, the 2026 build
(`build-all.mjs --base /<repo> --review --all all`, without `--ff2026`), `pack`, a new
release asset, the new `scripts/archive-2026.sha256` committed; re-collect the address list
only if an address or a title changes on purpose.

**A move of the videos**: the 2027 decks read the address at build time,
`VITE_VIDEO_BASE=<url>` (default: the release `videos`); set it in the build step of
`qa.yml`. The archive holds the old address in five built files:
`node scripts/archive-2026.mjs fetch /tmp/a`, then
`node scripts/archive-2026.mjs pack /tmp/a --video-base <url>` writes a new archive and its
checksum; upload it as the release asset (`gh release upload edition-2026 edition-2026.tar.gz --clobber`)
and commit `scripts/archive-2026.sha256` in the same push. The address list stays valid
(titles and anchors do not change).

**If the repository becomes private**: `gh release download` in CI uses the workflow's
token and keeps working; the Pages site stays public.
