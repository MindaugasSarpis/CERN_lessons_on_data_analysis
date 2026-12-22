# ff2026: the student projects of autumn 2026

The page `<site>/ff2026/` shows every semester project of the autumn 2026 course
(the students' repository `MindaugasSarpis/2026_FF_Student_Projects`, one
`Name_Lastname` folder each) and runs them where a browser can (owner, 15 Dec 2026:
"a page showing all the student projects … where the projects actually run,
interactively"; "deploy on githubpages with ff2026 slug").

| File | What it is |
|--|--|
| `projects.yml` | the pinned commit of the students' main, and per project: name, title, question, result, data and its licence, tags, figure, run mode (header comment = the schema) |
| `notebooks/<Folder>.py` | the "Run it" notebook of a `live` project, percent format (`# %%` cells), turned into `.ipynb` by the build; `{{commit}}` and `{{folder_url}}` filled in |
| `notebooks/ff2026_helper.py` | what the notebooks share: a fresh working copy of the student's folder, running their scripts, `requests` and `huggingface_hub` in the browser |
| `lite/` | JupyterLite settings: dark theme, the app exposed for the headless test |
| `site.css` | the pages' styles (colours and fonts from `tokens.css`, cards as the decks' `card-primary`) |
| `build-requirements.txt` | the Python packages of the build (pinned) |

## Rules (owner, 15 Dec 2026)

- Only the pinned commit is read, and the build refuses a commit that is not on the
  students' `main`: nothing from an unmerged pull request is published or runs.
- Letizia Puddu's figure stays out (`figure: null`: LHCb Unofficial, non-public data)
  until the owner decides.
- No course roster or faculty data. A name is written as the student writes it in their
  README or commits; otherwise from the folder name.
- Every project page credits the student and the data source with its licence; data
  whose licence forbids redistribution is shown as results only.
- A project's files in `lab/` and `web/` stay under 20 MB (the build fails above);
  Pyodide and its packages load from the jsDelivr CDN when a notebook runs, so the
  pages themselves stay small. If the CDN cannot be reached, the notebook page says so.

## Build, check, run

```bash
# any Python environment; on the course machine they are in the micromamba one named `workbook`,
# which `pnpm qa` finds by itself
export FF2026_PYTHON=~/micromamba/envs/workbook/bin/python
$FF2026_PYTHON -m pip install -r ff2026/build-requirements.txt
$FF2026_PYTHON scripts/build-ff2026.py --out .ff2026-dist/ff2026        # --only A,B for a quick build
node scripts/check-ff2026.mjs .ff2026-dist/ff2026 --shots .ff2026-dist/shots   # the gate pnpm qa runs
flock /tmp/slidev-stage-shots.lock node scripts/run-ff2026-notebooks.mjs       # every notebook, cold, headless
```

`pnpm qa` builds and checks the pages (with JupyterLite when `$FF2026_PYTHON` has it);
the deploy build passes `build-all.mjs --ff2026`. Running the notebooks needs the
Pyodide CDN and the data hosts, so it is a local check, like `pnpm qa:runners`.

## Final state (22 December 2026)

The course finished on 22 December 2026. Home merged or closed every student pull request
that day (owner: "Ff 2026 course is done. Merge the pull requests if they don't push too
much in size. Finalize the dashboard."), and the page was pinned to the students' `main` at
`d40b7fa`, then, after the toy-data pull request #96 (below), at `9f30f0f`. The address `<site>/ff2026/` stays as it is (the 2027 plan keeps it). A folder
without a project to show is listed by name with one neutral line (`run: listed`).

The open items of 15 December, settled with the conservative choice (Home, 22 Dec 2026):

- **Letizia Puddu's figure** stays withheld (`figure: null`): LHCb Unofficial, non-public data.
- **Archigos (Adomas Ramanauskas)**: the data set states no licence (ksgleditsch.com asks only
  for a citation), so it is no longer copied onto the site; his project is results only. The
  site serves it over plain http, which a page on github.io cannot read, so the notebook
  cannot fetch it from there either. The notebook was removed (`git log` has it).
- **Figures**: Adomas Ramanauskas, none; Ignas Derzanauskas keeps the plot taken from his
  committed notebook (`Scripts/A321_Analysis.ipynb#11`), his own simulator data.
- **Jokubas Jurgaitis's Live now tab** stays in his dashboard (his code is not changed); the
  note says it works only when the dashboard runs on a computer (stops.lt sends no CORS headers).
- **Eglė Indičianskytė's route tool** is not hosted: results only for the tool; her analysis
  notebook runs on the ten routes she exported.
- **Povilas Slizius's User-Agent**: his Oura download script is not run on the page; nothing
  on the page sends a User-Agent of his.
- **A link to `/ff2026/`** from the course landing page or the workbook: not added.
- **Ferdinand Frey's `daten/preise.csv`** (24 MB) is over the 20 MB limit for `lab/`; his
  notebook downloads it from raw.githubusercontent.com at the pinned commit (CORS allowed).

The projects merged on 22 December:

- **Aidas Kriščiūnas, Jokubas Kristapavicius, Vejas Urbonas, Ausrine Zvirblyte**: results only.
  Aidas's survey microdata are not in the repository; Jokubas's photographs are private and his
  table is a pandas pickle, which the page does not open; Vejas's and Ausrine's pipelines run
  native programs or scrape sites.
- **Vejas Urbonas's incident records** (from the Aviation Safety Network, © Flight Safety
  Foundation) were replaced in his folder by toy records with the same columns and counts
  (owner: "If it's some proprietary data, just replace it with toy data and merge"; students'
  PR #96, his `make_toy_data.py`); the old files remain in that repository's history. His globes
  and risk explorer now show the toy records, so they are not hosted; his figure is an aggregate
  rate chart of the real records.
- **Ausrine Zvirblyte's README** gained the notice the AlphaFold Server Output Terms ask for (PR #96).
- **Ausrine Zvirblyte's `report.html`** is not hosted, and her figure is the tree of the NCBI
  sequences, not an AlphaFold output; the licence line names the AlphaFold Server Output Terms
  (non-commercial) for the structures and the pLDDT values quoted.
- **Gytis Alcauskas**: his `website/` is hosted as committed (web); his Python pipeline takes
  33 s natively in its third step, too slow to run in the browser.
- **Gustavas Mikalauskas, Karolis Boguska** and three other folders without a project: listed.

## Updating to a newer commit (a pull request merged)

1. `commit:` and `as_of:` in `projects.yml` → the new commit of the students' `main`.
2. A newly merged project: a full entry (text from its README on main), its figure and
   run mode; for `live`, its notebook.
3. Build, `check-ff2026.mjs`, `run-ff2026-notebooks.mjs`; all green before the push.
