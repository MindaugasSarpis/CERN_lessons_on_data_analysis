# From the 2026 to the 2027 site: plan of the switch

22 December 2026. A plan; nothing in it is done. When it is deployed is
decided by the owner. `<site>` is
`https://mindaugassarpis.github.io/CERN_lessons_on_data_analysis`.

## 1. The rule

An address that was given to students keeps its content. The 2026 edition
stays where it is, and the 2027 edition gets a folder of its own, `/2027/`.
Only the front page changes. No old address needs a redirect.

The reason is the workbook: 2026 and 2027 use the same page names
(`lectures/lecture_1/` to `lecture_9/`; `seminars/seminar_01/` and
`seminar_03/` to `seminar_09/`) for different content. A redirect cannot
serve both, so one edition has to have another folder. The deck slugs do not
collide (`07-data-visualisation` is 2026, `06-data-visualisation` is 2027),
but in 2028 they would.

## 2. What stands where

| Address | Today | After the switch |
|--|--|--|
| `/` | the 2026 lectures | the 2027 lectures, with a link "Autumn 2026" to `/2026/` |
| `/2026/` | – | the front page of today, its links pointing to the addresses below |
| `/01-orientation/` … `/09-hardware-fitting-reproducibility/` | the nine decks of 2026 | unchanged |
| `/all/`, `/all/10-…/` … `/all/16-…/` | every deck, the seven not taught in 2026 | unchanged |
| `/workbook/…` | the 2026 workbook: 22 pages and its data files | unchanged |
| `/ff2026/…` | the student projects | unchanged; still built from the pinned commit |
| `/ataskaita/` | the report page | unchanged |
| `/2027/` | – | the 2027 lectures (the same list as `/`) |
| `/2027/01-information-and-data/` … `/2027/14-machine-learning/` | – | the 2027 decks, each from its release day |
| `/2027/workbook/…` | – | the 2027 workbook |
| `/2027/all/` | – | every 2027 deck, drafts included, not indexed |

The ☰ menu of a deck finds the workbook and the front page one folder above
the deck (`global-top.vue`), so it is right in both editions without a change.

**Redirects:** one kind, for 2027 only. A draft stands at
`/2027/all/<slug>/`; when it is released it moves to `/2027/<slug>/`, and the
build leaves a small page at the old address that forwards, with the slide
number after `#` kept.

## 3. How the 2026 edition is kept

**Recommended: an archive, built once.** A tag `edition-2026` on `main` after
the last correction of 2026. From that tag the present build makes the site;
the parts of 2026 (decks, `all/`, `workbook/`, `ataskaita/`, the front page
as `2026/`) go into one archive, attached to a GitHub release, its SHA-256
written in the repository. Every later deploy unpacks it and adds 2027 beside
it. A change of theme, component or Slidev version for 2027 then cannot touch
a 2026 page, and the build does not make sixteen old decks each time. A
correction to 2026 is made on a branch from the tag and gives a new archive.

The alternative, both editions built from one tree on every deploy, needs a
second copy of the 2026 workbook sources and keeps the old decks open to
every change of the shared theme.

The student projects are not in the archive: they are still being merged.

**The videos** are served from the release `videos`; that release must stay.
Pyodide and Mermaid come from public addresses with a fixed version.

## 4. A size problem to solve first

GitHub states a limit of 1 GB for a published site. Every deck today carries
a copy of all figures of the course:

| | Figures, all | A deck now | A deck with its own figures only |
|--|--|--|--|
| `main` (2026) | 50 MB, 376 files | about 57 MB | not measured |
| `ff2027` | 75 MB, 692 files | 81 to 108 MB (14 decks: 1.2 GB) | 7 to 43 MB (14 decks: 0.23 GB) |

The sixteen 2026 decks are thus about 0.9 GB unpacked already (0.35 GB as the
packed upload of the last deploy; which of the two GitHub counts was not
found out). The two editions together would not fit unpacked. `build-all.mjs`
therefore gets a step that deletes from each built deck the figures its own
files do not name. The numbers of the last column come from such a search in
the present builds; the step itself is not written. The fidelity gate already
fails a missing image; it has to run on the pruned decks.

## 5. The steps

| Step | What | Seen by students |
|--|--|--|
| 1 | Prune the figures of each deck; gates | nothing |
| 2 | Collect the list of the 2026 addresses from the live site (section 6) | nothing |
| 3 | Last corrections of 2026; tag `edition-2026`; the archive and its SHA-256 | nothing |
| 4 | Merge `ff2027` into `main` with the new build: 2026 from the archive, 2027 under `/2027/` as drafts, `/` still the 2026 page | `/2027/all/` exists, linked from nowhere |
| 5 | The switch: one field in `decks.json` says which edition is on the front page | `/` shows 2027, `/2026/` shows 2026 |
| 6 | Each week `pnpm week <N>`, as in 2026, writing to `/2027/` | the week's lecture and seminar |

`ff2027` must not be merged into `main` before step 4 is built: with the
present build the 2027 workbook pages would replace the 2026 pages of the same
name.

To change for step 4: `build-all.mjs`, `gen-landing.mjs`, `check-landing.mjs`,
`week.mjs`, `gen-review.mjs`, `mkdocs.yml` (`site_url`), `qa.yml`, and the
texts "Autumn 2026" and "16 lectures", which the front page has fixed or counts
over both editions. The workbook's `index.md` and `seminars/overview.md` still
describe 2026 and are rewritten for 2027.

**Back:** step 5 is undone by setting the field back and deploying again;
nothing of 2026 was moved.

## 6. How it is checked

1. **The list of addresses** (`scripts/addresses-2026.json`), read from the
   live site before step 3: the front page's links, the workbook's
   `sitemap.xml` (22 pages today) and every file the pages link to, the nine
   and seven decks, every page of `/ff2026/`; for each its title and, for a
   workbook page, its `#` anchors.
2. **Before a deploy**, in CI: every address of the list exists in the built
   site, with the same title and anchors; every 2026 file has the SHA-256 it
   has in the archive; no 2027 file was written outside `/2027/`, `/` and
   `/assets/`. One missing address stops the deploy.
3. **In a browser**, on the built site under its real prefix: one 2026 deck
   opened at a slide number, its ☰ menu to the seminar and to the front page,
   a Python block run, a video; one 2027 deck, the same; `/`, `/2026/`,
   `/2027/`, `/ff2026/` on a phone's width.
4. **After the deploy**: the same list against the live site, each address
   200 with its title. "Deployed" is said only then.
5. The size of the built site, unpacked, is printed and fails above 0.9 GB.

## 7. For the owner to decide

1. The 2027 edition under `/2027/`, as here (recommended), or its decks at
   the root as in 2026. The workbook needs a folder of its own either way.
2. The 2026 edition as an archive (recommended) or built on every deploy.
3. One line on top of each 2026 workbook page, "Autumn 2026. The present
   course: `<site>`". It has to be in the last 2026 build, before the tag.
   Default: yes.
4. The day of step 5. Steps 1 to 4 change nothing a student sees and can be
   done at any time after the last correction of 2026.
