"""Numbers of week P5, "Git and GitHub" (05-git-and-github).

Run with the canonical environment, isolated:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p5_05_git_and_github.py

What it does, in order:

1. Fetches every downloaded source into the cache outside the repository,
   ~/claude_sessions/data-cache/course2027/p5/, if it is not there yet, and
   checks each cached file against the SHA-256 recorded below (a mismatch
   stops the script). Web pages are kept as fetched; API answers are kept as
   a JSON wrapper {url, status, headers (the few that carry counts), body}.
2. Clones (blobless, master only) ROOT and `datasets/global-temp` into the
   cache if they are missing, and reads them at pinned commits, so a later
   fetch changes no number.
3. Replays the story of the practice repository `co2-2024` with Git, twice,
   in two temporary folders, and checks that the 13 ids agree. For the demos
   the replay also records where README.md is after each step (GitPlaces),
   the 13 commits with their parents and minutes (CommitGraph), and, in
   copies of the three repositories, the two pushes of 11:40 and 11:45 in
   both orders (PushOrder), and Tomas's edit of 11:40 in four places of the
   README with Smiltė's pull of 11:55 (MergeOrConflict); none of this makes a
   commit in the story.
4. Makes commit f89c96f again in a scratch repository with June, the author
   and the message varied (3 x 2 x 2 ids, each Git's and each checked against
   SHA-1 of the commit's text), and the commit after it, 2e63716, on each, for CommitId.
5. Writes lectures/content/data2027/p5.json (name -> value, unit, how,
   source, quote, brief), the demos' files beside it (p5_practice_repo,
   p5_root_pr_graph, p5_diff_table, p5_agent_diff, p5_commit_id,
   p5_push_order, p5_merge_cases) and docs/research/2027/P5-numbers.md.

Git: the replay uses $P5_GIT, else ~/micromamba/envs/gitfr/bin/git (2.56.1,
conda-forge), else `git` on PATH. A second Git ($P5_GIT_OLD, else /usr/bin/git)
is used only to measure the width of the id `git blame` prints.
Python's standard library only. Deterministic: two runs on the same cache
write byte-identical files.
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import io
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from html import unescape
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT_DIR = Path(__file__).resolve().parents[3]
CACHE = Path(os.environ.get("P5_CACHE", Path.home() / "claude_sessions/data-cache/course2027/p5/2026-12-21"))
OUT_DIR = ROOT_DIR / "lectures/content/data2027"
MD_OUT = ROOT_DIR / "docs/research/2027/P5-numbers.md"
CHECKED_ON = "2026-12-21"
CHECKED_ON_WORDS = "21 Dec 2026"

GIT = os.environ.get("P5_GIT") or (
    str(Path.home() / "micromamba/envs/gitfr/bin/git")
    if (Path.home() / "micromamba/envs/gitfr/bin/git").exists() else shutil.which("git"))
GIT_OLD = os.environ.get("P5_GIT_OLD") or "/usr/bin/git"

UA = "course-data-script/1.0 (Python urllib)"

# ---------------------------------------------------------------- sources
# name: (url, file in CACHE, kind, recorded SHA-256 of the cached file)
# kind "raw" = the bytes as served; "api" = JSON wrapper with headers.
SOURCES = {
    "co2_mm_mlo": ("https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv",
                   "co2_mm_mlo.csv", "raw",
                   None),
    "gt_monthly": ("https://raw.githubusercontent.com/datasets/global-temp/main/data/monthly.csv",
                   "global-temp_monthly.csv", "raw", None),
    "gh_repo": ("https://api.github.com/repos/root-project/root", "api/gh_repo.json", "api", None),
    "gh_pr": ("https://api.github.com/repos/root-project/root/pulls/24588", "api/gh_pr.json", "api", None),
    "gh_pr_commits": ("https://api.github.com/repos/root-project/root/pulls/24588/commits?per_page=100",
                      "api/gh_pr_commits.json", "api", None),
    "gh_pr_reviews": ("https://api.github.com/repos/root-project/root/pulls/24588/reviews?per_page=100",
                      "api/gh_pr_reviews.json", "api", None),
    "gh_pr_review_comments": ("https://api.github.com/repos/root-project/root/pulls/24588/comments?per_page=100",
                              "api/gh_pr_review_comments.json", "api", None),
    "gh_pr_issue_comments": ("https://api.github.com/repos/root-project/root/issues/24588/comments?per_page=100",
                             "api/gh_pr_issue_comments.json", "api", None),
    "gh_git_first": ("https://api.github.com/repos/git/git/commits/e83c5163316f89bfbde7d9ab23ca2e25604af290",
                     "api/gh_git_first_commit.json", "api", None),
    "gl_moore": ("https://gitlab.cern.ch/api/v4/projects/lhcb%2FMoore", "api/gl_moore.json", "api", None),
    "gl_moore_merged": ("https://gitlab.cern.ch/api/v4/projects/lhcb%2FMoore/merge_requests?state=merged&per_page=1",
                        "api/gl_moore_merged.json", "api", None),
    "gl_athena": ("https://gitlab.cern.ch/api/v4/projects/atlas%2Fathena", "api/gl_athena.json", "api", None),
    "gl_athena_merged": ("https://gitlab.cern.ch/api/v4/projects/atlas%2Fathena/merge_requests?state=merged&per_page=1",
                         "api/gl_athena_merged.json", "api", None),
    "progit_vc": ("https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control",
                  "web/progit_about_version_control.html", "raw", None),
    "progit_home": ("https://git-scm.com/book/en/v2", "web/progit_home.html", "raw", None),
    "progit_history": ("https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git",
                       "web/progit_short_history.html", "raw", None),
    "gh_blog_secrets": ("https://github.blog/security/application-security/next-evolution-github-advanced-security/",
                        "web/github_blog_39m_secrets.html", "raw", None),
    "drive_versions": ("https://support.google.com/drive/answer/2409045?hl=en",
                       "web/google_drive_versions.html", "raw", None),
    "dropbox_versions": ("https://help.dropbox.com/delete-restore/version-history-overview",
                         "web/dropbox_version_history.html", "raw", None),
}
# ROOT's contributors, anonymous ones included: pages fetched until one is empty.
CONTRIB_URL = "https://api.github.com/repos/root-project/root/contributors?anon=1&per_page=100&page={}"

# Pinned commits of the two clones (the tips on 21 Dec 2026; the clones were made on 17 Dec 2026
# and fetched again on 21 Dec, so the cache folder of 21 Dec links them from its parent).
ROOT_URL = "https://github.com/root-project/root.git"
ROOT_TIP = "eaa32b1fecb69ac0d4168b1790a3ec39ae1c8e3b"
GT_URL = "https://github.com/datasets/global-temp.git"
GT_TIP = "784072905a12e2185617d6a7dc37038239654a0d"

RECORDED_SHA256 = {
    # recorded at the download of 21 Dec 2026
    "co2_mm_mlo.csv": "6b9fb4b215dfc1b83c5248c37c2b6b2d87728600bbd920aaee7bc67b144a52a6",
    "global-temp_monthly.csv": "1f647f0eaef032213746773ff20431ab72fedd71e074171fc0480d8486960912",
    "api/gh_repo.json": "8208d29e851d67fbea4663272577acb2b808f660673fdfa0403feb967e1f16c6",
    "api/gh_pr.json": "1969376f039a461a33f03b1077784d915ad6dcfba6553ad83c625ab95cd7b3e9",
    "api/gh_pr_commits.json": "561be2ee2f49657f8b74748f33689f0d8d8b6fe2815d2f8c129141fb7db523b5",
    "api/gh_pr_reviews.json": "21fb5446e6a0c76a504a16866a2c55a2b8380f5f8e6c715298b2189b8c57db28",
    "api/gh_pr_review_comments.json": "5befb2fca3d2fe768140fdc105a8e983ab9073809778304e5ca49a85f07955b8",
    "api/gh_pr_issue_comments.json": "246d5ad8105d96e175c1e8b562efa3bb9182556479afeb557f2fbc30c388e846",
    "api/gh_git_first_commit.json": "f72712ade0972124603ccd3f9d98bd96c2789a7561e1f6886a64391ebfbab6d0",
    "api/gl_moore.json": "632a4942e2d22f8566927d5c1a2fdcf2675e5e23882d7682ba5decda72cebd2d",
    "api/gl_moore_merged.json": "eee02614bb7dee7037756ecae72880b330f96c8af692e4ba03af2bcc865dabef",
    "api/gl_athena.json": "ac4ee7887cf20e2a4f79bbb47abdbb6070297f4bfe723bc6d4905fa5cb2f75df",
    "api/gl_athena_merged.json": "bb3ce174f88cebb3108ceed4c251da009782951a326631b58ece3954e4535dab",
    "web/progit_about_version_control.html": "170e2f38031473bf00dc49359dc00771b331094b81d70d8aaff7442453746618",
    "web/progit_home.html": "aa7cd2c4fab9c893dba154b827b33d82b4341f2d9f01e22966fc2f727f9d2518",
    "web/progit_short_history.html": "63cbde2e63702de9345340e2fe20d487885eefdeada5c324b1309f7acf50aac0",
    "web/github_blog_39m_secrets.html": "47c2faaf55c52b0b788c97b964f5df3fecdadd76ecef53c8a13746f30fe11078",
    "web/google_drive_versions.html": "c9f12fccc50b12a72f90a8705888dff514bc83e131102b8e4597b35adce5aced",
    "web/dropbox_version_history.html": "f6f2c87cf77349c93638ba244d92ef74571de2211efe7976aed4f424305952af",
    "api/gh_contributors_p1.json": "4fe3da1190523eccd0ca13e10150173649be7e5cf99784f0944b8daacbb7c59b",
    "api/gh_contributors_p2.json": "f7841123cc287fbb52a4dd901079f15427d5c7392869676dee51a61c0e8e881e",
    "api/gh_contributors_p3.json": "622b957132a1a05e790ac56595522c7e5bfa435c61a79bb8095e9028e50a0200",
    "api/gh_contributors_p4.json": "434f9d2f1b403f0a117456e194d0eeb41abc738a5678b43d6a34f26588251802",
    "api/gh_contributors_p5.json": "47fd4c7d3f4664ebf5777e5b7b88411329c7ed54771440dcb8c7bf8966c56e17",
    "api/gh_contributors_p6.json": "8138f9f9818955b008dfdc39d72c3d555e160f28b6744f8d5a897cc6604f2780",
    "api/gh_contributors_p7.json": "611d920ec7303bb496911af448de3ef69df0ca831dba4b44ca15e64ee9956001",
    "api/gh_contributors_p8.json": "0453b4f6967d6e1559ac526105d2e47604d947272399ec9be8a668fb30e7febe",
    "api/gh_contributors_p9.json": "2e69624b6afd31861406b5f845ba881b8645c642e890c3facdfeebae7c325a48",
}

ENTRIES: dict[str, dict] = {}
PROBLEMS: list[str] = []


def put(name, value, unit, how, source, brief=None, quote=None, status="computed"):
    e = {"value": value, "unit": unit, "how": how, "source": source, "status": status}
    if quote is not None:
        e["quote"] = quote
    if brief is not None:
        e["brief"] = brief
    ENTRIES[name] = e


# ---------------------------------------------------------------- fetching
def _get(url: str):
    headers = {"User-Agent": UA}
    if "api.github.com" in url and os.environ.get("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    last = None
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.status, dict(r.headers), r.read()
        except Exception as exc:  # retried, then reported
            last = exc
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"{url}: {last}")


KEEP_HEADERS = ("x-total", "x-total-pages", "x-next-page", "link", "date")


def fetch(url: str, path: Path, kind: str) -> None:
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    status, headers, body = _get(url)
    if kind == "raw":
        path.write_bytes(body)
    else:
        h = {k.lower(): v for k, v in headers.items() if k.lower() in KEEP_HEADERS}
        wrapper = {"url": url, "status": status, "headers": h, "body": json.loads(body)}
        path.write_text(json.dumps(wrapper, indent=1, sort_keys=True, ensure_ascii=False) + "\n",
                        encoding="utf-8")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_sources() -> dict[str, Path]:
    paths = {}
    missing_hash = []
    for name, (url, rel, kind, _) in SOURCES.items():
        p = CACHE / rel
        fetch(url, p, kind)
        got = sha256(p)
        want = RECORDED_SHA256.get(rel)
        if want is None:
            missing_hash.append(f'    "{rel}": "{got}",')
        elif want != got:
            raise SystemExit(f"SHA-256 mismatch for {p}: recorded {want}, now {got}")
        paths[name] = p
    page = 1
    while True:
        rel = f"api/gh_contributors_p{page}.json"
        p = CACHE / rel
        fetch(CONTRIB_URL.format(page), p, "api")
        got = sha256(p)
        want = RECORDED_SHA256.get(rel)
        if want is None:
            missing_hash.append(f'    "{rel}": "{got}",')
        elif want != got:
            raise SystemExit(f"SHA-256 mismatch for {p}")
        paths[f"contrib_{page}"] = p
        if not json.loads(p.read_text(encoding="utf-8"))["body"]:
            break
        page += 1
    if missing_hash:
        print("Record these SHA-256 in RECORDED_SHA256:\n" + "\n".join(missing_hash))
        raise SystemExit(2)
    return paths


def api(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def page_text(p: Path) -> str:
    t = p.read_text(encoding="utf-8", errors="replace")
    t = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", "", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", unescape(t))


def quote_of(p: Path, pattern: str) -> str:
    m = re.search(pattern, page_text(p))
    if not m:
        raise SystemExit(f"{p}: no match for {pattern!r}")
    return m.group(0).strip()


# ---------------------------------------------------------------- git helpers
def git(repo: Path | None, *args, git_bin=None, env=None, check=True) -> str:
    cmd = [git_bin or GIT]
    if repo is not None:
        cmd += ["-C", str(repo)]
    e = dict(os.environ, LC_ALL="C.UTF-8", GIT_CONFIG_NOSYSTEM="1", GIT_PAGER="cat", PAGER="cat")
    e.pop("GIT_DIR", None)
    if env:
        e.update(env)
    r = subprocess.run(cmd + list(args), capture_output=True, text=True, env=e)
    if check and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
    return r.stdout


def git_version(git_bin) -> str:
    return subprocess.run([git_bin, "--version"], capture_output=True, text=True).stdout.split()[-1]


def ensure_clone(url: str, dest: Path, extra: list[str], log: Path) -> None:
    if dest.exists():
        return
    start = time.time()
    r = subprocess.run([GIT, "clone", "--progress", *extra, url, str(dest)],
                       capture_output=True, text=True, env=dict(os.environ, LC_ALL="C.UTF-8"))
    secs = round(time.time() - start)
    du = sum(f.stat().st_size for f in dest.rglob("*") if f.is_file())
    log.write_text(r.stderr + f"\nexit={r.returncode} seconds={secs}\n{du}\t{dest.name}\n", encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit(f"clone of {url} failed")


def clone_log(log: Path) -> dict:
    t = log.read_text(encoding="utf-8", errors="replace")
    secs = int(re.search(r"seconds=(\d+)", t).group(1))
    size = int(re.search(r"^(\d+)\s", t, re.M).group(1))
    recv = re.findall(r"Receiving objects: 100% \((\d+)/\d+\), ([\d.]+ [KMG]iB)", t.replace("\r", "\n"))
    return {"seconds": secs, "bytes_on_disk": size, "receiving": recv[-1] if recv else None}


# ---------------------------------------------------------------- A. ROOT
def root_numbers(paths):
    rb = CACHE / "root-blobless"
    ensure_clone(ROOT_URL, rb, ["--filter=blob:none", "--single-branch", "--branch", "master", "--no-checkout"],
                 CACHE / "clone.log")
    if not git(rb, "rev-parse", "--verify", "-q", "refs/pr/24588", check=False).strip():
        git(rb, "fetch", "-q", "origin", "pull/24588/head:refs/pr/24588")
    git(rb, "cat-file", "-e", ROOT_TIP)
    src_clone = f"blobless clone of {ROOT_URL} (master), read at {ROOT_TIP[:10]}"

    tip_date = git(rb, "log", "-1", "--format=%cI", ROOT_TIP).strip()
    put("root.tip", ROOT_TIP, "commit id", f"the master tip the clone of {CHECKED_ON_WORDS} holds; every count is at this commit",
        src_clone, quote=git(rb, "log", "-1", "--format=%h %cI %s", ROOT_TIP).strip())
    n = int(git(rb, "rev-list", "--count", ROOT_TIP).strip())
    put("root.commits_master", n, "commits", "git rev-list --count <tip>", src_clone, brief=99811)
    put("root.tip_committed", tip_date, "ISO date", "committer date of the tip", src_clone)

    first = git(rb, "rev-list", "--max-parents=0", ROOT_TIP).split()
    f = first[-1]
    line = git(rb, "log", "-1", "--format=%H|%an|%ad|%s", "--date=iso-strict-local", f,
               env={"TZ": "UTC"}).strip().split("|")
    put("root.first_commit.id", f[:7], "short id", "the root commit (no parent) of master", src_clone, brief="16d6408")
    put("root.first_commit.date_utc", line[2], "ISO date, UTC", "author date of the root commit", src_clone,
        brief="2000-05-16T17:00:58")
    put("root.first_commit.author", line[1], "", "author name of the root commit", src_clone, brief="Unknown Author")
    put("root.first_commit.message", line[3], "", "subject of the root commit", src_clone,
        brief="New repository initialized by cvs2svn.")
    put("root.first_commit.log_line",
        git(rb, "log", "--reverse", "--format=%h %ad %an: %s", "--date=short", ROOT_TIP).splitlines()[0], "",
        'git log --reverse --format="%h %ad %an: %s" --date=short | head -1 (Git ' + git_version(GIT) + ")",
        src_clone, brief="16d6408 2000-05-16 Unknown Author: New repository initialized by cvs2svn.")
    put("root.roots", len(first), "commits without a parent", "git rev-list --max-parents=0 <tip>", src_clone)
    tip_day = dt.date.fromisoformat(tip_date[:10])
    days = (tip_day - dt.date(2000, 5, 16)).days
    put("root.days_first_to_tip", days, "days", f"{tip_day} (the tip's commit date) minus 16 May 2000", "calendar",
        brief=9710)
    put("root.commits_per_day", round(n / days, 1), "commits per day", "commits ÷ days", "computed", brief=10.3)
    put("root.years", 2026 - 2000, "years", "2026 − 2000 (caption of slide 21)", "calendar", brief=26)

    repo = api(paths["gh_repo"])["body"]
    put("root.github_size_kib", repo["size"], "KiB (GitHub's `size`)", "repos/root-project/root, field size",
        SOURCES["gh_repo"][0])
    put("root.github_size_GB", round(repo["size"] * 1024 / 1e9, 2), "GB", "size × 1024 ÷ 10⁹",
        SOURCES["gh_repo"][0], brief=1.6)
    put("root.forks", repo["forks_count"], "forks", "repos/root-project/root, forks_count", SOURCES["gh_repo"][0],
        brief=1645)
    put("root.github_licence_field", repo["license"]["spdx_id"] if repo.get("license") else None, "",
        "GitHub's licence detection (it cannot name ROOT's licence)", SOURCES["gh_repo"][0])
    lic = git(rb, "show", f"{ROOT_TIP}:LICENSE")
    lic_q = " ".join(lic.splitlines()[1:4])
    put("root.licence", "LGPL-2.1-or-later", "", "the file LICENSE at the tip, lines 2 to 4", src_clone,
        brief="LGPL 2.1 or later", quote=lic_q)

    contrib = []
    page = 1
    while f"contrib_{page}" in paths:
        contrib += api(paths[f"contrib_{page}"])["body"]
        page += 1
    n_user = sum(1 for c in contrib if c.get("type") != "Anonymous")
    n_anon = sum(1 for c in contrib if c.get("type") == "Anonymous")
    put("root.contributors_with_anonymous", len(contrib), "entries",
        "repos/root-project/root/contributors?anon=1, all pages counted", CONTRIB_URL.format("N"), brief=718)
    put("root.contributors_accounts", n_user, "GitHub accounts", "the same list, type User or Bot",
        CONTRIB_URL.format("N"))
    put("root.contributors_anonymous", n_anon, "entries", "the same list, type Anonymous (e-mail addresses GitHub "
        "links to no account; one person can appear more than once)", CONTRIB_URL.format("N"))

    # the commit read in the opening
    C = "cc20cb7f84fae10b9cbf67d9c2459b105a0d3270"
    meta = git(rb, "log", "-1", "--format=%H%n%P%n%an%n%ae%n%aI%n%cn%n%cI%n%ad", "--date=format:%a %b %d %H:%M:%S %Y %z",
               C).splitlines()
    put("root.cc20cb7.id", meta[0], "commit id", "git log -1 --format=%H", src_clone)
    put("root.cc20cb7.parent", meta[1][:7], "short id", "its one parent", src_clone, brief="25e9e46")
    put("root.cc20cb7.parents", len(meta[1].split()), "parents", "count of %P", src_clone, brief=1)
    put("root.cc20cb7.author", meta[2], "", "%an", src_clone, brief="Robert Hatcher")
    put("root.cc20cb7.committer", meta[5], "", "%cn", src_clone, brief="GitHub")
    au = dt.datetime.fromisoformat(meta[4])
    put("root.cc20cb7.author_date_local", meta[4], "ISO date with zone", "%aI: the zone git show prints", src_clone)
    put("root.cc20cb7.author_date_utc", au.astimezone(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"), "UTC",
        "%aI converted to UTC", src_clone, brief="2026-12-15 10:12:27")
    show = git(rb, "show", "--stat", C)
    date_line = next(l for l in show.splitlines() if l.startswith("Date:"))
    put("root.cc20cb7.show_date_line", date_line, "", f"git show --stat cc20cb7, Git {git_version(GIT)}",
        src_clone, brief="Date:   Tue Dec 15 10:12:27 2026")
    msg = git(rb, "log", "-1", "--format=%B", C).strip().splitlines()
    put("root.cc20cb7.message", msg, "lines", "%B", src_clone)
    stat = [l for l in show.splitlines() if "|" in l or "changed" in l]
    put("root.cc20cb7.stat", stat, "lines", "git show --stat cc20cb7", src_clone)
    num = [l.split("\t") for l in git(rb, "show", "--numstat", "--format=", C).splitlines()]
    files = {p: [int(a), int(d)] for a, d, p in num}
    put("root.cc20cb7.numstat", files, "[insertions, deletions] per file", "git show --numstat", src_clone,
        brief={"core/base/inc/TTimeStamp.h": [19, 9], "core/base/src/TTimeStamp.cxx": [47, 26],
               "core/base/test/CMakeLists.txt": [2, 0], "core/base/test/TTimeStampTests.cxx": [203, 0]})
    put("root.cc20cb7.files", len(files), "files", "numstat rows", src_clone, brief=4)
    put("root.cc20cb7.insertions", sum(v[0] for v in files.values()), "lines", "sum of numstat", src_clone, brief=271)
    put("root.cc20cb7.deletions", sum(v[1] for v in files.values()), "lines", "sum of numstat", src_clone, brief=35)
    oneline = {}
    oneline["2.56 blobless"] = git(rb, "log", "--oneline", "-1", C).strip()
    full = CACHE / "root-full.git"
    if full.exists():
        oneline["2.56 full"] = git(full, "log", "--oneline", "-1", C).strip()
        if Path(GIT_OLD).exists():
            oneline[git_version(GIT_OLD) + " full"] = git(full, "log", "--oneline", "-1", C, git_bin=GIT_OLD).strip()
    put("root.cc20cb7.oneline", oneline, "", "git log --oneline -1 cc20cb7 on the clones (Git picks the width of the "
        "short id from the number of objects)", src_clone, brief="cc20cb7 [core] Fix Y2038 overflow in TTimeStamp")
    H = "core/base/inc/TTimeStamp.h"
    after = git(rb, "show", f"{C}:{H}").splitlines()
    before = git(rb, "show", f"{meta[1]}:{H}").splitlines()
    put("root.TTimeStamp.line55_after", after[54], "", "line 55 at cc20cb7", src_clone,
        brief="   Long64_t fSec;    // seconds since EPOCH (64-bit: no year 2038 overflow)")
    put("root.TTimeStamp.line55_before", before[54], "", "line 55 at 25e9e46", src_clone,
        brief="   Int_t  fSec;      // seconds")
    put("root.TTimeStamp.line2", after[1], "", "line 2 at cc20cb7", src_clone, brief="// Author: R. Hatcher   30/9/2001")
    d = git(rb, "diff", meta[1], C, "--", H).splitlines()
    i = next(k for k, l in enumerate(d) if l.startswith("@@"))
    j = next(k for k in range(i + 1, len(d)) if d[k].startswith("@@"))
    hunk = d[i:j]
    put("root.TTimeStamp.first_hunk", hunk, "lines", "git diff 25e9e46 cc20cb7 -- TTimeStamp.h, the first block",
        src_clone)
    put("root.TTimeStamp.first_hunk_removed_added",
        [sum(1 for l in hunk[1:] if l.startswith("-")), sum(1 for l in hunk[1:] if l.startswith("+"))],
        "[removed, added]", "lines of the first block starting - and +", src_clone, brief=[2, 2])
    path_log = git(rb, "log", "--format=%h %ad", "--date=short", ROOT_TIP, "--", H).splitlines()
    put("root.TTimeStamp.commits_at_path", len(path_log), "commits", f"git log <tip> -- {H}", src_clone, brief=14)
    put("root.TTimeStamp.oldest_at_path", path_log[-1].split()[1], "date", "the oldest of them", src_clone,
        brief="2008-04-03")
    put("root.TTimeStamp.commits_follow", len(git(rb, "log", "--follow", "--format=%h", ROOT_TIP, "--", H).splitlines()),
        "commits", f"git log --follow <tip> -- {H}", src_clone)
    bl = git(rb, "blame", "-L", "55,55", ROOT_TIP, "--", H).rstrip("\n")
    put("root.blame_line55", bl, "", f"git blame -L 55,55 <tip> -- {H} (Git {git_version(GIT)}, blobless clone)",
        src_clone, brief="cc20cb7… (Robert Hatcher 2026-12-15 … 55) Long64_t fSec; …")
    if full.exists():
        put("root.blame_line55_full", git(full, "blame", "-L", "55,55", ROOT_TIP, "--", H).rstrip("\n"), "",
            "the same on the full clone", "full bare clone of master, " + ROOT_TIP[:10])
    blp = git(rb, "blame", "-L", "55,55", meta[1], "--", H).rstrip("\n")
    put("root.blame_line55_before", blp, "", "git blame -L 55,55 25e9e46: who last wrote `Int_t  fSec` before cc20cb7",
        src_clone)

    # the pull request's branch, from the clone (refs/pull/24588/head)
    rows = git(rb, "log", "--reverse", "--format=%h|%p|%an|%aI|%cI|%s|%T", "refs/pr/24588", f"^{ROOT_TIP}").splitlines()
    branch = []
    for r in rows:
        h, p, an, ad, cd, s, tr = r.split("|")
        branch.append({"id": h[:7], "parents": [x[:7] for x in p.split()], "author": an,
                       "author_utc": dt.datetime.fromisoformat(ad).astimezone(dt.timezone.utc).strftime("%Y-%m-%d %H:%M"),
                       "committer_utc": dt.datetime.fromisoformat(cd).astimezone(dt.timezone.utc).strftime("%Y-%m-%d %H:%M"),
                       "subject": s, "tree": tr[:10]})
    put("root.pr.branch_commits", branch, "commits", "git log --reverse refs/pull/24588/head ^master (times in UTC)",
        src_clone + " plus refs/pull/24588/head")
    put("root.pr.branch_count", len(branch), "commits", "rows of the list above", src_clone, brief=7)
    m = [b for b in branch if len(b["parents"]) == 2]
    put("root.pr.merge_on_branch", m[0]["id"] + " parents " + " ".join(m[0]["parents"]), "", "the one commit with two "
        "parents on the branch", src_clone, brief="2e0f1ad parents f8dd03b 0769ce4")
    msg2 = git(rb, "log", "-1", "--format=%B", m[0]["id"]).strip().splitlines()
    put("root.pr.merge_on_branch_message", msg2, "lines", "its full message", src_clone)
    trees = {b["id"]: b["tree"] for b in branch if b["id"] in ("0769ce4", "f8dd03b", "2e0f1ad")}
    put("root.pr.same_tree_0769ce4_f8dd03b_2e0f1ad", len(set(trees.values())) == 1, "",
        "the three commits have the same tree: f8dd03b is 0769ce4 with its message reworded (same author time, "
        "later committer time), and the merge 2e0f1ad joins the two and changes no line", src_clone)
    num138 = [l.split("\t") for l in git(rb, "show", "--numstat", "--format=", "138c42e").splitlines()]
    put("root.pr.add_unit_tests", {p: [int(a), int(dd)] for a, dd, p in num138}, "[insertions, deletions]",
        "git show --numstat 138c42e", src_clone,
        brief={"core/base/test/TTimeStampTests.cxx": [203, 0], "core/base/test/CMakeLists.txt": [2, 0]})
    base = git(rb, "merge-base", ROOT_TIP, "refs/pr/24588").strip()
    put("root.pr.merge_base", base[:7], "short id", "git merge-base master refs/pull/24588/head", src_clone,
        brief="e9d8214")
    put("root.pr.merge_base_date_utc", dt.datetime.fromisoformat(git(rb, "log", "-1", "--format=%cI", base).strip())
        .astimezone(dt.timezone.utc).strftime("%Y-%m-%d %H:%M"), "UTC", "its committer date", src_clone,
        brief="2026-12-10 19:39")
    put("root.pr.commits_base_to_parent", int(git(rb, "rev-list", "--count", f"{base}..{meta[1]}").strip()), "commits",
        "git rev-list --count e9d8214..25e9e46 (25e9e46 included, e9d8214 not)", src_clone, brief=54)

    pr = api(paths["gh_pr"])["body"]
    U = SOURCES["gh_pr"][0]
    put("root.pr.title", pr["title"], "", "pulls/24588, title", U,
        brief="[core] Widen TTimeStamp::fSec to Long64_t to fix the year-2038 overflow")
    put("root.pr.from", pr["head"]["label"], "", "head.label", U, brief="nusense:rhatcher/fix_year_2038")
    put("root.pr.into", f"{pr['base']['repo']['owner']['login']}:{pr['base']['ref']}", "", "base", U,
        brief="root-project:master")
    # the two repositories and the two branches, each by its own name (CommitGraph prints them)
    put("root.pr.into_repo", pr["base"]["repo"]["full_name"], "", "base.repo.full_name", U)
    put("root.pr.into_branch", pr["base"]["ref"], "", "base.ref", U)
    put("root.pr.from_repo", pr["head"]["repo"]["full_name"], "", "head.repo.full_name", U)
    put("root.pr.from_branch", pr["head"]["ref"], "", "head.ref", U)
    put("root.pr.opened_by", pr["user"]["login"], "", "user.login", U)
    put("root.pr.created_utc", pr["created_at"], "UTC", "created_at", U, brief="2026-12-11 21:22")
    put("root.pr.merged_utc", pr["merged_at"], "UTC", "merged_at", U, brief="2026-12-15 10:12")
    put("root.pr.merged_by", pr["merged_by"]["login"], "", "merged_by.login", U, brief="jblomer")
    put("root.pr.commits", pr["commits"], "commits", "commits", U, brief=7)
    put("root.pr.files_add_del", [pr["changed_files"], pr["additions"], pr["deletions"]], "[files, +, −]",
        "changed_files, additions, deletions", U, brief=[4, 271, 35])
    created = dt.datetime.fromisoformat(pr["created_at"].replace("Z", "+00:00"))
    merged = dt.datetime.fromisoformat(pr["merged_at"].replace("Z", "+00:00"))
    at_open = sum(1 for b in branch if b["committer_utc"] <= created.strftime("%Y-%m-%d %H:%M"))
    put("root.pr.commits_when_opened", at_open, "commits", "branch commits with a committer time before created_at",
        U + " + clone", brief=3)

    def span(a, b):
        s = int((b - a).total_seconds())
        return f"{s // 86400} d {s % 86400 // 3600} h {s % 3600 // 60} min {s % 60} s"
    put("root.pr.open_for", span(created, merged), "", "merged_at − created_at", U, brief="3 d 12 h 50 min")
    reviews = api(paths["gh_pr_reviews"])["body"]
    rv = [{"user": r["user"]["login"], "state": r["state"], "utc": r["submitted_at"], "body": r["body"]} for r in reviews]
    put("root.pr.reviews", rv, "", "pulls/24588/reviews", SOURCES["gh_pr_reviews"][0])
    appr = next(r for r in reviews if r["state"] == "APPROVED")
    ta = dt.datetime.fromisoformat(appr["submitted_at"].replace("Z", "+00:00"))
    put("root.pr.opened_to_approved", span(created, ta), "", "approval − created_at", U, brief="2 d 21 h 44 min")
    put("root.pr.approved_utc", appr["submitted_at"], "UTC", "the APPROVED review", SOURCES["gh_pr_reviews"][0],
        brief="2026-12-14 19:06")
    rc = api(paths["gh_pr_review_comments"])["body"]
    put("root.pr.line_comments", [{"user": c["user"]["login"], "utc": c["created_at"], "path": c["path"],
                                   "body": c["body"]} for c in rc], "", "pulls/24588/comments",
        SOURCES["gh_pr_review_comments"][0])
    ic = api(paths["gh_pr_issue_comments"])["body"]
    tr = next(c for c in ic if c["body"].startswith("## Test Results"))
    tb = re.sub(r"[\u2000-\u200b\u202f\u00a0]", " ", tr["body"])  # GitHub's figure and thin spaces
    tests = re.search(r"(\d[\d ]*) tests\s+(\d[\d ]*) ✅\s+(\d+) 💤\s+(\d+) ❌", tb)
    runs = re.search(r"(\d[\d ]*) runs\s+(\d[\d ]*) ✅\s+(\d+) 💤\s+(\d+) ❌", tb)
    commit_of = re.search(r"Results for commit (\w+)", tb).group(1)
    put("root.pr.tests", int(tests.group(1).replace(" ", "")), "tests", "the bot's 'Test Results' comment",
        SOURCES["gh_pr_issue_comments"][0], brief=3869, quote=tests.group(0))
    put("root.pr.test_runs", int(runs.group(1).replace(" ", "")), "runs", "the same comment",
        SOURCES["gh_pr_issue_comments"][0], brief=75886, quote=runs.group(0))
    put("root.pr.tests_failed", int(tests.group(4)) + int(runs.group(4)), "failed", "the ❌ counts",
        SOURCES["gh_pr_issue_comments"][0], brief=0)
    put("root.pr.tests_for_commit", commit_of, "", "'Results for commit …' in the same comment",
        SOURCES["gh_pr_issue_comments"][0])
    put("root.pr.other_comments", [{"user": c["user"]["login"], "utc": c["created_at"], "body": c["body"]}
                                   for c in ic if c is not tr], "", "issues/24588/comments without the bot",
        SOURCES["gh_pr_issue_comments"][0])

    # halving
    chain, k = [n], n
    while k > 1:
        k = math.ceil(k / 2)
        chain.append(k)
    put("root.halving_chain", chain, "commits left", "ceil(k ÷ 2) from the count to 1", "computed",
        brief=[99811, 49906, 24953, 12477, 6239, 3120, 1560, 780, 390, 195, 98, 49, 25, 13, 7, 4, 2, 1])
    put("root.halvings", len(chain) - 1, "tests", "steps of the chain", "computed", brief=17)
    # the first test of git bisect (For the Curious): why it leaves 49 991 commits and not half of them
    known = f"^{first[-1]}"
    bv = dict(l.split("=") for l in git(rb, "rev-list", "--bisect-vars", ROOT_TIP, known).replace("'", "").splitlines())
    total = int(bv["bisect_all"])
    reach = int(git(rb, "rev-list", "--count", bv["bisect_rev"], known).strip())
    if total - reach - 1 != int(bv["bisect_good"]) or reach - 1 != int(bv["bisect_bad"]):
        raise RuntimeError("git bisect's counts are not the commits up to the tested one and the rest")
    put("root.bisect.candidates", total, "commits", "git rev-list --count <tip> ^16d6408: every commit but the one known "
        "to be right", src_clone)
    put("root.bisect.first_test", [bv["bisect_rev"][:10], reach, int(bv["bisect_good"]), int(bv["bisect_bad"]),
                                   int(bv["bisect_steps"])],
        "[commit, commits up to it, left if right, left if wrong, steps after it]",
        "git rev-list --bisect-vars <tip> ^16d6408; Git prints the larger of the two counts, 'left to test after this'",
        src_clone)
    near = "9813ecf7dfbd9111db582cad03b8f5e0c3770170"
    put("root.bisect.a_commit_at_the_half", [near[:10], int(git(rb, "rev-list", "--count", near, known).strip())],
        "[commit, commits up to it]", "a commit at the half exists; Git takes the first it finds within 1 part in 1024 of "
        "the half (function approx_halfway, bisect.c): |2 x commits up to it - all| < all / 1024", src_clone)
    put("root.bisect.off_the_half", [abs(2 * reach - total), round(total / 1024, 1)], "[|2 x 49897 - 99889|, 99889 / 1024]",
        "the first is smaller, so the commit is accepted", "computed")
    put("pow2.16_17", [2 ** 16, 2 ** 17], "", "2¹⁶, 2¹⁷", "computed", brief=[65536, 131072])
    c16, k = [16], 16
    while k > 1:
        k //= 2
        c16.append(k)
    put("halving.16", c16, "commits left", "16 halved to 1", "computed", brief=[16, 8, 4, 2, 1])

    return {"branch": branch, "base": base[:7], "parent": meta[1][:7], "n": n, "count_between":
            ENTRIES["root.pr.commits_base_to_parent"]["value"]}


# ---------------------------------------------------------------- Y2038
def y2038():
    mx = 2 ** 31 - 1
    put("y2038.max_int32", mx, "s", "2³¹ − 1", "computed", brief=2147483647)
    put("y2038.patterns_3bit", [2 ** 3, 2 ** 3 - 1], "[patterns, largest]", "2³, 2³ − 1", "computed", brief=[8, 7])
    days, rem = divmod(mx, 86400)
    put("y2038.days_remainder", [days, rem], "[days, s]", "divmod(2³¹ − 1, 86 400)", "computed", brief=[24855, 11647])
    h, r2 = divmod(rem, 3600)
    mnt, s = divmod(r2, 60)
    put("y2038.remainder_hms", [h, mnt, s], "[h, min, s]", "11 647 s split", "computed", brief=[3, 14, 7])
    ep = dt.datetime(1970, 1, 1, tzinfo=dt.timezone.utc)
    put("y2038.end", (ep + dt.timedelta(seconds=mx)).strftime("%Y-%m-%d %H:%M:%S UTC"), "",
        "1 Jan 1970 + 2³¹ − 1 s", "computed", brief="2038-01-19 03:14:07 UTC")
    put("y2038.wrap", (ep + dt.timedelta(seconds=-2 ** 31)).strftime("%Y-%m-%d %H:%M:%S UTC"), "",
        "1 Jan 1970 − 2³¹ s", "computed", brief="1901-12-13 20:45:52 UTC")
    put("y2038.min_int32", -2 ** 31, "s", "−2³¹", "computed", brief=-2147483648)
    yrs = (2 ** 63 - 1) / (365.25 * 86400)
    put("y2038.int64_years", round(yrs / 1e9, 1), "billion years", "(2⁶³ − 1) ÷ (365.25 × 86 400 s)", "computed",
        brief=292)
    put("y2038.hatcher_years", 2026 - 2001, "years", "2026 − 2001 (line 2 of the header, 30/9/2001)", "computed",
        brief=25)


# ---------------------------------------------------------------- B. the practice repository
README = """# CO2 at Mauna Loa, 2024

