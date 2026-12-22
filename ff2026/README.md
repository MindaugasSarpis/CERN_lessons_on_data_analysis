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
  students' `main`: nothing from an unmerged pull request is published or runs. Open
  pull requests are listed with their number and link (`run: pr`).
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

## Updating to a newer commit (a pull request merged)

1. `commit:` and `as_of:` in `projects.yml` → the new commit of the students' `main`.
2. The merged project: move its entry from `run: pr` to a full entry (text from its
   README on main), pick its figure and run mode; for `live`, write its notebook.
3. Build, `check-ff2026.mjs`, `run-ff2026-notebooks.mjs`; all green before the push.
