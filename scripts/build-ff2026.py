#!/usr/bin/env python3
"""build-ff2026.py: the student projects of autumn 2026 at <site>/ff2026/.

Reads ff2026/projects.yml (the curated text of every project, its figure and
its run mode) and the student repository at the commit pinned there, and
writes, under --out (default dist/ff2026):

  index.html                 every project, by run mode; open pull requests last
  <slug>/index.html          one page per project (slug = folder, lower case, '-')
  img/<Folder>.jpg           its figure, from the pinned commit
  web/<Folder>/              a project that is a web page: its files, as committed
  lab/                       JupyterLite (Pyodide) with one notebook per `live`
                             project (ff2026/notebooks/<Folder>.ipynb) and a copy
                             of that student's folder at the pinned commit
  fonts/, ff.css             the course's type and colours (tokens.css)

Rules the build enforces (the owner, 15 Dec 2026):
  - only the pinned commit is read, and it must be on the student repo's main:
    nothing from an unmerged pull request is published;
  - a project marked `figure: null` publishes no figure (Letizia Puddu's, until
    the owner decides);
  - a project's files in lab/ and web/ stay under 20 MB.

Usage:
  python scripts/build-ff2026.py [--out dist/ff2026] [--base /<repo>] [--no-lab] [--only A,B] [--extra f.yml]
    --no-lab   skip JupyterLite (the pages only)
    --only     build only these folders (a quick local build)
    --extra    a YAML list of project entries replacing or adding to projects.yml's (trying a new entry)
Needs: pyyaml, pillow; for lab/ also jupyterlite-core, jupyterlite-pyodide-kernel,
jupyter-server, jupyterlab-widgets (ff2026/build-requirements.txt).
"""
from __future__ import annotations

import argparse
import fnmatch
import html
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
FF = ROOT / "ff2026"
CACHE = ROOT / ".ff2026-cache"
MAX_PROJECT_BYTES = 20 * 1024 * 1024
# never copied into lab/: media and documents the notebooks do not read
LAB_SKIP = ["*.mp4", "*.mov", "*.webm", "*.pdf", "*.docx", "*.pptx", "*.key", "*.zip",
            "*.png", "*.jpg", "*.jpeg", "*.gif", "*.webp", ".gitignore", "__pycache__", ".ipynb_checkpoints"]

MODES = {
    "live": ("Runs in the browser", "The analysis runs in this browser (Pyodide); nothing is installed."),
    "web": ("Web page", "The project is a web page; it is hosted here as committed."),
    "results": ("Results", "Figures and results only."),
    "pr": ("Pull request open", "Not merged yet; nothing from it is published here."),
    "progress": ("In progress", "The folder on main holds no project yet."),
}
ORDER = ["live", "web", "results", "pr", "progress"]
STLITE = "1.14.0"   # @stlite/browser on jsDelivr (0.86 fails on newer Streamlit calls, e.g. plotly_chart(width=...))


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def slug(folder: str) -> str:
    return folder.lower().replace("_", "-")


def git(*args, cwd=None) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def checkout(repo: str, commit: str) -> Path:
    """The student repository at `commit`, which must be on its main."""
    dest = CACHE / "students"
    if not (dest / ".git").exists():
        CACHE.mkdir(exist_ok=True)
        subprocess.run(["git", "clone", "-q", "--filter=blob:none", "--no-checkout",
                        f"https://github.com/{repo}.git", str(dest)], check=True)
    if git("rev-parse", "HEAD", cwd=dest) == commit and not git("status", "--porcelain", cwd=dest):
        return dest      # already there (and checked when it was checked out)
    try:
        git("cat-file", "-e", f"{commit}^{{commit}}", cwd=dest)
    except subprocess.CalledProcessError:
        git("fetch", "-q", "origin", "main", cwd=dest)
    git("fetch", "-q", "origin", "main", cwd=dest)
    r = subprocess.run(["git", "merge-base", "--is-ancestor", commit, "origin/main"], cwd=dest)
    if r.returncode != 0:
        sys.exit(f"build-ff2026: {commit} is not on {repo}'s main; only merged work is published")
    git("-c", "advice.detachedHead=false", "checkout", "-q", "--force", commit, cwd=dest)
    git("clean", "-qfdx", cwd=dest)
    return dest


