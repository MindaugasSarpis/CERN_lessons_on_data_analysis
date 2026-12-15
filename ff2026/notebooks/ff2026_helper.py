"""Helpers shared by the FF2026 "Run it" notebooks (JupyterLite, Pyodide).

Every notebook works on a fresh copy of the student's folder, so a change of a
parameter never touches the files the page serves, and Restart + Run All
always starts from the commit the page names.
"""
import os
import runpy
import shutil
import sys
import warnings
from pathlib import Path

HOME = Path.cwd()
# the students' code ran with their own versions; deprecation notices of the
# browser's newer packages are not part of their results
warnings.filterwarnings("ignore", category=DeprecationWarning)
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", message=".*deprecated.*")


def workdir(folder):
    """Copy the student's folder to /tmp/run/<folder>, chdir into it, return its path."""
    src = HOME / folder
    dst = Path("/tmp/run") / folder
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(src, dst)
    os.chdir(dst)
    return dst


def run(script, *, path=()):
    """Run one of the student's scripts as `python <script>` would, from the working copy."""
    script = Path(script).resolve()
    for p in (str(script.parent), *map(str, path)):
        if p not in sys.path:
            sys.path.insert(0, p)
    global namespace
    namespace = runpy.run_path(str(script), run_name="__main__")   # the script's variables, if wanted


def fresh_import(*names):
    """Forget the student's modules, so the next import runs them again (they work at import time)."""
    for n in names:
        sys.modules.pop(n, None)


def show(*images, width=760):
    """Display image files the student's code saved."""
    from IPython.display import Image, display
    for im in images:
        display(Image(filename=str(im), width=width))


def enable_requests():
    """Let `requests` work in the browser (synchronous XMLHttpRequest, CORS permitting)."""
    import pyodide_http
    pyodide_http.patch_all()


def notebook_cells(path, skip_magics=True):
    """The code cells of a student's notebook, as text, in order (their `%pip` lines left out)."""
    import json
    cells = json.loads(Path(path).read_text(encoding="utf-8"))["cells"]
    out = []
    for c in cells:
        if c["cell_type"] != "code":
            continue
        src = "".join(c["source"])
        if skip_magics:
            src = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith(("%", "!")))
        out.append(src)
    return out


def hf_shim():
    """A `huggingface_hub` with the two calls the projects use, over plain HTTPS
    (the real package does not run in the browser). Files come from the same
    public addresses: https://huggingface.co/datasets/<repo>/resolve/main/<file>."""
    import json
    import types
    import requests
    enable_requests()
    cache = Path("/tmp/hf")

    def list_repo_files(repo_id, repo_type="dataset", **_):
        kind = "datasets" if repo_type == "dataset" else "models"
        r = requests.get(f"https://huggingface.co/api/{kind}/{repo_id}/tree/main?recursive=true")
        r.raise_for_status()
        return [f["path"] for f in json.loads(r.text) if f["type"] == "file"]

    def hf_hub_download(repo_id, filename, repo_type="dataset", **_):
        kind = "datasets/" if repo_type == "dataset" else ""
        dest = cache / repo_id / filename
        if not dest.exists():
            r = requests.get(f"https://huggingface.co/{kind}{repo_id}/resolve/main/{filename}")
            r.raise_for_status()
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(r.content)
        return str(dest)

    mod = types.ModuleType("huggingface_hub")
    mod.list_repo_files, mod.hf_hub_download = list_repo_files, hf_hub_download
    sys.modules["huggingface_hub"] = mod
    return mod