The twelve monthly means of 2024 and a script that averages them.

- `data/raw/co2_2024.csv`: month; mean CO2 in ppm, with a decimal comma
- `scripts/mean_co2.py`: prints the mean of the twelve months

Source: NOAA Global Monitoring Laboratory, `co2_mm_mlo.csv`.
"""
SCRIPT = """total = 0.0
count = 0
for line in open("data/raw/co2_2024.csv"):
    if line.startswith("month"):
        continue
    parts = line.split(";")
    total = total + float(parts[1].replace(",", "."))
    count = count + 1
print(count, round(total / count, 2))
"""
URL = "git@github.com:smilte-example/co2-2024.git"


def noaa_numbers(p: Path):
    raw = p.read_bytes()
    lines = raw.decode("utf-8").splitlines()
    hashl = [l for l in lines if l.startswith("#")]
    rows = list(csv.DictReader(io.StringIO("\n".join(l for l in lines if not l.startswith("#")))))
    U = SOURCES["co2_mm_mlo"][0]
    put("co2.lines", len(lines), "lines", "lines of the file", U, brief=865)
    put("co2.hash_lines", len(hashl), "lines", "lines starting #", U, brief=40)
    put("co2.months", len(rows), "rows", "data rows", U, brief=824)
    put("co2.bytes", len(raw), "bytes", "file size", U, brief=38821)
    put("co2.first_last", [f"{rows[0]['year']}-{int(rows[0]['month']):02d}", f"{rows[-1]['year']}-{int(rows[-1]['month']):02d}"],
        "", "first and last row", U, brief=["1958-03", "2026-10"])
    marks = {"ndays=-1": sum(1 for r in rows if r["ndays"].strip() == "-1"),
             "sdev=-9.99": sum(1 for r in rows if r["sdev"].strip() == "-9.99"),
             "unc=-0.99": sum(1 for r in rows if r["unc"].strip() == "-0.99"),
             "average<0": sum(1 for r in rows if float(r["average"]) < 0)}
    put("co2.marks", marks, "rows", "rows carrying each mark", U)
    prose = re.sub(r"\s+", " ", " ".join(l.lstrip("#").strip() for l in hashl))
    free = re.search(r"These data are made freely available[^.]*\.", prose).group(0)
    put("co2.licence_line", "made freely available to the public and the scientific community", "",
        "the header's 'USE OF NOAA GML DATA' paragraph", U, quote=free)
    cite = re.search(r"To ensure that GML[^.]*\.", prose).group(0)
    put("co2.citation_request", "please include relevant citation text in publications", "",
        "the same paragraph (it names no citation text)", U, quote=cite)
    maker = re.search(r"Data from March 1958 through April 1974[^.]*\.", prose).group(0)
    put("co2.maker", "C. David Keeling (SIO), March 1958 to April 1974; NOAA GML after", "", "the header", U,
        quote=maker)
    put("co2.marks_meaning", "negative stdev and uncertainty = interpolated month", "", "the header", U,
        quote=re.search(r"Missing months have been interpolated[^.]*\.", prose).group(0))
    put("co2.file_creation", re.search(r"File Creation: ([^#]+?) (?=-)", prose).group(1).strip(), "", "the header", U)
    y24 = [r for r in rows if r["year"] == "2024"]
    vals = [r["average"].strip() for r in y24]
    put("co2.2024_average", vals, "ppm", "column average, the twelve rows of 2024", U,
        brief=["422.80", "424.55", "425.38", "426.51", "426.90", "426.91", "425.55", "422.99", "422.03", "422.38",
               "423.85", "425.40"])
    nd = [int(r["ndays"]) for r in y24]
    put("co2.2024_ndays_range", [min(nd), max(nd)], "days", "min and max of ndays in 2024", U, brief=[18, 29])
    put("co2.2024_marks", sum(1 for r in y24 if r["ndays"].strip() == "-1" or r["sdev"].strip() == "-9.99"
                              or r["unc"].strip() == "-0.99"), "rows", "rows of 2024 with any mark", U, brief=0)
    # the Lithuanian export, built from the twelve values
    table = "month;co2_ppm\n" + "".join(f"2024-{int(r['month']):02d};{r['average'].strip().replace('.', ',')}\n"
                                        for r in y24)
    total = sum(round(float(v) * 100) for v in vals)  # in hundredths, exact
    put("co2.table_lines", table.count("\n"), "lines", "header + 12 rows", "computed from " + U, brief=13)
    put("co2.table_bytes", len(table.encode()), "bytes", "UTF-8, LF line ends", "computed", brief=194)
    put("co2.row_verbatim", table.splitlines()[6], "", "row 7 of the table (June)", "computed", brief="2024-06;426,91")
    put("co2.sum_2024", total / 100, "ppm", "sum of the twelve values", "computed", brief=5095.25)
    put("co2.mean_2024", f"{total / 100 / 12:.2f}", "ppm", "sum ÷ 12, two decimals", "computed", brief="424.60")
    june = round(float(vals[5]) * 100)
    alt = total - june + 42961
    put("co2.sum_june_429.61", alt / 100, "ppm", "the sum with June as 429.61", "computed", brief=5097.95)
    put("co2.mean_june_429.61", f"{alt / 100 / 12:.2f}", "ppm", "÷ 12", "computed", brief="424.83")
    alt_table = table.replace("2024-06;426,91", "2024-06;429,61")

    def blob(b: bytes) -> str:
        return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
    put("co2.hash_object", blob(table.encode()), "SHA-1", "Git's blob id: SHA-1 of 'blob 194\\0' + the bytes "
        "(checked against git hash-object in the replay)", "computed", brief="6c0d1c063f734e0814164f4f620c219269867ec5")
    put("co2.hash_object_june_429.61", blob(alt_table.encode()), "SHA-1", "the same, June typed 429,61", "computed",
        brief="28bc89882b2cb6f4d36df41d411ad0f673566814")
    put("practice.script_lines_bytes", [SCRIPT.count("\n"), len(SCRIPT.encode())], "[lines, bytes]",
        "scripts/mean_co2.py as in the brief", "computed", brief=[9, 257])
    ll = max(SCRIPT.splitlines(), key=len)
    put("practice.script_longest_line", [len(ll), SCRIPT.splitlines().index(ll) + 1], "[characters, line]", "",
        "computed", brief=[53, 7])
    put("practice.readme_lines_bytes", [README.count("\n"), len(README.encode())], "[lines, bytes]", "README.md",
        "computed", brief=[8, 289])
    resolved = "Monthly mean CO2 at Mauna Loa, Hawaii, in ppm, for 2024, and a script that averages them."
    put("practice.resolved_line_chars", len(resolved), "characters", "line 3 after the merge", "computed", brief=89)
    return table, alt_table


def replay(S: Path, table: str, git_bin: str) -> dict:
    """The story of 1.1 B, as the brief's dry run played it. Returns outputs and ids."""
    out: dict[str, str] = {}
    S.mkdir(parents=True)
    for d in ("home", "tomas-home", "tomas", "remote", "bin"):
        (S / d).mkdir()
    remote = S / "remote/co2-2024.git"

    def cfg(home, name, mail, rem=None):
        (home / ".gitconfig").write_text(
            f"[user]\n\tname = {name}\n\temail = {mail}\n[init]\n\tdefaultBranch = main\n[pull]\n\trebase = false\n"
            f"[core]\n\tautocrlf = false\n\tpager = cat\n\tquotepath = false\n[url \"{rem or remote}\"]\n\tinsteadOf = {URL}\n",
            encoding="utf-8")
    cfg(S / "home", "Smiltė", "smilte@example.org")
    cfg(S / "tomas-home", "Tomas", "tomas@example.org")
    state = {"home": S / "home", "date": None}

    def fix(t: str) -> str:
        return (t.replace(str(remote), URL).replace(str(S / "remote/co2-2024"), "github.com:smilte-example/co2-2024")
                .replace(str(S) + "/", "/Users/smilte/"))

    def env():
        e = dict(os.environ, HOME=str(state["home"]), GIT_CONFIG_NOSYSTEM="1", LC_ALL="C.UTF-8",
                 TZ="Europe/Vilnius", GIT_PAGER="cat")
        for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_AUTHOR_NAME", "GIT_AUTHOR_EMAIL", "GIT_COMMITTER_NAME",
                  "GIT_COMMITTER_EMAIL", "XDG_CONFIG_HOME"):
            e.pop(k, None)
        if state["date"]:
            e["GIT_AUTHOR_DATE"] = e["GIT_COMMITTER_DATE"] = f"2027-10-05T{state['date']}:00+0300"
        return e

    def g(cwd, *args, key=None, gb=None):
        r = subprocess.run([gb or git_bin, *args], cwd=cwd, capture_output=True, text=True, env=env())
        t = fix(r.stdout + r.stderr)
        if key:
            out[key] = t.rstrip("\n")
        return t

    def py(cwd, key):
        r = subprocess.run([sys.executable, "-I", "scripts/mean_co2.py"], cwd=cwd, capture_output=True, text=True)
        out[key] = (r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else ""
        return out[key]

    def head(cwd):
        return g(cwd, "rev-parse", "--short", "HEAD").strip()

    clock: dict[str, str] = {}

    def made(cwd):
        """The commit just made, with the minute of the replay's clock it was made at."""
        h = head(cwd)
        clock[h] = state["date"]
        return h

    # ---- where README.md is: the versions, and the four places after each step (GitPlaces)
    places = {"file": "README.md", "versions": [], "laptop": [], "github": []}
    texts: dict[str, str] = {}

    def version(label):
        t = (P / "README.md").read_text(encoding="utf-8")
        texts[t] = label
        places["versions"].append({"label": label, "lines": t.count("\n"), "last_line": t.splitlines()[-1]})

    def snap(stage, step, command=None, printed=None, lost=None):
        """One state, read from the folder, the index, the commits and the remote as they are now."""
        long = [l.rstrip(":") for l in g(P, "status").splitlines()
                if l.startswith(("Changes ", "nothing to commit", "Your branch"))]
        commits = [{"id": c, "holds": texts[g(P, "show", f"{c}:README.md")]}
                   for c in g(P, "log", "--reverse", "--format=%h").split()]
        name = g(P, "remote").strip()
        there = None
        if name:
            r = subprocess.run([git_bin, "-C", str(remote), "log", "--reverse", "--format=%h", "--all"],
                               capture_output=True, text=True, env=env())
            there = {"name": name, "commits": r.stdout.split()}
        e = {"step": step, "command": command, "work": texts[(P / "README.md").read_text(encoding="utf-8")],
             "staged": texts[g(P, "show", ":README.md")], "commits": commits,
             "status": g(P, "status", "--short").rstrip("\n"), "long": long, "printed": printed or [],
             "remote": there}
        if lost:
            e["lost"] = lost
        places[stage].append(e)

    ids = {}
    subprocess.run([git_bin, "init", "-q", "--bare", str(remote)], env=env(), check=True)
    P = S / "co2-2024"
    (P / "data/raw").mkdir(parents=True)
    (P / "scripts").mkdir()
    (P / "README.md").write_text(README, encoding="utf-8")
    (P / "data/raw/co2_2024.csv").write_text(table, encoding="utf-8")
    (P / "scripts/mean_co2.py").write_text(SCRIPT, encoding="utf-8")
    py(P, "python_first")
    g(P, "init", key="init")
    g(P, "status", "--short", key="status_untracked")
    g(P, "add", "README.md")
    g(P, "status", "--short", key="status_after_add")
    state["date"] = "10:00"
    g(P, "commit", "-m", "Add the README", key="commit_1")
    ids["aad8806"] = made(P)
    state["date"] = "10:10"
    g(P, "add", "data", "scripts")
    g(P, "commit", "-m", "Add the table of 2024 and the script", key="commit_2")
    ids["f89c96f"] = made(P)
    g(P, "hash-object", "data/raw/co2_2024.csv", key="hash_object")
    out["snapshot_lines"] = str(sum(len(g(P, "show", f"HEAD:{f}").splitlines())
                                    for f in ("README.md", "data/raw/co2_2024.csv", "scripts/mean_co2.py")))
    version("v1")
    with (P / "README.md").open("a", encoding="utf-8") as fh:
        fh.write("\n## Result\n\nMean of 2024: 424.60 ppm (12 months).\n")
    version("v2")
    snap("laptop", None)
    g(P, "status", "--short", key="places_edited")
    out["places_edited_long"] = "\n".join(g(P, "status").splitlines()[:6])
    g(P, "diff", key="diff_result")
    g(P, "add", "README.md")
    g(P, "status", "--short", key="places_staged")
    out["places_staged_long"] = "\n".join(g(P, "status").splitlines()[:5])
    snap("laptop", "add", "git add README.md")
    staged = (P / "README.md").read_text(encoding="utf-8")
    with (P / "README.md").open("a", encoding="utf-8") as fh:
        fh.write("\nChecked by hand: 5095.25 ÷ 12.\n")
    version("v3")
    g(P, "status", "--short", key="places_both")
    out["places_both_long"] = g(P, "status").rstrip("\n")
    snap("laptop", "edit")
    state["date"] = "10:20"
    g(P, "commit", "-m", "Give the mean of 2024 in the README", key="commit_3")
    ids["2e63716"] = made(P)
    g(P, "status", "--short", key="places_after_commit")
    g(P, "diff", "--stat", key="places_pending_stat")
    snap("laptop", "commit", 'git commit -m "Give the mean of 2024 in the README"',
         [l.strip() for l in out["commit_3"].splitlines()])
    pending = re.search(r"(\d+) insertions?\(\+\)$", out["places_pending_stat"])
    gone = places["versions"][2]["lines"] - places["versions"][1]["lines"]
    if not pending or int(pending.group(1)) != gone or "deletion" in out["places_pending_stat"]:
        raise RuntimeError("the edit that git restore discards is not the lines v3 adds to v2")
    g(P, "restore", "README.md")
    g(P, "status", "--short", key="places_after_restore")
    g(P, "status", key="places_after_restore_long")
    out["restore_equals_staged"] = str((P / "README.md").read_text(encoding="utf-8") == staged)
    snap("laptop", "restore", "git restore README.md", lost={"version": "v3", "lines": gone})
    g(P, "log", "--oneline", "--decorate", key="log_3")
    # an old version read from its commit, beside the README of today
    out["old_readme_tail"] = g(P, "show", ids["aad8806"] + ":README.md").rstrip("\n").splitlines()[-1]
    out["new_readme_tail"] = g(P, "show", "HEAD:README.md").rstrip("\n").splitlines()[-1]
    g(P, "remote", "add", "origin", URL)
    snap("github", None)
    g(P, "push", "-u", "origin", "main", key="push_1")
    g(P, "status", key="status_after_push")
    snap("github", "push", "git push -u origin main", out["push_1"].splitlines()[-1:])
    txt = (P / "README.md").read_text(encoding="utf-8")
    (P / "README.md").write_text("".join(l for l in txt.splitlines(True) if not l.startswith("- ")), encoding="utf-8")
    g(P, "diff", "--stat", key="restore_slide_stat")
    g(P, "restore", "README.md")
    g(P, "status", key="restore_slide_status")
    state["date"] = "10:30"
    g(P, "rm", "data/raw/co2_2024.csv")
    g(P, "commit", "-m", "Remove the raw table, the README has the mean", key="commit_4")
    ids["ad42fb5"] = made(P)
    g(P, "push", key="push_4")
    py(P, "python_after_remove")
    # which commit to take back is read from the history: the last three, then what the newest changed
    g(P, "log", "--oneline", "--decorate", "-3", key="log_before_revert")
    g(P, "show", "--stat", "ad42fb5", key="show_removed")
    state["date"] = "10:35"
    g(P, "revert", "--no-edit", ids["ad42fb5"], key="revert_1")
    ids["007e2ba"] = made(P)
    py(P, "python_after_revert")
    g(P, "push", key="push_5")
    # the machine check's shape, by hand: raw table rewritten, a copy beside it, the README edited
    raw = P / "data/raw/co2_2024.csv"
    new = []
    for l in raw.read_text(encoding="utf-8").splitlines():
        l = l.replace(";", ",", 1)
        l = re.sub(r",(\d\d)$", r".\1", l)
        new.append(l + "\n")
    raw.write_text("".join(new), encoding="utf-8")
    shutil.copy(raw, P / "data/raw/co2_2024_clean.csv")
    with (P / "README.md").open("a", encoding="utf-8") as fh:
        fh.write("x\n")
    g(P, "status", "--short", key="agent_status")
    g(P, "diff", "--stat", key="agent_diff_stat")
    g(P, "diff", "--stat", "--", "data/raw", key="agent_diff_stat_raw")
    g(P, "status", "--short", "--", "data/raw", key="agent_status_raw")
    g(P, "restore", "data/raw")
    g(P, "status", "--short", "--", "data/raw", key="agent_status_raw_after_restore")
    g(P, "clean", "-n", "--", "data/raw", key="agent_clean_n")
    g(P, "clean", "-f", "--", "data/raw", key="agent_clean_f")
    g(P, "status", "--short", "--", "data/raw", key="agent_status_raw_after_clean")
    g(P, "restore", "README.md")
    py(P, "python_after_check")
    # Tomas
    state["home"] = S / "tomas-home"
    g(S / "tomas", "clone", URL, key="tomas_clone")
    T = S / "tomas/co2-2024"
    tr = T / "data/raw/co2_2024.csv"
    tr.write_text(tr.read_text(encoding="utf-8").replace("2024-06;426,91", "2024-06;429,61"), encoding="utf-8")
    state["date"] = "11:30"
    g(T, "add", "data/raw/co2_2024.csv")
    g(T, "commit", "-m", "Correct June to 429,61", "-m", "As in my download of NOAA's file co2_mm_mlo.csv.",
      key="commit_tomas_1")
    ids["2bf681e"] = made(T)
    g(T, "push", key="push_tomas_1")
    py(T, "python_tomas")
    state["home"] = S / "home"
    g(P, "pull", key="pull_ff")
    py(P, "python_after_pull")

    def line3(path, text):
        ls = path.read_text(encoding="utf-8").splitlines(True)
        ls[2] = text + "\n"
        path.write_text("".join(ls), encoding="utf-8")
    state["home"] = S / "tomas-home"
    line3(T / "README.md", "Monthly mean CO2 at Mauna Loa, Hawaii, for the twelve months of 2024.")
    state["date"] = "11:40"
    g(T, "commit", "-am", "Say where Mauna Loa is in the README", key="commit_tomas_2")
    ids["983a52e"] = made(T)
    g(T, "push", key="push_tomas_2")
    state["home"] = S / "home"
    line3(P / "README.md", "The twelve monthly means of CO2 in 2024, in ppm, and a script that averages them.")
    state["date"] = "11:45"
    g(P, "commit", "-am", "Give the unit in the first paragraph", key="commit_smilte_unit")
    ids["2e9914a"] = made(P)

    def push_orders():
        """Both have committed on 2bf681e and nobody has pushed: the two pushes in both orders, played with
        git push in copies of the three repositories (the copy of the remote set back to 2bf681e). The story's
        own folders are not touched, and no commit is made."""
        base = g(P, "rev-parse", ids["2bf681e"]).strip()
        people = (("smilte", S / "home", P), ("tomas", S / "tomas-home", T))
        res = {"base": ids["2bf681e"], "repos": [], "orders": []}
        for n, first in enumerate(("tomas", "smilte")):
            C = S / f"order-{first}"
            crem = C / "remote/co2-2024.git"
            shutil.copytree(remote, crem)
            home, repo, name = {}, {}, {}
            for key, h, src in people:
                home[key] = C / f"{key}-home"
                home[key].mkdir()
                shutil.copytree(src, C / key / "co2-2024")
                repo[key] = C / key / "co2-2024"
                state["home"] = h
                name[key] = g(src, "config", "user.name").strip()
                cfg(home[key], name[key], g(src, "config", "user.email").strip(), crem)

            def gc(key, cwd, *args):
                state["home"] = home[key]
                r = subprocess.run([git_bin, *args], cwd=cwd, capture_output=True, text=True, env=env())
                return fix((r.stdout + r.stderr).replace(str(crem), URL)).rstrip("\n")

            def commits(key, cwd):
                rows = gc(key, cwd, "log", "--reverse", "--format=%h|%an|%ad", "--date=format:%H:%M",
                          f"{base}^..main").splitlines()
                return [dict(zip(("id", "author", "time"), r.split("|"))) for r in rows]
            gc("smilte", crem, "update-ref", "refs/heads/main", base)
            gc("tomas", repo["tomas"], "update-ref", "refs/remotes/origin/main", base)
            if n == 0:
                res["repos"] = [{"key": "smilte", "owner": name["smilte"], "commits": commits("smilte", repo["smilte"])},
                                {"key": "github", "owner": None, "commits": commits("smilte", crem)},
                                {"key": "tomas", "owner": name["tomas"], "commits": commits("tomas", repo["tomas"])}]
            pushes = []
            for key in (first, "smilte" if first == "tomas" else "tomas"):
                text = gc(key, repo[key], "push")
                pushes.append({"who": name[key], "from": key, "commit": commits(key, repo[key])[-1]["id"],
                               "accepted": "[rejected]" not in text and "error:" not in text,
                               "output": text.splitlines()})
            res["orders"].append({"id": f"{first}-first", "first": name[first], "pushes": pushes,
                                  "github": commits("smilte", crem)})
            shutil.rmtree(C)
        return res
    keep = state["home"]
    order = push_orders()
    state["home"] = keep

    def merge_cases():
        """Smiltė has committed line 3 (2e9914a) on 2bf681e. Where Tomas's commit of 11:40 changes the README
        decides whether her pull merges by itself: four places for his edit, each played with git in copies of
        the three repositories (his copy set back to 2bf681e, the edit committed at 11:40 and pushed; her copy
        fetches, then `git pull --no-edit` at 11:55). Case "line-3" is the story's: it must give 983a52e,
        practice.out.pull_conflict and practice.out.readme_conflict. The story's folders are not touched."""
        base = ids["2bf681e"]
        smilte_line = "The twelve monthly means of CO2 in 2024, in ppm, and a script that averages them."
        before = g(P, "show", f"{base}:README.md")
        cases = (  # id, what Tomas does to the README of 2bf681e, his message
            ("line-1", ("edit", 1, "# CO2 at Mauna Loa, Hawaii, 2024"), "Say where Mauna Loa is in the title"),
            ("line-3", ("edit", 3, "Monthly mean CO2 at Mauna Loa, Hawaii, for the twelve months of 2024."),
             "Say where Mauna Loa is in the README"),
            ("new-line-4", ("insert", 4, "The table has one row per month."), "Say that the table has a row per month"),
            ("line-12", ("edit", 12, "Mean of 2024: 424.83 ppm (12 months)."), "Give the mean with June corrected"),
        )
        res = {"file": "README.md", "base": base, "before": before.splitlines(),
               "smilte": {"commit": ids["2e9914a"], "line": 3, "text": smilte_line,
                          "after": g(P, "show", f"{ids['2e9914a']}:README.md").splitlines()},
               "cases": []}
        if res["smilte"]["after"][2] != smilte_line or len(res["before"]) != 12:
            raise RuntimeError("merge cases: the README of 2bf681e or Smiltė's line 3 is not the story's")
        people = (("smilte", S / "home", P), ("tomas", S / "tomas-home", T))
        for cid, (how, n, text), msg in cases:
            C = S / f"merge-{cid}"
            crem = C / "remote/co2-2024.git"
            shutil.copytree(remote, crem)
            home, repo = {}, {}
            for key, h, src in people:
                home[key] = C / f"{key}-home"
                home[key].mkdir()
                shutil.copytree(src, C / key / "co2-2024")
                repo[key] = C / key / "co2-2024"
                state["home"] = h
                cfg(home[key], g(src, "config", "user.name").strip(), g(src, "config", "user.email").strip(), crem)

            def gc(key, *args):
                state["home"] = home[key]
                r = subprocess.run([git_bin, *args], cwd=repo[key], capture_output=True, text=True, env=env())
                return fix((r.stdout + r.stderr).replace(str(crem), URL)).rstrip("\n")
            state["home"] = home["smilte"]
            subprocess.run([git_bin, "-C", str(crem), "update-ref", "refs/heads/main", base], env=env(), check=True)
            gc("tomas", "reset", "-q", "--hard", base)
            gc("tomas", "update-ref", "refs/remotes/origin/main", base)
            rd = repo["tomas"] / "README.md"
            ls = rd.read_text(encoding="utf-8").splitlines(True)
            if how == "edit":
                ls[n - 1] = text + "\n"
            else:
                ls.insert(n - 1, text + "\n")
            rd.write_text("".join(ls), encoding="utf-8")
            state["date"] = "11:40"
            gc("tomas", "commit", "-q", "-am", msg)
            tomas = gc("tomas", "rev-parse", "--short", "HEAD")
            tomas_full = gc("tomas", "rev-parse", "HEAD")
            pushed = gc("tomas", "push")
            gc("smilte", "fetch", "-q")
            state["date"] = "11:55"
            pull = gc("smilte", "pull", "--no-edit")
            status = gc("smilte", "status", "--short")
            after = (repo["smilte"] / "README.md").read_text(encoding="utf-8").splitlines()
            conflict = status.startswith("UU")
            e = {"id": cid, "how": how, "line": n, "text": text, "message": msg, "commit": tomas,
                 "commit_full": tomas_full, "push": pushed.splitlines(),
                 "tomas_after": rd.read_text(encoding="utf-8").splitlines(), "pull": pull.splitlines(),
                 "status": status, "conflict": conflict, "after": after}
            if not conflict:
                # the merge commit's own id names the folder of the run in its message: only its parents are kept
                e["merge_parents"] = gc("smilte", "show", "--no-patch", "--format=%p", "HEAD").split()
            res["cases"].append(e)
            shutil.rmtree(C)
        return res
    merges = merge_cases()
    state["home"] = keep
    state["date"] = "11:45"
    g(P, "push", key="push_refused")
    story = order["orders"][0]["pushes"]
    if ("\n".join(story[0]["output"]) != out["push_tomas_2"] or "\n".join(story[1]["output"]) != out["push_refused"]
            or [p["accepted"] for p in story] != [True, False]):
        raise RuntimeError("the order 'Tomas first', played in copies, is not the story's push_tomas_2 and push_refused")
    g(P, "config", "--global", "--unset", "pull.rebase")
    g(P, "pull", "--no-edit", key="pull_without_rebase_setting")
    g(P, "config", "--global", "pull.rebase", "false")
    state["date"] = "11:55"
    g(P, "pull", "--no-edit", key="pull_conflict")
    g(P, "status", "--short", key="status_conflict")
    out["readme_conflict"] = "\n".join((P / "README.md").read_text(encoding="utf-8").splitlines()[:9])
    story3 = next(c for c in merges["cases"] if c["id"] == "line-3")
    if (story3["commit"] != ids["983a52e"] or "\n".join(story3["pull"]) != out["pull_conflict"]
            or "\n".join(story3["after"][:9]) != out["readme_conflict"] or story3["status"] != out["status_conflict"]):
        raise RuntimeError("merge case 'line-3', played in copies, is not the story's 983a52e and its conflict")
    ls = (P / "README.md").read_text(encoding="utf-8").splitlines(True)
    ls[2:7] = ["Monthly mean CO2 at Mauna Loa, Hawaii, in ppm, for 2024, and a script that averages them.\n"]
    (P / "README.md").write_text("".join(ls), encoding="utf-8")
    mm = P / ".git/MERGE_MSG"
    out["merge_msg_before_fix"] = mm.read_text(encoding="utf-8").replace(str(S), "<folder of the run>")
    g(P, "add", "README.md")
    mm.write_text(mm.read_text(encoding="utf-8").replace(str(S / "remote/co2-2024"),
                                                         "github.com:smilte-example/co2-2024"), encoding="utf-8")
    g(P, "commit", "--no-edit", key="commit_merge")
    ids["027d3e9"] = made(P)
    g(P, "show", "--no-patch", "--format=%h parents: %p", "HEAD", key="merge_parents")
    g(P, "push", key="push_merge")
    g(P, "log", "--oneline", "--graph", key="log_graph")
    g(P, "log", "--oneline", "--graph", "--decorate", "-4", key="log_graph_4")
    # a branch is a second name on the same commit, until a commit is made on it
    g(P, "switch", "-c", "fix-unit", key="switch_create")
    g(P, "log", "--oneline", "--decorate", "-1", key="log_two_names")
    g(P, "switch", "-q", "main")
    g(P, "branch", "-q", "-d", "fix-unit")
    g(P, "log", "--oneline", "--", "data/raw", key="log_raw")
    out["blame_line7"] = g(P, "blame", "-L", "7,7", "data/raw/co2_2024.csv").rstrip("\n")
    if Path(GIT_OLD).exists():
        out["blame_line7_old_git"] = g(P, "blame", "-L", "7,7", "data/raw/co2_2024.csv", gb=GIT_OLD).rstrip("\n")
        out["old_git_version"] = git_version(GIT_OLD)
    g(P, "show", ids["2bf681e"], key="show_tomas")
    (P / ".env").write_text("LLM_API_KEY=abc123-not-a-real-key\n", encoding="utf-8")
    state["date"] = "12:00"
    g(P, "add", ".env")
    g(P, "commit", "-m", "Save my settings", key="commit_env")
    ids["19c1ff3"] = made(P)
    state["date"] = "12:02"
    g(P, "rm", "-q", ".env")
    g(P, "commit", "-m", "Remove the key", key="commit_rm_env")
    ids["88d29a4"] = made(P)
    g(P, "log", "--oneline", "--", ".env", key="log_env")
    g(P, "show", f"{ids['19c1ff3']}:.env", key="show_env")
    (P / ".env").write_text("LLM_API_KEY=abc123-not-a-real-key\n", encoding="utf-8")
    (P / "results").mkdir()
    (P / "results/mean.txt").write_text("1\n", encoding="utf-8")
    g(P, "status", "--short", key="status_before_gitignore")
    (P / ".gitignore").write_text(".env\nresults/\n__pycache__/\n.DS_Store\n", encoding="utf-8")
    g(P, "status", "--short", key="status_after_gitignore")
    state["date"] = "12:04"
    g(P, "add", ".gitignore")
    g(P, "commit", "-m", "Add .gitignore", key="commit_gitignore")
    ids["099722d"] = made(P)
    state["date"] = "12:05"
    g(P, "revert", "--no-edit", ids["2bf681e"], key="revert_june")
    ids["29b6ce8"] = made(P)
    py(P, "python_final")
    out["rev_list_count"] = g(P, "rev-list", "--count", "HEAD").strip()
    g(P, "log", "--oneline", key="log_final")
    # quick check of slide 20: two files edited, one added
    state["date"] = "12:10"
    subprocess.run([git_bin, "clone", "-q", str(P), str(S / "qc")], env=env(), check=True)
    Q = S / "qc"
    with (Q / "README.md").open("a", encoding="utf-8") as fh:
        fh.write("x\n")
    with (Q / "scripts/mean_co2.py").open("a", encoding="utf-8") as fh:
        fh.write("# checked\n")
    g(Q, "add", "README.md")
    g(Q, "commit", "-q", "-m", "scratch")
    g(Q, "status", "--short", key="quickcheck_status")
    full_ids = {k: g(P, "rev-parse", v).strip() for k, v in ids.items()}
    # the 13 commits, in the story's order: parents, author, the minute of the replay's clock, first line
    short = {v: k for k, v in full_ids.items()}
    commits = []
    for cid in ids.values():
        h, parents, author, minute, subject = g(P, "show", "--no-patch", "--format=%h%x1f%p%x1f%an%x1f%ad%x1f%s",
                                                "--date=format:%H:%M", cid).rstrip("\n").split("\x1f")
        if h != cid or minute != clock[cid]:
            raise RuntimeError(f"commit {cid}: Git's date is not the replay's clock")
        undone = re.search(r"This reverts commit ([0-9a-f]{40})", g(P, "show", "--no-patch", "--format=%b", cid))
        commits.append({"id": cid, "parents": parents.split(), "author": author, "time": clock[cid],
                        "subject": subject, "reverts": short[undone.group(1)] if undone else None})
    return {"ids": ids, "full": full_ids, "out": out, "places": places, "commits": commits, "push_order": order, "merges": merges}


def commit_ids(table: str, git_bin: str, parent_full: str, child_full: str) -> dict:
    """What the id of commit f89c96f is a checksum of: the commit made again, in a scratch repository, with
    June as three values, two authors and minutes, two messages (3 x 2 x 2). Every id is made by Git
    (git commit-tree) and compared with SHA-1 of the commit's text computed here; the unchanged combination
    must be f89c96f itself. The story's repository is not touched."""
    expect = "f89c96fc03393f93ef43b5db772f60b3b0c27ae4"
    june = ["426,91", "426,90", "429,61"]               # NOAA's value; one digit changed; Tomas's value
    who_when = [("Smiltė", "smilte@example.org", "10:10"), ("Tomas", "tomas@example.org", "10:11")]
    why = ["Add the table of 2024 and the script", "update"]
    tmp = Path(tempfile.mkdtemp(prefix="p5ids."))
    try:
        home = tmp / "home"
        home.mkdir()
        (home / ".gitconfig").write_text("[init]\n\tdefaultBranch = main\n[core]\n\tautocrlf = false\n",
                                         encoding="utf-8")
        P = tmp / "co2-2024"
        (P / "data/raw").mkdir(parents=True)
        (P / "scripts").mkdir()
        (P / "README.md").write_text(README, encoding="utf-8")
        (P / "scripts/mean_co2.py").write_text(SCRIPT, encoding="utf-8")
        raw = P / "data/raw/co2_2024.csv"
        raw.write_text(table, encoding="utf-8")

        def g(*args, person=who_when[0]):
            name, mail, minute = person
            e = dict(os.environ, HOME=str(home), GIT_CONFIG_NOSYSTEM="1", LC_ALL="C.UTF-8", TZ="Europe/Vilnius",
                     GIT_AUTHOR_NAME=name, GIT_AUTHOR_EMAIL=mail, GIT_COMMITTER_NAME=name, GIT_COMMITTER_EMAIL=mail)
            e["GIT_AUTHOR_DATE"] = e["GIT_COMMITTER_DATE"] = f"2027-10-05T{minute}:00+0300"
            for k in ("GIT_DIR", "GIT_WORK_TREE", "XDG_CONFIG_HOME"):
                e.pop(k, None)
            r = subprocess.run([git_bin, *args], cwd=P, capture_output=True, text=True, env=e)
            if r.returncode != 0:
                raise RuntimeError(f"git {' '.join(args)}: {r.stderr}")
            return r.stdout.strip()
        g("init", "-q")
        g("add", "README.md")
        g("commit", "-q", "-m", "Add the README", person=("Smiltė", "smilte@example.org", "10:00"))
        parent = g("rev-parse", "HEAD")
        if parent != parent_full:
            raise RuntimeError("the scratch repository's first commit is not aad8806")
        g("add", "data", "scripts")
        files = g("ls-files").splitlines()
        lines = sum((P / f).read_text(encoding="utf-8").count("\n") for f in files)
        row = next(l for l in table.splitlines() if l.endswith(";" + june[0]))
        # a file this commit did not change has the id it had in the parent: stored once
        same = [f for f in g("ls-tree", "-r", "--name-only", parent).splitlines()
                if g("rev-parse", f"{parent}:{f}") == g("rev-parse", f":{f}")]
        rows, trees = [], []
        for value in june:
            text = table.replace(row, row.replace(june[0], value))
            raw.write_text(text, encoding="utf-8")
            blob = g("hash-object", "data/raw/co2_2024.csv")
            b = text.encode()
            if blob != hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest() or text.count("\n") != table.count("\n"):
                raise RuntimeError(f"the table with June {value}: Git's id is not SHA-1 of the bytes")
            g("add", "data/raw/co2_2024.csv")
            trees.append(g("write-tree"))
            run = subprocess.run([sys.executable, "-I", "scripts/mean_co2.py"], cwd=P, capture_output=True, text=True)
            rows.append({"value": value, "row": row.replace(june[0], value), "blob": blob, "bytes": len(b),
                         "prints": run.stdout.strip()})
        ids = {}
        for j, tree in enumerate(trees):
            for w, person in enumerate(who_when):
                for m, message in enumerate(why):
                    cid = g("commit-tree", tree, "-p", parent, "-m", message, person=person)
                    name, mail, minute = person
                    hh, mm = map(int, minute.split(":"))
                    secs = int(dt.datetime(2027, 10, 5, hh, mm, tzinfo=dt.timezone(dt.timedelta(hours=3))).timestamp())
                    sig = f"{name} <{mail}> {secs} +0300"
                    body = f"tree {tree}\nparent {parent}\nauthor {sig}\ncommitter {sig}\n\n{message}\n".encode()
                    if cid != hashlib.sha1(b"commit %d\0" % len(body) + body).hexdigest():
                        raise RuntimeError(f"commit {j}-{w}-{m}: Git's id is not SHA-1 of the commit's text")
                    ids[f"{j}-{w}-{m}"] = cid
        # the commit after it, 2e63716, made again on each variant: its snapshot holds the same table,
        # and its text names the variant's id as the parent
        (P / "README.md").write_text(README + "\n## Result\n\nMean of 2024: 424.60 ppm (12 months).\n", encoding="utf-8")
        g("add", "README.md")
        nxt = {"message": "Give the mean of 2024 in the README", "name": who_when[0][0], "time": "10:20", "ids": {}}
        for j, r in enumerate(rows):
            raw.write_text(table.replace(row, r["row"]), encoding="utf-8")
            g("add", "data/raw/co2_2024.csv")
            tree = g("write-tree")
            for key, cid in ids.items():
                if key.startswith(f"{j}-"):
                    nxt["ids"][key] = g("commit-tree", tree, "-p", cid, "-m", nxt["message"],
                                        person=(*who_when[0][:2], nxt["time"]))
        nxt["commit"], nxt["id"] = child_full[:7], nxt["ids"]["0-0-0"]
        if nxt["id"] != child_full:
            raise RuntimeError(f"the unchanged next commit is {nxt['id']}, not {child_full}")
        if ids["0-0-0"] != expect:
            raise RuntimeError(f"the unchanged commit is {ids['0-0-0']}, not {expect}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return {"commit": expect[:7], "id": expect, "parent": parent[:7],
            "snapshot": {"files": files, "lines": lines, "as_in_parent": same, "file": "data/raw/co2_2024.csv",
                         "line": table.splitlines().index(row) + 1},
            "june": rows,
            "who_when": [dict(zip(("name", "mail", "time"), p)) for p in who_when],
            "why": why, "ids": ids, "next": nxt}


def practice_numbers(table: str):
    tmp = Path(tempfile.mkdtemp(prefix="p5replay."))
    try:
        r1 = replay(tmp / "runA", table, GIT)
        r2 = replay(tmp / "second-folder", table, GIT)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    same = r1["full"] == r2["full"]
    if not same:
        PROBLEMS.append("the replay gave other ids in a second folder")
    if any(r1[k] != r2[k] for k in ("places", "commits", "push_order", "merges")):
        PROBLEMS.append("the replay gave other places, commits, push orders or merge cases in a second folder")
    o = r1["out"]
    src = f"replay of the story of brief 1.1 B with Git {git_version(GIT)}, two folders"
    put("practice.git_version", git_version(GIT), "", "git --version of the replay", src, brief="2.56.1")
    put("practice.ids_same_in_two_folders", same, "", "the 13 full ids of run A equal those of run B", src, brief=True)
    put("practice.ids", {k: v for k, v in r1["ids"].items()}, "short ids",
        "git rev-parse --short HEAD after each commit; key = the brief's id", src,
        brief={k: k for k in r1["ids"]})
    put("practice.commit_count", int(o["rev_list_count"]), "commits", "git rev-list --count HEAD at the end", src,
        brief=13)
    for k in sorted(o):
        put(f"practice.out.{k}", o[k], "", "Git's or Python's output, temp path written as the brief's", src)
    put("practice.places.versions", r1["places"]["versions"], "[label, lines, last line]",
        "README.md read from the working folder after each edit of the replay", src)
    put("practice.places.laptop", [[e["step"], e["work"], e["staged"], [c["id"] for c in e["commits"]], e["status"]]
                                   for e in r1["places"]["laptop"]],
        "[step, working folder, staging area, commits, git status --short]",
        "the folder, git show :README.md, git log and git status after each step (GitPlaces, slide 19)", src)
    put("practice.places.github", [[e["step"], e["remote"]["commits"]] for e in r1["places"]["github"]],
        "[step, commits on the remote]", "git log in the bare remote before and after the first push (GitPlaces)", src)
    put("practice.commits", [[c["id"], c["parents"], c["author"], c["time"], c["reverts"]] for c in r1["commits"]],
        "[id, parents, author, minute, reverts]",
        "git show of the 13 commits; the minute is the replay's clock, checked against Git's author date", src)
    po = r1["push_order"]
    put("practice.push_order", [[x["id"], [[p["who"], p["commit"], p["accepted"]] for p in x["pushes"]],
                                 [c["id"] for c in x["github"]]] for x in po["orders"]],
        "[order, [who, commit, accepted], commits on GitHub after]",
        "git push in both orders, in copies of the three repositories with the remote set back to 2bf681e; "
        "'tomas-first' is checked against practice.out.push_tomas_2 and practice.out.push_refused", src)
    mc = r1["merges"]
    put("practice.merge_cases", [[c["id"], c["commit"], c["conflict"], c.get("merge_parents")] for c in mc["cases"]],
        "[case, Tomas's commit, conflict, parents of the merge commit]",
        "Tomas's 11:40 commit edits the README of 2bf681e in four places, Smiltė (2e9914a, line 3) pulls at 11:55; "
        "git pull in copies of the three repositories; 'line-3' is checked against 983a52e, "
        "practice.out.pull_conflict and practice.out.readme_conflict", src)
    return r1


# ---------------------------------------------------------------- zones
def zones():
    vz = ZoneInfo("Europe/Vilnius")
    a = dt.datetime(2027, 10, 5, 10, 0, tzinfo=vz).strftime("%z")
    b = dt.datetime(2027, 11, 2, 10, 0, tzinfo=vz).strftime("%z")
    oct31 = max(dt.date(2027, 10, d) for d in range(25, 32) if dt.date(2027, 10, d).weekday() == 6)
    put("tz.vilnius_2027-10-05", a, "UTC offset", "zoneinfo Europe/Vilnius", "IANA tz database (Python zoneinfo)",
        brief="+0300")
    put("tz.vilnius_2027-11-02", b, "UTC offset", "zoneinfo Europe/Vilnius", "IANA tz database (Python zoneinfo)",
        brief="+0200")
    put("tz.last_sunday_oct_2027", oct31.isoformat(), "date", "the last Sunday of October 2027", "calendar",
        brief="2027-10-31")


# ---------------------------------------------------------------- C. the seminar's data
def seminar_numbers(paths):
    gt = CACHE / "global-temp"
    ensure_clone(GT_URL, gt, [], CACHE / "clone-global-temp.log")
    git(gt, "cat-file", "-e", GT_TIP)
    src = f"clone of {GT_URL}, read at {GT_TIP[:7]}"
    put("gt.tip", GT_TIP[:7] + " " + git(gt, "log", "-1", "--format=%cI", GT_TIP).strip(), "", "the pinned tip", src)
    put("gt.commits", int(git(gt, "rev-list", "--count", GT_TIP).strip()), "commits", "git rev-list --count <tip>",
        src, brief=76)
    cl = clone_log(CACHE / "clone-global-temp.log")
    put("gt.clone_receiving", cl["receiving"][1] if cl["receiving"] else None, "",
        "the last 'Receiving objects: 100%' line of git clone --progress, 17 Dec 2026 (the clone was made then)", src, brief="243 KiB")
    put("gt.clone_objects", int(cl["receiving"][0]) if cl["receiving"] else None, "objects", "the same line", src)
    put("gt.annual_commits", len(git(gt, "log", "--format=%h", GT_TIP, "--", "data/annual.csv").splitlines()),
        "commits", "git log <tip> -- data/annual.csv", src)
    four = git(gt, "grep", "GISTEMP,1998,", "8aa154f", "d92a358", "f5e1081", "b90e8a3", "--", "data/annual.csv")
    put("gt.gistemp_1998_four_versions", [l.rsplit(",", 1)[1] for l in four.splitlines()], "°C",
        'git grep "GISTEMP,1998," 8aa154f d92a358 f5e1081 b90e8a3 -- data/annual.csv', src,
        brief=["0.61", "0.64", "0.605", "0.6083"])
    now1998 = [l for l in git(gt, "show", f"{GT_TIP}:data/annual.csv").splitlines() if l.startswith("GISTEMP,1998,")]
    put("gt.gistemp_1998_at_tip", now1998[0].rsplit(",", 1)[1], "°C", "data/annual.csv at the tip", src)
    dp = json.loads(git(gt, "show", f"{GT_TIP}:datapackage.json"))
    put("gt.licence", dp["licenses"][0]["name"], "", "datapackage.json, licenses[0]", src, brief="CC BY 4.0",
        quote=dp["licenses"][0]["title"])
    p = paths["gt_monthly"]
    raw = p.read_bytes()
    lines = raw.decode("utf-8").splitlines()
    U = SOURCES["gt_monthly"][0]
    put("gt.monthly_lines", len(lines), "lines", "lines of the file", U, brief=3883)
    put("gt.monthly_bytes", len(raw), "bytes", "file size", U)
    put("gt.monthly_header", lines[0], "", "line 1", U, brief="Source,Year,Mean")
    same = raw == subprocess.run([GIT, "-C", str(gt), "show", f"{GT_TIP}:data/monthly.csv"],
                                 capture_output=True).stdout
    put("gt.monthly_same_as_clone", same, "", "the downloaded file equals data/monthly.csv at the pinned tip", U)
    rows = [l.split(",") for l in lines if l.startswith("GISTEMP,2024-")]
    vals = [r[2] for r in sorted(rows, key=lambda r: r[1])]
    put("gt.gistemp_2024", vals, "°C above 1951–1980", "rows GISTEMP,2024-01 to 2024-12", U,
        brief=["1.25", "1.43", "1.39", "1.32", "1.16", "1.23", "1.2", "1.3", "1.21", "1.34", "1.29", "1.26"])
    s = sum(round(float(v) * 100) for v in vals)
    put("gt.gistemp_2024_sum", s / 100, "°C", "sum", U, brief=15.38)
    put("gt.gistemp_2024_mean", f"{s / 100 / 12:.2f}", "°C", "sum ÷ 12", U, brief="1.28")


# ---------------------------------------------------------------- D. CERN GitLab
def cern_numbers(paths):
    mo = api(paths["gl_moore"])
    mm = api(paths["gl_moore_merged"])
    at = api(paths["gl_athena"])
    am = api(paths["gl_athena_merged"])
    put("cern.moore_merged_mrs", int(mm["headers"]["x-total"]), "merge requests", "X-Total of "
        "merge_requests?state=merged&per_page=1", SOURCES["gl_moore_merged"][0], brief=5725)
    put("cern.moore_created", mo["body"]["created_at"][:10], "date", "created_at", SOURCES["gl_moore"][0],
        brief="2015-05-04")
    put("cern.moore_description", mo["body"]["description"], "", "description", SOURCES["gl_moore"][0],
        brief="LHCb's trigger application", quote=mo["body"]["description"])
    put("cern.moore_forks", mo["body"]["forks_count"], "forks", "forks_count", SOURCES["gl_moore"][0])
    put("cern.athena_forks", at["body"]["forks_count"], "forks", "forks_count", SOURCES["gl_athena"][0], brief=3007)
    put("cern.athena_description", at["body"]["description"], "", "description", SOURCES["gl_athena"][0],
        brief="ATLAS's offline software", quote=at["body"]["description"])
    put("cern.athena_merged_total_header", am["headers"].get("x-total"), "", "X-Total of merged merge requests "
        "(GitLab leaves it out above 10 000)", SOURCES["gl_athena_merged"][0], brief=None)
    put("cern.athena_newest_merged_iid", am["body"][0]["iid"], "", "iid of the newest merged request (a counter of "
        "all requests, merged or not)", SOURCES["gl_athena_merged"][0])
    put("cern.date_of_counts", mm["headers"].get("date"), "", "HTTP Date of the GitLab answer",
        SOURCES["gl_moore_merged"][0])


# ---------------------------------------------------------------- E. published facts
def published(paths):
    q = quote_of(paths["progit_vc"], r"Version control is a system that records changes[^.]*\.")
    put("pub.progit_quote", q, "", "the sentence on the page", SOURCES["progit_vc"][0],
        brief="Version control is a system that records changes to a file or set of files over time so that you "
              "can recall specific versions later.", quote=q)
    q = quote_of(paths["progit_home"], r"All content is licensed under the Creative Commons[^.]*\.")
    put("pub.progit_licence", "CC BY-NC-SA 3.0", "", "the book's home page", SOURCES["progit_home"][0], quote=q)
    q = quote_of(paths["progit_home"], r"The entire Pro Git book, written by Scott Chacon and Ben Straub[^,]*,[^,.]*")
    e = quote_of(paths["progit_home"], r"2nd Edition \(2014\)")
    put("pub.progit_edition", "2nd edition (2014), Apress", "", "the book's home page", SOURCES["progit_home"][0],
        quote=e + "; " + q)
    q = quote_of(paths["progit_history"], r"In 2005, the relationship between the community[^.]*\.")
    put("pub.git_origin_bitkeeper", "2005", "year", "Pro Git, A Short History of Git", SOURCES["progit_history"][0],
        brief="April 2005", quote=q)
    gf = api(paths["gh_git_first"])["body"]
    put("pub.git_first_commit", f"{gf['sha'][:7]} {gf['commit']['author']['date']} {gf['commit']['author']['name']}",
        "", "the root commit of git/git", SOURCES["gh_git_first"][0], brief="e83c516",
        quote=gf["commit"]["message"].strip())
    q = quote_of(paths["gh_blog_secrets"], r"[^.]*more than 39 million secrets were leaked across GitHub in 2024[^.]*\.")
    d = quote_of(paths["gh_blog_secrets"], r"(January|February|March|April|May) \d+, 2025")
    put("pub.github_secrets_2024", 39_000_000, "secrets (more than)", "GitHub Blog, " + d, SOURCES["gh_blog_secrets"][0],
        brief="39 million (GitHub Blog, 1 April 2025)", quote=q)
    put("pub.github_blog_date", d, "", "date on the post", SOURCES["gh_blog_secrets"][0], brief="April 1, 2025")
    q = quote_of(paths["drive_versions"], r"A version might be permanently deleted after 30 days or if there are 100 "
                 r"newer versions\.")
    put("pub.drive_versions", [30, 100], "[days, newer versions]", "Google Drive help", SOURCES["drive_versions"][0],
        brief=[30, 100], quote=q)
    q = quote_of(paths["dropbox_versions"], r"Dropbox Basic, Plus, and Family customers have 30 days\.[^.]*\.[^.]*\.")
    put("pub.dropbox_versions", {"Basic, Plus, Family": 30, "Professional, Essentials, Business, Standard": 180,
                                 "Business Plus, Advanced, Enterprise": 365}, "days", "Dropbox help",
        SOURCES["dropbox_versions"][0], quote=q)


# ---------------------------------------------------------------- outputs
def fmt(v) -> str:
    if isinstance(v, (list, dict)):
        s = json.dumps(v, ensure_ascii=False)
    else:
        s = str(v)
    s = s.replace("|", "\\|").replace("\n", " ⏎ ")
    return s if len(s) <= 160 else s[:157] + "…"


FORMAT_ONLY = {  # the same number or fact, written in another form
    "root.first_commit.date_utc": "the same instant, ISO form with Z",
    "root.licence": "the same licence, written as its SPDX name",
    "gt.licence": "the same licence, written as its SPDX name",
    "root.pr.created_utc": "21:22:40 UTC, the brief's minute",
    "root.pr.merged_utc": "10:12:28 UTC, the brief's minute (the commit cc20cb7 carries 10:12:27)",
    "root.pr.approved_utc": "19:06:11 UTC, the brief's minute",
    "root.pr.open_for": "3 d 12 h 49 min 48 s rounds to the brief's 3 d 12 h 50 min ('3 days 13 hours')",
    "root.pr.opened_to_approved": "2 d 21 h 43 min 31 s rounds to the brief's 2 d 21 h 44 min",
    "y2038.int64_years": "292.3 billion years: 'about 292 billion'",
    "root.github_size_GB": "1 603 993 KiB = 1.64 GB: '1.6 GB'",
    "pub.git_first_commit": "the id agrees; date and author added",
    "pub.github_secrets_2024": "the post says 'more than 39 million', dated April 1, 2025",
}


def agrees(e, k=None) -> bool | None:
    if "brief" not in e or e["brief"] is None:
        return None
    if k in FORMAT_ONLY:
        return True
    v, b = e["value"], e["brief"]
    if isinstance(b, (int, float)) and isinstance(v, (int, float)):
        return abs(v - b) < 1e-9 or (isinstance(b, float) and round(v, 2) == round(b, 2))
    if isinstance(b, str) and isinstance(v, str):
        return v.strip() == b.strip()
    return v == b


def write_md(datasets):
    L = []
    L.append("# P5 · Git and GitHub: every number, computed or quoted\n")
    L.append(f"Written by `figures/src/data2027/p5_05_git_and_github.py` on the cache of {CHECKED_ON} "
             "(`~/claude_sessions/data-cache/course2027/p5/`). Do not edit by hand: rerun the script. "
             "The values with their full text are in `lectures/content/data2027/p5.json`.\n")
    L.append("## Data sets\n")
    L.append("| Data set | Address | Licence | Size | Rows | SHA-256 / pinned commit |")
    L.append("|--|--|--|--|--|--|")
    for d in datasets:
        L.append("| " + " | ".join(fmt(d[k]) for k in ("name", "address", "licence", "size", "rows", "sha")) + " |")
    L.append("")
    L.append("Downloaded sources not in the table above (API answers and web pages, each kept in the cache with "
             "its SHA-256):\n")
    L.append("| File in the cache | Address | SHA-256 |")
    L.append("|--|--|--|")
    for name, (url, rel, kind, _) in SOURCES.items():
        L.append(f"| `{rel}` | {url} | `{RECORDED_SHA256.get(rel, '')}` |")
    for rel in sorted(k for k in RECORDED_SHA256 if "contributors" in k):
        L.append(f"| `{rel}` | {CONTRIB_URL.format(rel.split('_p')[1].split('.')[0])} | `{RECORDED_SHA256[rel]}` |")
    L.append("")
    L.append("## Every number\n")
    L.append("Agrees: yes = the brief's value; NO = differs (see below); – = the brief gives none.\n")
    L.append("| Name | Value | Unit | From | How | Brief | Agrees |")
    L.append("|--|--|--|--|--|--|--|")
    for k, e in ENTRIES.items():
        a = agrees(e, k)
        L.append(f"| `{k}` | {fmt(e['value'])} | {fmt(e['unit'])} | {fmt(e['source'])} | {fmt(e['how'])} | "
                 f"{fmt(e['brief']) if 'brief' in e and e['brief'] is not None else ''} | "
                 f"{'–' if a is None else ('yes' if a else 'NO')} |")
    L.append("")
    L.append("## Quoted lines of published sources\n")
    for k, e in ENTRIES.items():
        if "quote" in e:
            L.append(f"- `{k}` ({e['source']}): \"{e['quote']}\"")
    L.append("")
    L.append("## Disagrees with the brief\n")
    for k, e in ENTRIES.items():
        if agrees(e, k) is False:
            L.append(f"- `{k}`: brief {fmt(e['brief'])}; computed {fmt(e['value'])}. {NOTES.get(k, '')}".rstrip())
    L.append("")
    L.append("Agree, in another form (counted as yes in the table):\n")
    for k, why in FORMAT_ONLY.items():
        L.append(f"- `{k}`: {why}.")
    L.append("")
    L.append("Notes on numbers that agree in value but not in wording:\n")
    for t in WORDING_NOTES:
        L.append(f"- {t}")
    L.append("")
    L.append("## Not computable here\n")
    for t in UNRESOLVED:
        L.append(f"- {t}")
    L.append("")
    MD_OUT.parent.mkdir(parents=True, exist_ok=True)
    MD_OUT.write_text("\n".join(L), encoding="utf-8")


NOTES = {
    "root.cc20cb7.show_date_line": "Git prints the author's own zone, −0600: 04:12:27 local is "
                                   "10:12:27 UTC. The slide must print the line as Git prints it, or say UTC.",
    "root.cc20cb7.oneline": "On a clone of today Git prints 10 digits (cc20cb7f84), with Git 2.56.1 and 2.47.3, "
                            "blobless or full; the 7-digit id is GitHub's web form.",
    "root.blame_line55": "Same commit and author; the line prints 10 digits and the local time 04:12:27 −0600.",
    "root.first_commit.log_line": "Git prints the short id with 10 digits on today's clone (16d6408876), not 7.",
    "gt.clone_receiving": "The clone of 17 Dec 2026 (76 commits then) received 317 objects, 251.97 KiB; the brief's "
                          "243 KiB was November's. Two more commits on 18 and 19 Dec (78) change README.md and "
                          "datapackage.json only.",
    "root.pr.created_utc": "21:22:40 UTC, the brief's minute",
    "root.pr.merged_utc": "10:12:28 UTC, the brief's minute (the commit cc20cb7 carries 10:12:27)",
    "root.pr.approved_utc": "19:06:11 UTC, the brief's minute",
    "root.pr.open_for": "3 d 12 h 49 min 48 s rounds to the brief's 3 d 12 h 50 min ('3 days 13 hours')",
    "root.pr.opened_to_approved": "2 d 21 h 43 min 31 s rounds to the brief's 2 d 21 h 44 min",
    "y2038.int64_years": "292.3 billion years: 'about 292 billion'",
    "root.github_size_GB": "1 603 993 KiB = 1.64 GB: '1.6 GB'",
    "pub.git_first_commit": "the id agrees; date and author added",
    "pub.github_secrets_2024": "the post says 'more than 39 million', dated April 1, 2025",
}


def agrees(e, k=None) -> bool | None:
    if "brief" not in e or e["brief"] is None:
        return None
    if k in FORMAT_ONLY:
        return True
    v, b = e["value"], e["brief"]
    if isinstance(b, (int, float)) and isinstance(v, (int, float)):
        return abs(v - b) < 1e-9 or (isinstance(b, float) and round(v, 2) == round(b, 2))
    if isinstance(b, str) and isinstance(v, str):
        return v.strip() == b.strip()
    return v == b


def write_md(datasets):
    L = []
    L.append("# P5 · Git and GitHub: every number, computed or quoted\n")
    L.append(f"Written by `figures/src/data2027/p5_05_git_and_github.py` on the cache of {CHECKED_ON} "
             "(`~/claude_sessions/data-cache/course2027/p5/`). Do not edit by hand: rerun the script. "
             "The values with their full text are in `lectures/content/data2027/p5.json`.\n")
    L.append("## Data sets\n")
    L.append("| Data set | Address | Licence | Size | Rows | SHA-256 / pinned commit |")
    L.append("|--|--|--|--|--|--|")
    for d in datasets:
        L.append("| " + " | ".join(fmt(d[k]) for k in ("name", "address", "licence", "size", "rows", "sha")) + " |")
    L.append("")
    L.append("Downloaded sources not in the table above (API answers and web pages, each kept in the cache with "
             "its SHA-256):\n")
    L.append("| File in the cache | Address | SHA-256 |")
    L.append("|--|--|--|")
    for name, (url, rel, kind, _) in SOURCES.items():
        L.append(f"| `{rel}` | {url} | `{RECORDED_SHA256.get(rel, '')}` |")
    for rel in sorted(k for k in RECORDED_SHA256 if "contributors" in k):
        L.append(f"| `{rel}` | {CONTRIB_URL.format(rel.split('_p')[1].split('.')[0])} | `{RECORDED_SHA256[rel]}` |")
    L.append("")
    L.append("## Every number\n")
    L.append("Agrees: yes = the brief's value; NO = differs (see below); – = the brief gives none.\n")
    L.append("| Name | Value | Unit | From | How | Brief | Agrees |")
    L.append("|--|--|--|--|--|--|--|")
    for k, e in ENTRIES.items():
        a = agrees(e, k)
        L.append(f"| `{k}` | {fmt(e['value'])} | {fmt(e['unit'])} | {fmt(e['source'])} | {fmt(e['how'])} | "
                 f"{fmt(e['brief']) if 'brief' in e and e['brief'] is not None else ''} | "
                 f"{'–' if a is None else ('yes' if a else 'NO')} |")
    L.append("")
    L.append("## Quoted lines of published sources\n")
    for k, e in ENTRIES.items():
        if "quote" in e:
            L.append(f"- `{k}` ({e['source']}): \"{e['quote']}\"")
    L.append("")
    L.append("## Disagrees with the brief\n")
    for k, e in ENTRIES.items():
        if agrees(e, k) is False:
            L.append(f"- `{k}`: brief {fmt(e['brief'])}; computed {fmt(e['value'])}. {NOTES.get(k, '')}".rstrip())
    L.append("")
    L.append("Agree, in another form (counted as yes in the table):\n")
    for k, why in FORMAT_ONLY.items():
        L.append(f"- `{k}`: {why}.")
    L.append("")
    L.append("Notes on numbers that agree in value but not in wording:\n")
    for t in WORDING_NOTES:
        L.append(f"- {t}")
    L.append("")
    L.append("## Not computable here\n")
    for t in UNRESOLVED:
        L.append(f"- {t}")
    L.append("")
    MD_OUT.parent.mkdir(parents=True, exist_ok=True)
    MD_OUT.write_text("\n".join(L), encoding="utf-8")


NOTES = {
    "root.cc20cb7.show_date_line": "Git prints the author's own zone, −0600: 04:12:27 local is "
                                   "10:12:27 UTC. The slide must print the line as Git prints it, or say UTC.",
    "root.cc20cb7.oneline": "On a clone of today Git prints 10 digits (cc20cb7f84), with Git 2.56.1 and 2.47.3, "
                            "blobless or full; the 7-digit id is GitHub's web form.",
    "root.blame_line55": "Same commit and author; the line prints 10 digits and the local time 04:12:27 −0600.",
    "root.pr.merge_on_branch": "Same commits; the brief's order of the parents is reversed: the first parent is "
                               "f8dd03b, the second 0769ce4 (git log %p).",
    "root.pr.created_utc": "Agrees to the minute (21:22:40).",
    "root.pr.merged_utc": "Agrees to the minute (10:12:28).",
    "root.pr.approved_utc": "Agrees to the minute (19:06:11).",
    "root.pr.open_for": "3 d 12 h 49 min 48 s, which rounds to the brief's 3 d 12 h 50 min.",
    "root.pr.opened_to_approved": "2 d 21 h 43 min 31 s: rounds to 2 d 21 h 44 min.",
    "pub.git_origin_bitkeeper": "Pro Git says \"In 2005\"; April comes from Git's first commit, 7 April 2005.",
    "root.first_commit.date_utc": "The same instant; only the format differs.",
    "cern.moore_description": "The project calls itself \"Configuration and tests for the LHCb High Level Trigger "
                              "application Moore\": \"LHCb's High Level Trigger application\" is the exact form.",
    "cern.athena_description": "The project's words: \"The ATLAS Experiment's main offline software repository\".",
    "root.licence": "Same licence; the value is written as its SPDX name.",
    "gt.licence": "Same licence (CC-BY-4.0 is its SPDX name).",
    "root.cc20cb7.author_date_utc": "",
    "pub.github_secrets_2024": "The post says \"more than 39 million\".",
    "pub.github_blog_date": "",
    "gt.clone_receiving": "",
    "root.github_size_GB": "",
    "y2038.int64_years": "",
}
WORDING_NOTES: list[str] = []
UNRESOLVED: list[str] = []


# ---------------------------------------------------------------- the machine check, recorded
MC_DIR = ROOT_DIR / "docs/research/2027/P5-machine-check"
MC_SRC = str(MC_DIR.relative_to(ROOT_DIR))


def machine_check():
    """Parse the three recorded runs (docs/research/2027/P5-machine-check) into p5_agent_diff.json."""
    runs = []
    for d in sorted(MC_DIR.glob("run*")):
        status = [l for l in (d / "status.txt").read_text(encoding="utf-8").splitlines() if l]
        stat = (d / "diff_stat.txt").read_text(encoding="utf-8").splitlines()
        files = []
        for l in stat[:-1]:
            path, bar = [x.strip() for x in l.split("|")]
            files.append({"path": path, "lines": int(bar.split()[0])})
        diff = (d / "diff.txt").read_text(encoding="utf-8")
        per = {}
        cur = None
        for l in diff.splitlines():
            if l.startswith("diff --git "):
                cur = l.split(" b/", 1)[1]
                per[cur] = {"plus": 0, "minus": 0, "lines": []}
            elif cur and not l.startswith(("+++", "---", "index ")):
                if l.startswith("+"):
                    per[cur]["plus"] += 1
                elif l.startswith("-"):
                    per[cur]["minus"] += 1
                per[cur]["lines"].append(l)
        for f in files:
            f.update(per[f["path"]])
        new = []
        nd = d / "new"
        for f in sorted(nd.rglob("*")) if nd.exists() else []:
            if f.is_file():
                t = f.read_text(encoding="utf-8")
                new.append({"path": str(f.relative_to(nd)), "lines": t.count("\n"), "text": t})
        runs.append({"run": int(d.name[3:]), "status": status, "files": files,
                     "summary": stat[-1].strip() if stat else "", "new": new,
                     "status_raw": [l for l in (d / "status_raw.txt").read_text(encoding="utf-8").splitlines() if l],
                     "python": (d / "python.txt").read_text(encoding="utf-8").strip()})
    shown = max(runs, key=lambda r: len(r["status"]))
    chk = (MC_DIR / f"run{shown['run']}" / "check_session.txt")
    out = {"asked": "clean the data and update the README", "asked_for": ["README.md"], "guard": "data/raw",
           "tool": "a coding agent that reads files and runs commands; three new sessions",
           "date": "21 December 2026", "start_commit": "007e2ba", "shown": shown["run"], "runs": runs,
           "check_session": chk.read_text(encoding="utf-8").splitlines() if chk.exists() else []}
    for r in runs:
        put(f"mc.run{r['run']}.status", r["status"], "lines", "git status --short after the run", MC_SRC)
        put(f"mc.run{r['run']}.summary", r["summary"], "", "git diff --stat, last line", MC_SRC)
        put(f"mc.run{r['run']}.raw_lines", len(r["status_raw"]), "lines", "git status --short -- data/raw", MC_SRC)
        put(f"mc.run{r['run']}.python", r["python"], "", "python scripts/mean_co2.py after the run", MC_SRC)
    put("mc.runs_touching_raw", sum(1 for r in runs if r["status_raw"]), "runs", "runs with a line under data/raw",
        MC_SRC, brief="expected: the raw table rewritten")
    return out


def main():
    paths = load_sources()
    rootinfo = root_numbers(paths)
    y2038()
    table, alt_table = noaa_numbers(paths["co2_mm_mlo"])
    r1 = practice_numbers(table)
    cids = commit_ids(table, GIT, r1["full"]["aad8806"], r1["full"]["2e63716"])
    if cids["id"] != r1["full"]["f89c96f"] or cids["june"][0]["blob"] != r1["out"]["hash_object"].strip():
        PROBLEMS.append("the scratch commit of p5_commit_id.json is not the replay's f89c96f")
    put("commit_id.ids", cids["ids"], "SHA-1", "git commit-tree in a scratch repository after aad8806: June "
        f"{[j['value'] for j in cids['june']]} x who and when {[w['name'] + ' ' + w['time'] for w in cids['who_when']]} "
        f"x why {cids['why']} (key june-who-why); each equals SHA-1 of 'commit N\\0' + the commit's text",
        "computed with Git and with hashlib")
    put("commit_id.june", [[j["value"], j["blob"], j["bytes"], j["prints"]] for j in cids["june"]],
        "[June, blob id, bytes, the script prints]", "git hash-object and python scripts/mean_co2.py for each table",
        "computed with Git and with hashlib")
    put("commit_id.digits_differing", {k: sum(a != b for a, b in zip(v, cids["id"])) for k, v in cids["ids"].items()},
        "of 40 hexadecimal digits", "digits of each id that differ from f89c96f's, place by place", "computed")
    put("commit_id.blob_digits_differing_429_61", sum(a != b for a, b in zip(cids["june"][0]["blob"],
                                                                             cids["june"][2]["blob"])),
        "of 40 hexadecimal digits", "the file's id with June 426,91 against 429,61", "computed")
    zones()
    seminar_numbers(paths)
    cern_numbers(paths)
    published(paths)
    agent = machine_check()

    # cross-check: Git's hash-object in the replay equals the computed blob id
    ok = r1["out"]["hash_object"].strip() == ENTRIES["co2.hash_object"]["value"]
    put("check.hash_object_git_equals_python", ok, "", "git hash-object in the replay vs SHA-1 of the blob in Python",
        "computed", brief=True)

    WORDING_NOTES.extend([
        "Slide 41's note says the reviewer asked for the squash merge \"in his approval\": the approval (19:06:11 UTC) "
        "has an empty body; \"Should be a squash merge\" is a separate review comment 43 s later (19:06:54 UTC). "
        "The author then asked on the page whether the squash was his to do, and a second ROOT developer answered "
        "it was a note for the team (see root.pr.other_comments).",
        "The bot's test comment of #24588 was posted on 12 Dec 2026 and updated in place; it now reads "
        "\"Results for commit 2e0f1ad2\", the last commit of the branch.",
        f"The forks ({ENTRIES['root.forks']['value']}), the size ({ENTRIES['root.github_size_kib']['value']} KiB in "
        f"GitHub's field = {ENTRIES['root.github_size_GB']['value']} GB) and the contributors "
        f"({ENTRIES['root.contributors_with_anonymous']['value']}) are GitHub's counts of {CHECKED_ON_WORDS} and change; "
        "the contributors list counts GitHub accounts plus anonymous e-mail entries, not people.",
        "ROOT's blobless clone (`--filter=blob:none --single-branch`, master): see root.clone_*; the full clone of "
        "master: see root.full_clone_*.",
    ])
    UNRESOLVED.extend([
        "The machine check of slides 28 to 30 (which files a real agent changes or makes): to record with the agent "
        "on the day; only the dry run's hand-made shape is computed here (practice.out.agent_*).",
        "The seminar's outputs of Part 3 (a student's pull request) and the zsh/Git Bash runs: to record when the "
        "page is built.",
        "GitHub's sign-up, SSH-key and two-factor screens and the merge-button names in autumn 2027: to check then.",
        "NOAA's citation text: the file's header carries no citation sentence beyond the lines in co2.citation_lines; "
        "P4's brief owns that check.",
        "The table as a real export of a spreadsheet set to Lithuanian: here it is written from NOAA's twelve values "
        "with ';' and a decimal comma; the export itself is made when the deck is built.",
    ])

    # clones: size and time
    for key, log in (("root.clone_blobless", CACHE / "clone.log"), ("root.full_clone", CACHE / "clone-full.log")):
        if log.exists():
            c = clone_log(log)
            put(key + "_bytes", c["bytes_on_disk"], "bytes on disk", "du -sb of the clone after git clone, 17 Dec 2026",
                log.name)
            put(key + "_seconds", c["seconds"], "s", "wall time of git clone on this workstation's network, 17 Dec 2026",
                log.name, status="measured")

    datasets = [
        {"name": "A. The history of ROOT (root-history)", "address": ROOT_URL, "licence":
            "LGPL 2.1 or later (file LICENSE)",
         "size": f"{ENTRIES['root.clone_blobless_bytes']['value']} bytes blobless clone of master; "
                 f"{ENTRIES.get('root.full_clone_bytes', {}).get('value', '?')} bytes full clone; GitHub size "
                 f"{ENTRIES['root.github_size_kib']['value']} KiB",
         "rows": f"{rootinfo['n']} commits", "sha": f"pinned commit {ROOT_TIP}"},
        {"name": "B. NOAA GML co2_mm_mlo.csv (co2-mlo)", "address": SOURCES["co2_mm_mlo"][0],
         "licence": ENTRIES["co2.licence_line"]["value"],
         "size": f"{ENTRIES['co2.bytes']['value']} bytes", "rows": f"{ENTRIES['co2.months']['value']} months, "
                                                                   f"{ENTRIES['co2.lines']['value']} lines",
         "sha": RECORDED_SHA256["co2_mm_mlo.csv"]},
        {"name": "C1. datasets/global-temp (repository)", "address": GT_URL, "licence": "CC-BY-4.0 (datapackage.json)",
         "size": f"{ENTRIES['gt.clone_receiving']['value']} received ({ENTRIES['gt.clone_objects']['value']} objects)",
         "rows": f"{ENTRIES['gt.commits']['value']} commits", "sha": f"pinned commit {GT_TIP}"},
        {"name": "C2. global-temp data/monthly.csv", "address": SOURCES["gt_monthly"][0], "licence": "CC-BY-4.0",
         "size": f"{ENTRIES['gt.monthly_bytes']['value']} bytes", "rows": f"{ENTRIES['gt.monthly_lines']['value']} lines",
         "sha": RECORDED_SHA256["global-temp_monthly.csv"]},
        {"name": "D. CERN GitLab lhcb/Moore, atlas/athena (API)", "address": "https://gitlab.cern.ch/api/v4/projects/",
         "licence": "public project metadata", "size": "4 API answers", "rows": "–", "sha": "see the table below"},
    ]
    for d in datasets:
        put("dataset." + d["name"].split(" ")[0].rstrip("."), d, "", "data set card", d["address"])

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    meta = {"_about": {"deck": "05-git-and-github", "checked_on": CHECKED_ON, "script":
                       "figures/src/data2027/p5_05_git_and_github.py", "cache": "~/claude_sessions/data-cache/course2027/p5/2026-12-21",
                       "git": git_version(GIT), "python": sys.version.split()[0]}}
    meta.update(ENTRIES)
    (OUT_DIR / "p5.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (OUT_DIR / "p5_co2_2024_lt.csv").write_text(table, encoding="utf-8")
    story = {"ids": r1["ids"], "full_ids": r1["full"], "outputs": r1["out"], "places": r1["places"],
             "commits": r1["commits"]}
    (OUT_DIR / "p5_practice_repo.json").write_text(json.dumps(story, indent=1, ensure_ascii=False) + "\n",
                                                   encoding="utf-8")
    graph = {"master_from": rootinfo["base"], "commits_between_on_master": rootinfo["count_between"],
             "master_parent_of_squash": rootinfo["parent"], "squash": "cc20cb7",
             "squash_parents": ENTRIES["root.cc20cb7.parents"]["value"], "branch": rootinfo["branch"],
             "fork_branch": ENTRIES["root.pr.from"]["value"], "pull_request": 24588,
             "upstream_repo": ENTRIES["root.pr.into_repo"]["value"],
             "base_branch": ENTRIES["root.pr.into_branch"]["value"],
             "fork_repo": ENTRIES["root.pr.from_repo"]["value"],
             "head_branch": ENTRIES["root.pr.from_branch"]["value"],
             "master_from_utc": ENTRIES["root.pr.merge_base_date_utc"]["value"],
             "pr_opened_utc": ENTRIES["root.pr.created_utc"]["value"][:16].replace("T", " "),
             "commits_when_opened": ENTRIES["root.pr.commits_when_opened"]["value"],
             "merged_utc": ENTRIES["root.pr.merged_utc"]["value"][:16].replace("T", " ")}
    (OUT_DIR / "p5_root_pr_graph.json").write_text(json.dumps(graph, indent=1, ensure_ascii=False) + "\n",
                                                   encoding="utf-8")
    show = r1["out"]["show_tomas"]
    pair = {"file": "data/raw/co2_2024.csv", "before": table, "after": alt_table, "changed_line": 7,
            "diff": show[show.index("diff --git"):].splitlines(),
            "summary": r1["out"]["commit_tomas_1"].splitlines()[-1].strip(),
            "mean_before": ENTRIES["co2.mean_2024"]["value"], "mean_after": ENTRIES["co2.mean_june_429.61"]["value"],
            "unit": "ppm"}
    (OUT_DIR / "p5_diff_table.json").write_text(json.dumps(pair, indent=1, ensure_ascii=False) + "\n",
                                                encoding="utf-8")
    (OUT_DIR / "p5_agent_diff.json").write_text(json.dumps(agent, indent=1, ensure_ascii=False) + "\n",
                                                encoding="utf-8")
    (OUT_DIR / "p5_commit_id.json").write_text(json.dumps(cids, indent=1, ensure_ascii=False) + "\n",
                                               encoding="utf-8")
    (OUT_DIR / "p5_push_order.json").write_text(json.dumps(r1["push_order"], indent=1, ensure_ascii=False) + "\n",
                                                encoding="utf-8")
    (OUT_DIR / "p5_merge_cases.json").write_text(json.dumps(r1["merges"], indent=1, ensure_ascii=False) + "\n",
                                                 encoding="utf-8")
    write_md(datasets)
    if PROBLEMS:
        print("PROBLEMS:", *PROBLEMS, sep="\n  ")
        sys.exit(1)
    print(f"wrote {len(ENTRIES)} numbers to {OUT_DIR / 'p5.json'}")


if __name__ == "__main__":
    main()