def tree_bytes(path: Path) -> int:
    return sum(f.stat().st_size for f in path.rglob("*") if f.is_file()) if path.is_dir() else path.stat().st_size


def copy_filtered(src: Path, dst: Path, skip: list[str], keep: list[str]) -> None:
    for f in sorted(src.rglob("*")):
        rel = f.relative_to(src)
        if any(fnmatch.fnmatch(part, pat) for part in rel.parts for pat in skip) and not any(
                fnmatch.fnmatch(str(rel), k) for k in keep):
            continue
        if f.is_file():
            (dst / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dst / rel)


def figure(src: Path, out: Path) -> tuple[int, int]:
    im = Image.open(src)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    im = im.convert("RGB")
    im.thumbnail((1600, 1600))
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, "JPEG", quality=86, optimize=True, progressive=True)
    return im.size


def notebook_png(nb: Path, n: int, dst: Path) -> Path:
    """The n-th PNG output (0-based) of a committed notebook, for a figure the student
    kept only as a notebook output; written to dst (removed after the JPEG is made)."""
    import base64
    pngs = [o["data"]["image/png"] for c in json.loads(nb.read_text(encoding="utf-8"))["cells"]
            for o in c.get("outputs", []) if "image/png" in o.get("data", {})]
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(base64.b64decode(pngs[n]))
    return dst


def fonts(out: Path) -> str:
    """Copy the course's faces (fontsource, latin + latin-ext) and return their @font-face rules."""
    rules = []
    for pkg, family, weights in (("space-grotesk", "Space Grotesk", (400, 500, 600)), ("space-mono", "Space Mono", (400,))):
        files = ROOT / "node_modules" / "@fontsource" / pkg / "files"
        for w in weights:
            for subset, rng in (("latin-ext", "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"),
                                ("latin", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD")):
                name = f"{pkg}-{subset}-{w}-normal.woff2"
                if not (files / name).exists():
                    sys.exit(f"build-ff2026: {files / name} missing (run pnpm install)")
                (out / "fonts").mkdir(parents=True, exist_ok=True)
                shutil.copy2(files / name, out / "fonts" / name)
                rules.append(f"@font-face{{font-family:'{family}';font-style:normal;font-display:swap;font-weight:{w};"
                             f"src:url(fonts/{name}) format('woff2');unicode-range:{rng}}}")
    return "\n".join(rules)


# ---------------------------------------------------------------- pages

def head(title: str, depth: int, base_url: str) -> str:
    up = "../" * depth
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="Semester projects of the autumn 2026 course Best Research and Data Analysis Practices from CERN, Vilnius University.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Ccircle cx='8' cy='8' r='5' fill='%237dd3fc'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{up}ff.css">
</head><body>
<div class="grain" aria-hidden="true"></div>
<main class="wrap">
"""


def foot(cfg: dict, base_url: str, depth: int) -> str:
    c = cfg["commit"]
    return f"""<footer class="foot">
  <p>Code, data and figures: the students' repository
  <a href="https://github.com/{esc(cfg['repo'])}/tree/{c}">{esc(cfg['repo'])}</a> at commit
  <a href="https://github.com/{esc(cfg['repo'])}/commit/{c}"><code>{c[:7]}</code></a> ({esc(cfg['as_of'])}).
  Pull requests open on that day are listed, not published.</p>
  <p><a href="{base_url}/">Course page</a> · <a href="{'../' * depth}">All projects</a></p>
</footer>
</main>
</body></html>
"""


def mode_of(p: dict) -> str:
    return p.get("run", "results")


def run_href(p: dict, depth: int) -> str | None:
    up = "../" * depth
    m = mode_of(p)
    if m == "live":
        return f"{up}lab/notebooks/index.html?path={p['folder']}.ipynb"
    if m == "web":
        return f"{up}web/{p['folder']}/{p['web'].get('entry', 'index.html')}"
    return None


def card(p: dict, cfg: dict, has_img: bool) -> str:
    m = mode_of(p)
    label = MODES[m][0]
    if m == "pr":
        pr = p["pr"]
        return f"""<a class="card card-primary pad-tight pcard" href="https://github.com/{esc(cfg['repo'])}/pull/{pr}">
  <p class="kicker">{esc(p['name'])}</p>
  <h3>Pull request #{pr}</h3>
  <p class="meta"><span class="badge pr">Open, not merged</span></p>
</a>"""
    if m == "progress":
        return f"""<a class="card card-primary pad-tight pcard" href="https://github.com/{esc(cfg['repo'])}/tree/{cfg['commit']}/{esc(p['folder'])}">
  <p class="kicker">{esc(p['name'])}</p>
  <h3><code>{esc(p['folder'])}/</code></h3>
  <p class="meta"><span class="badge">In progress</span></p>
</a>"""
    img = (f'<img src="img/{esc(p["folder"])}.jpg" alt="" loading="lazy" width="{p["_img"][0]}" height="{p["_img"][1]}">'
           if has_img else '<div class="noimg" aria-hidden="true"></div>')
    tags = "".join(f"<li>{esc(t)}</li>" for t in p.get("tags", [])[:4])
    return f"""<a class="card card-primary pad-tight pcard" href="{slug(p['folder'])}/">
  {img}
  <p class="kicker">{esc(p['name'])}</p>
  <h3>{esc(p['title'])}</h3>
  <p class="q">{esc(p.get('question') or '')}</p>
  <p class="meta"><span class="badge {m}">{label}</span></p>
  <ul class="tags">{tags}</ul>
</a>"""


def index_page(cfg: dict, projects: list[dict], base_url: str) -> str:
    by = {m: [p for p in projects if mode_of(p) == m] for m in ORDER}
    heads = {
        "live": ("Runs in the browser", "Each notebook calls the student's own code on their committed data, or on open data fetched from its public address, inside this browser (Pyodide). A first run loads Python and the packages it needs."),
        "web": ("Web pages", "Projects whose result is a web page or app, hosted as committed."),
        "results": ("Results", "Projects that cannot run in a browser (each page says why): their figures and results."),
        "pr": ("Pull requests not merged yet", "Listed with a link to the pull request; nothing from them is published here until they are merged."),
        "progress": ("In progress", "Folders on the main branch with no project in them yet."),
    }
    n_main = sum(1 for p in projects if mode_of(p) not in ("pr", "progress"))
    sections = []
    for m in ORDER:
        if not by[m]:
            continue
        h, sub = heads[m]
        cards = "\n".join(card(p, cfg, bool(p.get("_img"))) for p in by[m])
        sections.append(f"""<section class="block">
  <h2 class="block-head"><span class="block-key">{len(by[m])}</span> <span class="block-name">{esc(h)}</span></h2>
  <p class="lead">{esc(sub)}</p>
  <div class="grid-3 gap-md mt-md">
{cards}
  </div>
</section>""")
    return head("Student projects, autumn 2026 · Best Research and Data Analysis Practices from CERN", 0, base_url) + f"""<header class="hero">
  <p class="kicker">Best Research and Data Analysis Practices from CERN · Autumn 2026</p>
  <h1 class="title">Student projects</h1>
  <p class="sub">{n_main} projects on the repository's main branch, {len(by['pr'])} more in open pull requests, {len(by['progress'])} in progress.
  Commit <a href="https://github.com/{esc(cfg['repo'])}/commit/{cfg['commit']}"><code>{cfg['commit'][:7]}</code></a>, {esc(cfg['as_of'])}.</p>
</header>
{''.join(sections)}
""" + foot(cfg, base_url, 0)


def project_page(cfg: dict, p: dict, base_url: str) -> str:
    m = mode_of(p)
    repo, c = cfg["repo"], cfg["commit"]
    folder_url = f"https://github.com/{repo}/tree/{c}/{p['folder']}"
    fig = (f'<figure class="fig"><img src="../img/{esc(p["folder"])}.jpg" alt="{esc(p.get("figure_alt") or p["title"])}" '
           f'width="{p["_img"][0]}" height="{p["_img"][1]}"><figcaption>{esc(p.get("figure_caption") or "")} '
           f'Figure: {esc(p["name"])}, <code>{esc(p["figure"])}</code>.</figcaption></figure>') if p.get("_img") else ""
    href = run_href(p, 1)
    if m == "live":
        params = p.get("params") or ""
        run = f"""<div class="card card-primary pad-tight run">
  <h2>Run it</h2>
  <p>{esc(MODES['live'][1])} The notebook calls {esc(p['name'].split()[0])}'s code at the pinned commit{(' and lets you change ' + esc(params)) if params else ''}.</p>
  <p><a class="button" href="{href}">Open the notebook &#8594;</a> <span class="dim">{esc(p.get('load_note') or 'First load: Python and its packages, about 10–30 s.')}</span></p>
</div>"""
    elif m == "web":
        # web.pages: a project with several pages lists each (entry: the button's page)
        pages = "".join(f'<li><a href="../web/{esc(p["folder"])}/{esc(pg["file"])}">{esc(pg["label"])}</a></li>'
                        for pg in p["web"].get("pages", []))
        pages = f'<ul class="pages">{pages}</ul>\n  ' if pages else ""
        run = f"""<div class="card card-primary pad-tight run">
  <h2>Open it</h2>
  <p>{esc(p['web'].get('note') or MODES['web'][1])}</p>
  {pages}<p><a class="button" href="{href}">Open the page &#8594;</a></p>
</div>"""
    else:
        run = f"""<div class="card card-primary pad-tight run">
  <h2>Results only</h2>
  <p>{esc(p.get('reason') or MODES['results'][1])}</p>
</div>"""
    extra = ""
    if p.get("also_web"):
        w = p["also_web"]
        extra = f'<p><a href="../web/{esc(p["folder"])}/{esc(w.get("entry", "index.html"))}">{esc(w.get("label", "The project's web page"))} &#8594;</a></p>'
    pr_note = ""
    if p.get("pr"):
        pr_note = (f'<p class="dim">Pull request <a href="https://github.com/{esc(repo)}/pull/{p["pr"]}">#{p["pr"]}</a> '
                   f'({esc(p.get("pr_title") or "")}) was open on {esc(cfg["as_of"])}; this page shows the main branch only.</p>')
    tags = "".join(f"<li>{esc(t)}</li>" for t in p.get("tags", []))
    licence = f" Licence: {esc(p['data_licence'])}." if p.get("data_licence") else ""
    return head(f"{p['title']} · {p['name']} · Student projects 2026", 1, base_url) + f"""<header class="phead">
  <p class="kicker"><a href="../">Student projects 2026</a> · {esc(p['name'])}</p>
  <h1>{esc(p['title'])}</h1>
  <ul class="tags">{tags}</ul>
</header>
{fig}
<div class="grid-2 gap-md mt-md">
  <div class="card card-primary pad-tight">
    <h2>Question</h2>
    <p>{esc(p.get('question') or '')}</p>
  </div>
  <div class="card card-primary pad-tight">
    <h2>Result</h2>
    <p>{esc(p.get('result') or '')}</p>
  </div>
  <div class="card card-primary pad-tight">
    <h2>Data</h2>
    <p>{esc(p.get('data') or '')}.{licence}</p>
  </div>
  {run}
</div>
<section class="credit">
  <p>Project, code and figure: <strong>{esc(p['name'])}</strong>. Folder at the pinned commit:
  <a href="{folder_url}"><code>{esc(p['folder'])}/</code></a>.</p>
  {extra}
  {pr_note}
</section>
""" + foot(cfg, base_url, 1)


# ---------------------------------------------------------------- lab / web

def percent_to_ipynb(text: str, subs: dict) -> str:
    """A notebook written as a percent-format .py file (`# %%` code cells,
    `# %% [markdown]` cells of `# ` lines) → .ipynb JSON, outputs empty.
    `{{key}}` in the text is replaced by subs[key]."""
    for k, v in subs.items():
        text = text.replace("{{" + k + "}}", v)
    cells, cur = [], None
    for line in text.splitlines():
        if line.startswith("# %%"):
            cur = {"cell_type": "markdown" if "[markdown]" in line else "code", "lines": []}
            cells.append(cur)
        elif cur is not None:
            if cur["cell_type"] == "markdown":
                line = line[2:] if line.startswith("# ") else line.lstrip("#")
            cur["lines"].append(line)
    nb_cells = []
    for c in cells:
        while c["lines"] and not c["lines"][-1].strip():
            c["lines"].pop()
        src = [l + "\n" for l in c["lines"]]
        if src:
            src[-1] = src[-1][:-1]
        cell = {"cell_type": c["cell_type"], "metadata": {}, "source": src}
        if c["cell_type"] == "code":
            cell.update(execution_count=None, outputs=[])
        nb_cells.append(cell)
    nb = {"cells": nb_cells, "nbformat": 4, "nbformat_minor": 5,
          "metadata": {"kernelspec": {"name": "python", "display_name": "Python (Pyodide)", "language": "python"},
                       "language_info": {"name": "python"}}}
    return json.dumps(nb, indent=1, ensure_ascii=False)


def stlite_page(p: dict, src: Path) -> str:
    w = p.get("web") or p.get("also_web")
    files = {}
    for pat in w["files"]:
        for f in sorted(src.glob(pat)):
            if f.is_file():
                files[str(f.relative_to(src))] = f
    entry = w["stlite"]
    js_files = []
    for rel, f in files.items():
        if f.suffix in (".py", ".txt", ".csv", ".md", ".toml", ".json"):
            js_files.append(f"{json.dumps(rel)}: {json.dumps(f.read_text(encoding='utf-8'))}")
        else:
            js_files.append(f"{json.dumps(rel)}: {{url: {json.dumps(rel)}}}")
    # extra_files: {name: text} written beside the student's files, e.g. a launcher
    # that runs the student's own importer on committed data before the app
    for rel, text in w.get("extra_files", {}).items():
        js_files.append(f"{json.dumps(rel)}: {json.dumps(text)}")
    reqs = json.dumps(w.get("requirements", []))
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p['title'])} · {esc(p['name'])}</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@stlite/browser@{w.get('stlite_version', STLITE)}/build/stlite.css">
</head><body><div id="root"></div>
<script type="module">
import {{ mount }} from "https://cdn.jsdelivr.net/npm/@stlite/browser@{w.get('stlite_version', STLITE)}/build/stlite.js";
mount({{ requirements: {reqs}, entrypoint: {json.dumps(entry)}, files: {{ {", ".join(js_files)} }} }}, document.getElementById("root"));
</script></body></html>
"""


def build_web(p: dict, src: Path, out: Path) -> int:
    dst = out / "web" / p["folder"]
    w = p.get("web") or p.get("also_web")
    if w.get("stlite"):
        copy_filtered(src, dst, LAB_SKIP, w.get("keep", []))
        (dst / "index.html").write_text(stlite_page(p, src), encoding="utf-8")
    else:
        shutil.copytree(src / w["path"], dst, dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns(*w.get("skip", ["*.mp4", "*.mov", "*.pdf"])))
        entry = w.get("entry", "index.html")
        if entry != "index.html" and not (dst / "index.html").exists():
            # the folder's own address opens the entry page too
            (dst / "index.html").write_text(
                f'<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={esc(entry)}">'
                f'<link rel="canonical" href="{esc(entry)}"><a href="{esc(entry)}">{esc(entry)}</a>\n', encoding="utf-8")
    return tree_bytes(dst)


def build_lab(cfg: dict, projects: list[dict], students: Path, out: Path, sizes: dict) -> None:
    live = [p for p in projects if mode_of(p) == "live"]
    with tempfile.TemporaryDirectory() as tmp:
        content = Path(tmp) / "content"
        content.mkdir()
        shutil.copy2(FF / "notebooks" / "ff2026_helper.py", content / "ff2026_helper.py")
        for p in live:
            nb = FF / "notebooks" / f"{p['folder']}.py"
            if not nb.exists():
                sys.exit(f"build-ff2026: {p['folder']} is `live` but {nb.relative_to(ROOT)} is missing")
            subs = {"commit": cfg["commit"][:7], "folder_url": f"https://github.com/{cfg['repo']}/tree/{cfg['commit']}/{p['folder']}",
                    "page": f"../../{slug(p['folder'])}/"}
            (content / f"{p['folder']}.ipynb").write_text(percent_to_ipynb(nb.read_text(encoding="utf-8"), subs), encoding="utf-8")
            copy_filtered(students / p["folder"], content / p["folder"], LAB_SKIP + p.get("lab_skip", []), p.get("lab_keep", []))
            n = tree_bytes(content / p["folder"])
            sizes.setdefault(p["folder"], 0)
            sizes[p["folder"]] += n
            if n > MAX_PROJECT_BYTES:
                sys.exit(f"build-ff2026: {p['folder']} copies {n / 1e6:.1f} MB into lab/ (limit 20 MB); add lab_skip patterns")
        lab = out / "lab"
        cmd = [sys.executable, "-m", "jupyter", "lite", "build", "--lite-dir", str(FF / "lite"),
               "--contents", str(content), "--output-dir", str(lab)]
        r = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True)
        if r.returncode != 0:
            print(r.stdout[-3000:], r.stderr[-3000:])
            sys.exit("build-ff2026: jupyter lite build failed")
    for f in lab.rglob("*.map"):
        f.unlink()
    pyodide_banner(lab)
    for junk in (".jupyterlite.doit.db",):
        (lab / junk).unlink(missing_ok=True)


def pyodide_banner(lab: Path) -> None:
    """The notebooks load Python (Pyodide) from a CDN. If this browser cannot reach
    it (offline, a blocking filter), say so at the top of the page instead of
    leaving the kernel spinning."""
    import re
    url = None
    for f in (lab / "extensions" / "@jupyterlite" / "pyodide-kernel-extension").rglob("*.js"):
        m = re.search(r"https://cdn\.jsdelivr\.net/pyodide/v[0-9.]+/full/", f.read_text(encoding="utf-8", errors="ignore"))
        if m:
            url = m.group(0)
            break
    if not url:
        sys.exit("build-ff2026: the Pyodide CDN address was not found in the kernel extension")
    script = f"""<script>(function () {{
  var c = new AbortController(); setTimeout(function () {{ c.abort(); }}, 20000);
  fetch({json.dumps(url + 'pyodide-lock.json')}, {{ method: 'HEAD', cache: 'no-store', signal: c.signal }}).catch(function () {{
    var d = document.createElement('div'); d.setAttribute('role', 'alert'); d.id = 'ff2026-no-python';
    d.style.cssText = 'position:fixed;left:0;right:0;top:0;z-index:100000;padding:12px 18px;background:#fbbf24;color:#050507;font:15px/1.45 system-ui,sans-serif';
    d.textContent = 'Python could not be loaded. These notebooks run Python (Pyodide) from cdn.jsdelivr.net, which this browser cannot reach now (offline, or blocked by a network or browser filter). The project pages show the figures and results.';
    document.body.appendChild(d);
  }});
}})();</script>"""
    for page in (lab / "notebooks" / "index.html", lab / "lab" / "index.html", lab / "tree" / "index.html"):
        if page.exists():
            t = page.read_text(encoding="utf-8")
            page.write_text(t.replace("</body>", script + "\n</body>"), encoding="utf-8")


# ---------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "dist" / "ff2026"))
    ap.add_argument("--base", default="")
    ap.add_argument("--no-lab", action="store_true")
    ap.add_argument("--only", default="", help="folders to build (a quick local build; default all)")
    ap.add_argument("--extra", default="", help="a YAML list of project entries that replace or add to projects.yml's (local tests)")
    a = ap.parse_args()
    out = Path(a.out).resolve()
    base_url = a.base.rstrip("/")
    cfg = yaml.safe_load((FF / "projects.yml").read_text(encoding="utf-8"))
    projects = cfg["projects"]
    if a.extra:
        extra = {e["folder"]: e for e in yaml.safe_load(Path(a.extra).read_text(encoding="utf-8"))}
        projects = [extra.pop(p["folder"], p) for p in projects] + list(extra.values())
    if a.only:
        keep = set(a.only.split(","))
        projects = [p for p in projects if p["folder"] in keep]
    students = checkout(cfg["repo"], cfg["commit"])

    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    css = fonts(out) + "\n" + (ROOT / "lectures/content/theme/styles/tokens.css").read_text(encoding="utf-8") \
        + "\n" + (FF / "site.css").read_text(encoding="utf-8")
    (out / "ff.css").write_text(css, encoding="utf-8")

    sizes: dict[str, int] = {}
    seen = set()
    for p in projects:
        f = p["folder"]
        if f in seen:
            sys.exit(f"build-ff2026: {f} listed twice")
        seen.add(f)
        m = mode_of(p)
        if m not in MODES:
            sys.exit(f"build-ff2026: {f}: run mode {m!r} is not one of {list(MODES)}")
        on_main = (students / f).is_dir()
        if m == "pr":
            if not p.get("pr"):
                sys.exit(f"build-ff2026: {f}: run: pr needs a pr number")
            continue
        if m == "progress":
            if not on_main:
                sys.exit(f"build-ff2026: {f}: run: progress, but the folder is not on main")
            continue
        if not on_main:
            sys.exit(f"build-ff2026: {f} is not on main at {cfg['commit'][:7]}; mark it `run: pr` with its pull request")
        for k in ("name", "title", "question", "result", "data"):
            if not p.get(k):
                sys.exit(f"build-ff2026: {f}: `{k}` is empty")
        if m == "results" and not p.get("reason"):
            sys.exit(f"build-ff2026: {f}: results-only needs a `reason`")
        if p.get("figure"):
            src = students / f / p["figure"].split("#")[0]
            if src.is_file() and src.suffix == ".ipynb" and "#" in p["figure"]:
                src = notebook_png(src, int(p["figure"].split("#")[1]), out / "img" / f"{f}.png")
            if not src.is_file():
                sys.exit(f"build-ff2026: {f}: figure {p['figure']} not in the folder at {cfg['commit'][:7]}")
            p["_img"] = figure(src, out / "img" / f"{f}.jpg")
            (out / "img" / f"{f}.png").unlink(missing_ok=True)
            sizes[f] = sizes.get(f, 0) + (out / "img" / f"{f}.jpg").stat().st_size
        if m == "web" or p.get("also_web"):
            sizes[f] = sizes.get(f, 0) + build_web(p, students / f, out)
            if sizes[f] > MAX_PROJECT_BYTES:
                sys.exit(f"build-ff2026: {f}: web/ is {sizes[f] / 1e6:.1f} MB (limit 20 MB)")
        d = out / slug(f)
        d.mkdir()
        (d / "index.html").write_text(project_page(cfg, p, base_url), encoding="utf-8")

    (out / "index.html").write_text(index_page(cfg, projects, base_url), encoding="utf-8")
    if not a.no_lab:
        build_lab(cfg, projects, students, out, sizes)
    total = tree_bytes(out)
    (CACHE / "sizes.json").write_text(json.dumps({"total": total, "projects": sizes}, indent=1))
    print(f"✓ ff2026 → {out}: {len(projects)} projects, {total / 1e6:.1f} MB"
          + ("" if a.no_lab else f" (lab/ {tree_bytes(out / 'lab') / 1e6:.1f} MB)"))


if __name__ == "__main__":
    main()
