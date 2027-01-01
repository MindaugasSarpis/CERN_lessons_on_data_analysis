"""Static figures of P5, "Git and GitHub" (course 2027).

Family p05: public/figures/viz_p05_*.svg, built with

    pnpm figures --only p05

All diagrams (style.diagram, slide pixels, Space Grotesk and Space Mono).
Every id, message and count comes from lectures/content/data2027/: the
week's numbers (p5.json), the recorded run of the practice repository
(p5_practice_repo.json) and the branch of ROOT's pull request #24588
(p5_root_pr_graph.json). What is drawn is compared with them; a difference
stops the build (_need). The minute of each practice commit is the clock of
the replay in figures/src/data2027/p5_05_git_and_github.py, as the slides
give it; the JSON holds only 11:30 (the blame line), which is checked.

The colours keep one role through the week: a file and its state in C3, a
commit in C1, the remote (GitHub) in C4, what a second person or a branch
adds in C2; WARN an edit that is discarded, a refused push, a test that
finds the result wrong; OK a test that finds it right.

One layout (Places) serves the figures of the four places: the working
folder, the staging area and the repository in a frame "this laptop", GitHub
beside it, the command of the step on an arrow above; the columns keep their
order and their shares of the width, the rows their heights, so that places,
add, commit, remote_empty, remote_pushed and restore read as one picture
changing. push is a strip, over a command too long to stand beside it. One
commit dot (_node) serves the commit graphs: branch, push, revert, remote_clone,
merge, fork_branch, halving_16. (The refused push of "Two Commits on
2bf681e, Pushed in Turn" is the demo PushOrder, not a figure.)

The slide of each figure: changes "A File as a Sequence of Changes"; places
"Where a Change Goes: add, commit, push"; add "Choose What Goes into the
Next Commit: add"; branch "The Branch main Moves with Each Commit"; commit
"Store the Staged Files as a Commit: commit"; remote_empty, remote_pushed "A
Remote Is a Second Copy"; push "Send the Commits to GitHub: push"; restore
"Undo an Edit: restore"; revert "Take Back a Commit: revert"; ways_shared, ways_fork "Two Ways to Work Together";
remote_clone "Tomas Clones and Pushes, Smiltė Pulls"; merge "The Parents
of the Merge Commit"; fork_branch "Fork: a Copy on GitHub Under Your Own Name";
halving_16, halving_bar "Find the Commit That Broke a Result by Halving".
"""
import json
import math

from matplotlib.patches import Rectangle
from matplotlib.textpath import TextPath

import style

EDITION = 2027
DATA = style.ROOT / "lectures" / "content" / "data2027"
NUM = json.loads((DATA / "p5.json").read_text())
REPO = json.loads((DATA / "p5_practice_repo.json").read_text())
PR = json.loads((DATA / "p5_root_pr_graph.json").read_text())
OUTS = REPO["outputs"]

FG, FG2, DIM, HAIR = style.FG, style.FG2, style.DIM, style.HAIR
FILE = style.C3        # a file and its state: saved, staged, a changed line
COMMIT = style.C1      # a commit
OTHER = style.C2       # what a second person or a branch adds
REMOTE = style.C4      # GitHub
WARN, OK = style.WARN, style.OK
PT = style.PX_PT       # one slide pixel in points

# The drawing widths: the box of the slide less the frame of img.fig.
FULL_W = 830           # under a title, the whole width
SIDE_W = 544           # the wide column of a grid-side
HALF_W = 394           # a column of a grid-2
CARD_W = 372           # ... inside a card
T = 14                 # the smallest type, the slide's code size (11.2 pt)


def num(key):
    return NUM[key]["value"]


def _need(ok, what):
    """Stop if what is drawn is not what the data files hold."""
    if not ok:
        raise AssertionError(f"p05_figures: {what} does not agree with data2027/p5*.json")


def n(x):
    """A count as the slides write it: 1561, 99 890."""
    return style.thousands(x)


# ---- the practice repository, from its recorded run ------------------------------------

def _recorded(key, cid, message, stat=None):
    """The commit cid with its message, as git printed it in the run."""
    first = OUTS[key].splitlines()[0]
    _need(REPO["ids"].get(cid) == cid and first.endswith(f"{cid}] {message}"), f"commit {cid}")
    if stat:
        _need(stat in OUTS[key], f"the count of commit {cid}")
    return cid, message


C_README = _recorded("commit_1", "aad8806", "Add the README", "8 insertions(+)")
C_TABLE = _recorded("commit_2", "f89c96f", "Add the table of 2024 and the script")
C_MEAN = _recorded("commit_3", "2e63716", "Give the mean of 2024 in the README", "4 insertions(+)")
C_JUNE = _recorded("commit_tomas_1", "2bf681e", "Correct June to 429,61")
C_WHERE = _recorded("commit_tomas_2", "983a52e", "Say where Mauna Loa is in the README")
C_MERGE = _recorded("commit_merge", "027d3e9", "Merge branch 'main' of github.com:smilte-example/co2-2024")
C_UNIT = _recorded("commit_smilte_unit", "2e9914a", "Give the unit in the first paragraph",
                   "1 insertion(+), 1 deletion(-)")
# The clock of the replay (see the module's docstring).
WHEN = {"aad8806": ("Smiltė", "10:00"), "2e63716": ("Smiltė", "10:20"), "2bf681e": ("Tomas", "11:30"),
        "983a52e": ("Tomas", "11:40"), "2e9914a": ("Smiltė", "11:45")}
_need("2bf681e (Tomas 2027-10-05 11:30:00" in OUTS["blame_line7"], "Tomas, 11:30")
_need("Author: Tomas <" in OUTS["show_tomas"], "the author of 2bf681e")

PUSHED_3 = [line.split()[0] for line in OUTS["log_3"].splitlines()]      # newest first
_need(PUSHED_3 == ["2e63716", "f89c96f", "aad8806"], "the three commits of the first push")
SIX = [line.split()[0] for line in OUTS["log_final"].splitlines()][::-1][:6]   # oldest first
_need(SIX == ["aad8806", "f89c96f", "2e63716", "ad42fb5", "007e2ba", "2bf681e"]
      and "007e2ba..2bf681e" in OUTS["push_tomas_1"] and "007e2ba..2bf681e" in OUTS["pull_ff"],
      "the six commits after the pull")
_need(OUTS["status_after_add"].split("\n") == ["A  README.md", "?? data/", "?? scripts/"],
      "git status after git add")
_need("README.md | 2 --" in OUTS["restore_slide_stat"], "the two deleted lines of the restore slide")
_need("2bf681e..983a52e" in OUTS["push_tomas_2"] and "[rejected]" in OUTS["push_refused"]
      and OUTS["merge_parents"] == "027d3e9 parents: 2e9914a 983a52e", "the refused push")

# The README, line by line (the replay writes it; the JSON holds its size, the
# lines a diff shows and the reworded line 3).
README_1 = ["# CO2 at Mauna Loa, 2024", "",
            "The twelve monthly means of 2024 and a script that averages them.", "",
            "- `data/raw/co2_2024.csv`: month; mean CO2 in ppm, with a decimal comma",
            "- `scripts/mean_co2.py`: prints the mean of the twelve months", "",
            "Source: NOAA Global Monitoring Laboratory, `co2_mm_mlo.csv`."]
README_2 = README_1 + ["", "## Result", "", "Mean of 2024: 424.60 ppm (12 months)."]
README_3 = list(README_2)
README_3[2] = "The twelve monthly means of CO2 in 2024, in ppm, and a script that averages them."
_need([len(README_1), len("\n".join(README_1).encode()) + 1] == num("practice.readme_lines_bytes"),
      "the README's 8 lines and 289 bytes")
_diff = OUTS["diff_result"].splitlines()
_need([l[1:] for l in _diff if l.startswith("+") and not l.startswith("+++")] == README_2[8:]
      and [l[1:] for l in _diff[5:8]] == README_1[5:8] and _diff[4].endswith(README_1[2]),
      "the four lines the second version adds")
_need(OUTS["readme_conflict"].splitlines()[3] == README_3[2]
      and OUTS["readme_conflict"].splitlines()[8] == README_1[4], "line 3 of the third version")


# ---- drawing helpers (slide pixels) ----------------------------------------------------

def _tw(s, size=T, kind="sans"):
    """The width of s in slide pixels."""
    if not s:
        return 0.0
    return TextPath((0, 0), s.replace(" ", "n"), size=size * PT,
                    prop=style.diagram_font(kind)).get_extents().width / PT


def _wrap(s, width, size=T, kind="sans"):
    """s in lines no wider than width."""
    lines = []
    for word in s.split():
        if lines and _tw(lines[-1] + " " + word, size, kind) <= width:
            lines[-1] += " " + word
        else:
            lines.append(word)
    return lines


def _line(ax, pts, color=FG2, lw=1.8, dashed=False, zorder=2):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw * PT, ls=(0, (4, 3)) if dashed else "-",
            solid_capstyle="round", solid_joinstyle="round", zorder=zorder)


def _node(ax, x, y, color=COMMIT, *, r=6.5, solid=False, ghost=False):
    """A commit: a ring in the colour of who made it over a tint of it;
    solid for the commit a figure is about, ghost (grey) for one it only
    counts."""
    edge = DIM if ghost else color
    face = color if solid else style._tint(edge, 0.18)
    ax.plot(x, y, "o", ms=2 * r * PT, mfc=face, mec=edge, mew=2 * PT, zorder=5)


def _arrow_label(ax, a, b, s, color, *, above=True, size=T):
    """A straight arrow with its command over (or under) its middle."""
    style.darrow(ax, a, b, tone=color)
    style.dcode(ax, (a[0] + b[0]) / 2, a[1] + (-9 if above else 20), s, size=size, color=color,
                bold=True, ha="center")


# ---- the four places -------------------------------------------------------------------

ROW = 36               # one chip row
NAMES = ["working folder", "staging area", "repository", "GitHub"]
PROJECT = [("file", "README.md"), ("file", "data/"), ("file", "scripts/")]


class Places:
    """The four places on a canvas of w x h: the command strip on top (the
    arrow at y = 28), under it the frame "this laptop" with three columns and
    GitHub beside it. Columns are numbered 0 to 3."""

    def __init__(self, w, h, *, wide=False):
        self.fig, self.ax = style.diagram(w, h)
        self.w, self.h, self.wide = w, h, wide
        self.narrow = narrow = w < 450
        self.g = g = 16 if wide else (6 if narrow else 10)
        self.pad = pad = 4 if narrow else 6
        self.cw = cw = (w - 2 - 2 * pad - 3 * g) / 4
        self.x = [1 + pad + k * (cw + g) for k in range(3)]
        self.x.append(self.x[2] + cw + pad + g)
        self.top, self.bottom = 50, h - 30
        ax = self.ax
        ax.add_patch(Rectangle((1, 40), self.x[2] + cw + pad - 1, h - 41, fc="none", ec=DIM,
                               lw=1.0 * PT, ls=(0, (4, 3))))
        style.dtext(ax, 1 + pad + 2, h - 10, "this laptop", size=T, color=DIM)
        for k, name in enumerate(NAMES):
            style.dbox(ax, self.x[k], self.top, cw, self.bottom - self.top,
                       tone=REMOTE if k == 3 else None)
            lines = [name] if wide else name.split()
            for j, part in enumerate(lines):
                style.dtext(ax, self.x[k] + (14 if wide else 6), self.top + (28 if wide else 21) + 18 * j,
                            part, size=18 if wide else (T if narrow else 15), kind="bold",
                            color=REMOTE if k == 3 else FG)
        self.body = self.top + 52          # where the first chip of a column starts

    def cx(self, k):
        return self.x[k] + self.cw / 2

    def command(self, i, j, s, color):
        """The command of the step, on an arrow from column i to column j."""
        d = 1 if j > i else -1
        _arrow_label(self.ax, (self.cx(i) + 14 * d, 28), (self.cx(j) - 14 * d, 28), s, color)

    def sub(self, k, s):
        """What the place is, under its name (the wide figure)."""
        for j, part in enumerate(_wrap(s, self.cw - 28, 16)):
            style.dtext(self.ax, self.x[k] + 14, self.top + 62 + 21 * j, part, size=16, color=FG2)

    def chips(self, k, items, *, tone=None):
        """A column's content from the top: ("file", name[, sub]), ("commit",
        id[, sub]) or ("empty", text); tone marks what the step put there."""
        y = self.body
        for kind, text, *rest in items:
            y += self._chip(k, y, kind, text, rest[0] if rest else None,
                            tone=tone if kind != "empty" else None) + 6

    def _chip(self, k, y, kind, text, sub, *, tone):
        ax, x, w = self.ax, self.x[k] + 2.5, self.cw - 5
        inner = w - 10
        if kind == "empty":
            lines = text.split("|") if "|" in text else _wrap(text, inner)
            h = 12 + 18 * len(lines)
            style.dbox(ax, x, y, w, h, dashed=True, r=5)
            for j, part in enumerate(lines):
                mono = part.isalnum() and len(part) == 7 and part in REPO["ids"]
                style.dtext(ax, x + w / 2, y + 20 + 18 * j, part, size=T, color=DIM if not mono else FG2,
                            kind="mono" if mono else "sans", ha="center")
            return h
        subs = _wrap(sub, inner) if sub else []
        h = 30 + 18 * len(subs)
        if isinstance(tone, dict):
            tone = tone.get(text)
        style.dbox(ax, x, y, w, h, tone=tone, r=5)
        if kind == "commit":
            _node(ax, x + 10, y + 15, COMMIT, r=4)
            style.dcode(ax, x + 19, y + 20, text)
        else:
            style.dcode(ax, x + 5, y + 20, text)
        for j, part in enumerate(subs):
            mono = part in REPO["ids"]
            style.dtext(ax, x + 5, y + 38 + 18 * j, part, size=T, color=FG2,
                        kind="mono" if mono else "sans")
        return h

    def save(self, name):
        style.save(self.fig, name)


def _commits(ids):
    return [("commit", c) for c in ids]


def _places():
    """The four places with what each is, and the three commands that move a
    change from one to the next."""
    p = Places(FULL_W, 206, wide=True)
    for k, s in enumerate(["the files on disk", "the content of the next commit",
                           "the folder .git with every commit", "a second copy"]):
        _need(len(s.split()) <= 6, "a sub-label of at most six words")
        p.sub(k, s)
    p.command(0, 1, "git add", FILE)
    p.command(1, 2, "git commit", COMMIT)
    p.command(2, 3, "git push", COMMIT)
    p.save("viz_p05_places")


def _add():
    """git add README.md: the README as saved is in the staging area; data/
    and scripts/ wait in the working folder."""
    p = Places(SIDE_W, 290)
    p.chips(0, PROJECT)
    p.chips(1, [("file", "README.md")], tone=FILE)
    p.chips(2, [("empty", "no commit yet")])
    p.chips(3, [("empty", "not connected")])
    p.command(0, 1, "git add", FILE)
    p.save("viz_p05_add")


def _commit():
    """git commit: what was staged is the commit aad8806."""
    cid, message = C_README
    p = Places(HALF_W, 290)
    p.chips(0, PROJECT)
    p.chips(1, [("empty", f"as in|{cid}")])
    p.chips(2, [("commit", cid, message)], tone=COMMIT)
    p.chips(3, [("empty", "not connected")])
    p.command(1, 2, "git commit", COMMIT)
    p.save("viz_p05_commit")


def _remote(name, width, *, pushed, label=True):
    """The laptop with its three commits; GitHub empty, or with the same
    three after the push."""
    p = Places(width, 290)
    p.chips(0, PROJECT)
    p.chips(1, [("empty", f"as in|{PUSHED_3[0]}")])
    p.chips(2, _commits(PUSHED_3))
    if pushed:
        p.chips(3, _commits(PUSHED_3), tone=COMMIT)
        p.command(2, 3, "git push", COMMIT)
    else:
        p.chips(3, [("empty", "no commits")])
    p.save(name)


def _push():
    """The first push, as a strip over the commands: the three commits on the
    laptop, and the same three on GitHub."""
    fig, ax = style.diagram(FULL_W, 104)
    bw = 340
    ids = PUSHED_3[::-1]
    for x, title in ((0, "this laptop"), (FULL_W - bw, "GitHub")):
        remote = title == "GitHub"
        style.dbox(ax, x + 1, 1, bw - 2, 102, tone=REMOTE if remote else None)
        style.dtext(ax, x + 14, 24, title, size=15, kind="bold", color=REMOTE if remote else FG)
        xs = [x + 60 + 110 * j for j in range(3)]
        _line(ax, [(xs[0], 52), (xs[-1], 52)])
        for cx, cid in zip(xs, ids):
            _node(ax, cx, 52, COMMIT, solid=cid == ids[-1])
            style.dcode(ax, cx, 80, cid, ha="center", bold=cid == ids[-1], color=FG if cid == ids[-1] else FG2)
    _arrow_label(ax, (bw + 14, 56), (FULL_W - bw - 14, 56), "git push", COMMIT)
    style.save(fig, "viz_p05_push")


def _restore():
    """git restore README.md: the edit in the working folder (two lines
    deleted) is replaced by the staged version, the one of the last commit."""
    p = Places(HALF_W, 290)
    p.chips(0, [("file", "README.md", "2 lines deleted")] + PROJECT[1:], tone={"README.md": WARN})
    p.chips(1, [("file", "README.md", f"as in {PUSHED_3[0]}")])
    p.chips(2, _commits(PUSHED_3))
    p.chips(3, _commits(PUSHED_3))
    p.command(1, 0, "git restore", FILE)
    p.save("viz_p05_restore")


def _revert():
    """The five commits after the revert: 007e2ba stands after ad42fb5, the
    commit it undoes, and both stay; under each what it did to the table."""
    made = {c["id"]: c for c in REPO["commits"]}
    five = SIX[:5]
    _need(made[five[4]].get("reverts") == five[3] and made[five[4]]["parents"] == [five[3]]
          and "13 deletions(-)" in OUTS["commit_4"] and "13 insertions(+)" in OUTS["revert_1"],
          "the revert of ad42fb5 and its 13 lines")
    fig, ax = style.diagram(FULL_W, 112)
    y = 48
    xs = [70 + 168 * j for j in range(5)]
    _line(ax, [(xs[0], y), (xs[-1], y)])
    sub = {1: ("table added, 13 lines", FG2), 3: ("table removed, −13", WARN), 4: ("table back, +13", OK)}
    for j, (x, cid) in enumerate(zip(xs, five)):
        _node(ax, x, y, COMMIT, solid=j == 4)
        style.dcode(ax, x, y + 28, cid, ha="center", bold=j >= 3, color=FG if j >= 3 else FG2)
        if j in sub:
            style.dtext(ax, x, y + 49, sub[j][0], size=T, color=sub[j][1], ha="center")
    _line(ax, [(xs[4] - 12, y - 12), (xs[4] - 12, 18), (xs[3], 18)], color=COMMIT)
    style.darrow(ax, (xs[3], 18), (xs[3], y - 10), tone=COMMIT)
    style.dtext(ax, (xs[3] + xs[4]) / 2 - 6, 11, "undoes", size=T, color=COMMIT, ha="center")
    style.dcode(ax, xs[4] + 4, y - 16, "main", bold=True, color=COMMIT)
    style.save(fig, "viz_p05_revert")


# ---- a file as a sequence of changes ---------------------------------------------------

def _changes():
    """Three versions of README.md, 8, 12 and 12 lines, a bar per line as
    long as the line; the lines a version adds or rewords in the file's
    colour; under each who, when and why."""
    fig, ax = style.diagram(FULL_W, 322)
    versions = [(README_1, range(8), C_README, "8 lines added"),
                (README_2, range(8, 12), C_MEAN, "4 lines added"),
                (README_3, [2], C_UNIT, "line 3 reworded")]
    _need([len(v[0]) for v in versions] == [8, 12, 12], "8, 12 and 12 lines")
    cw, gap = 236, (FULL_W - 4 - 3 * 236) / 2
    longest = max(len(l) for l in README_3)
    for k, (lines, new, (cid, message), what) in enumerate(versions):
        x = 2 + k * (cw + gap)
        style.dcode(ax, x, 16, "README.md")
        style.dtext(ax, x + cw, 16, f"{len(lines)} lines", size=T, color=FG2, ha="right")
        style.dbox(ax, x, 26, cw, 196, r=5)
        for j, text in enumerate(lines):
            y = 43 + 15 * j
            style.dcode(ax, x + 26, y + 4.5, str(j + 1), size=12, color=DIM, ha="right")
            if text:
                _line(ax, [(x + 38, y), (x + 38 + (cw - 54) * len(text) / longest, y)],
                      color=FILE if j in new else DIM, lw=5 if j in new else 4)
        who, when = WHEN[cid]
        style.dtext(ax, x, 246, f"{who}, {when}", size=16, kind="bold")
        style.dcode(ax, x + cw, 246, cid, color=COMMIT, bold=True, ha="right")
        for j, part in enumerate(_wrap(f"“{message}”", cw, 15)):
            style.dtext(ax, x, 268 + 19 * j, part, size=15)
        style.dtext(ax, x, 314, what, size=T, color=FILE)
        if k:
            style.darrow(ax, (x - gap + 12, 124), (x - 12, 124), tone=FG2)
    style.save(fig, "viz_p05_changes")


# ---- two ways to work together ---------------------------------------------------------

def _place(ax, x, y, w, title, sub, *, remote=False, mono=True):
    style.dbox(ax, x, y, w, 50, tone=REMOTE if remote else None)
    style.dtext(ax, x + w / 2, y + 21, title, size=T if mono else 15,
                kind="monobold" if mono else "bold", ha="center")
    style.dtext(ax, x + w / 2, y + 40, sub, size=T, color=FG2, ha="center")


def _updown(ax, x, y0, y1, down, up):
    """Two arrows between a box above (its foot at y0) and one below (its
    head at y1): down on the left in grey, up on the right in the commit's
    colour."""
    style.darrow(ax, (x - 12, y0 + 4), (x - 12, y1 - 4), tone=FG2)
    style.darrow(ax, (x + 12, y1 - 4), (x + 12, y0 + 4), tone=COMMIT)
    mid = (y0 + y1) / 2 + 5
    style.dcode(ax, x - 22, mid, down, color=FG2, bold=True, ha="right")
    style.dcode(ax, x + 22, mid, up, color=COMMIT, bold=True)


def _ways_shared():
    """One repository on GitHub; both laptops pull from it and push to it."""
    fig, ax = style.diagram(CARD_W, 236)
    _place(ax, 56, 2, 260, "smilte-example/co2-2024", "GitHub", remote=True)
    for x, who in ((0, "Smiltė's laptop"), (CARD_W - 170, "Tomas's laptop")):
        _place(ax, x, 184, 170, who, "a clone", mono=False)
        _updown(ax, x + 85 + (25 if x == 0 else -25), 52, 184, "pull", "push")
    style.save(fig, "viz_p05_ways_shared")


def _ways_fork():
    """ROOT's repository, a fork of it on GitHub and its clone on a laptop:
    commits go up to the fork by push and on to ROOT by a pull request."""
    _need(num("root.pr.from").split(":")[0] == "nusense" and num("root.pr.into") == "root-project:master",
          "the fork and the repository of pull request #24588")
    fig, ax = style.diagram(CARD_W, 236)
    x, w = 56, 260
    _place(ax, x, 2, w, "root-project/root", "GitHub: the ROOT team pushes", remote=True)
    _place(ax, x, 93, w, "nusense/root", "GitHub: a fork, its owner pushes", remote=True)
    _place(ax, x, 184, w, "a laptop", "a clone of the fork", mono=False)
    _updown(ax, x + w / 2 - 22, 52, 93, "fork", "pull request")
    _updown(ax, x + w / 2 - 22, 143, 184, "clone", "push")
    style.save(fig, "viz_p05_ways_fork")


# ---- commit graphs ---------------------------------------------------------------------

def _author(cid):
    return OTHER if WHEN.get(cid, ("Smiltė",))[0] == "Tomas" else COMMIT


def _name_tag(ax, x, y, name, color=COMMIT):
    """The name of a branch in a small box over the commit at (x, y), with a
    short arrow to it."""
    w = _tw(name, T, "monobold") + 16
    style.dbox(ax, x - w / 2, y - 48, w, 24, tone=color, r=5)
    style.dcode(ax, x, y - 31, name, bold=True, color=color, ha="center")
    style.darrow(ax, (x, y - 23), (x, y - 10), tone=color)


def _branch():
    """The practice repository after each of its first three commits, one row
    each: every commit joined to its parent, the name main over the newest."""
    three = [C_README, C_TABLE, C_MEAN]
    made = {c["id"]: c for c in REPO["commits"]}
    _need([made[c]["parents"] for c, _ in three] == [[], [three[0][0]], [three[1][0]]],
          "the parents of the first three commits")
    _need(OUTS["log_3"].startswith(f"{three[2][0]} (HEAD -> main)"), "main on the third commit")
    rowh = 96
    fig, ax = style.diagram(FULL_W, 3 * rowh)
    xs = [250, 370, 490]
    for k in range(3):
        y = rowh * k + 60
        cid, message = three[k]
        style.dtext(ax, 0, y - 4, _commit_count(k + 1), size=16, kind="bold")
        style.dtext(ax, 0, y + 17, f"{made[cid]['author']}, {made[cid]['time']}", size=T, color=FG2)
        if k:
            _line(ax, [(xs[0], y), (xs[k], y)])
        for j in range(k + 1):
            _node(ax, xs[j], y, COMMIT, solid=j == k)
            style.dcode(ax, xs[j], y + 26, three[j][0], ha="center", bold=j == k, color=FG if j == k else FG2)
        _name_tag(ax, xs[k], y, "main")
        style.dtext(ax, xs[k] + 46, y + 5, f"“{message}”", size=15)
    style.save(fig, "viz_p05_branch")


def _commit_count(k):
    return f"{k} commit" + ("" if k == 1 else "s")


def _merge():
    """The merge 027d3e9: from 2bf681e Tomas's 983a52e and Smiltė's 2e9914a,
    then one commit with both as its parents, and main on it."""
    made = {c["id"]: c for c in REPO["commits"]}
    base, his, hers, merge = (made[c[0]] for c in (C_JUNE, C_WHERE, C_UNIT, C_MERGE))
    _need(his["parents"] == hers["parents"] == [base["id"]] and merge["parents"] == [hers["id"], his["id"]]
          and OUTS["merge_parents"] == f"{merge['id']} parents: {hers['id']} {his['id']}",
          "the two parents of the merge")
    _need([c["author"] for c in (base, his, hers, merge)] == ["Tomas", "Tomas", "Smiltė", "Smiltė"],
          "the authors of the four commits")
    fig, ax = style.diagram(FULL_W, 156)
    y, up = 80, 36
    at = {base["id"]: (150, y), his["id"]: (345, y - up), hers["id"]: (345, y + up), merge["id"]: (540, y)}
    _line(ax, [(84, y), (112, y)], dashed=True)
    _line(ax, [(112, y), at[base["id"]]])
    for c, color in ((his, OTHER), (hers, COMMIT)):
        x1, y1 = at[c["id"]]
        _line(ax, [at[base["id"]], (150 + 60, y1), (x1, y1)], color=color)
        _line(ax, [(x1, y1), (540 - 60, y1), at[merge["id"]]], color=color, lw=2.6)
    for c in (base, his, hers, merge):
        _node(ax, *at[c["id"]], OTHER if c["author"] == "Tomas" else COMMIT, solid=c is merge)

    def words(x, yy, c, ha, *, bold=False):
        style.dcode(ax, x, yy, c["id"], ha=ha, bold=bold)
        style.dtext(ax, x, yy + 19, f"{c['author']}, {c['time']}", size=T, color=FG2, ha=ha)
    words(152, y + 27, base, "right")
    for c, yy in ((his, y - up - 17), (hers, y + up + 27)):
        style.dcode(ax, 338, yy, c["id"], ha="right")
        style.dtext(ax, 350, yy, f"{c['author']}, {c['time']}", size=T, color=FG2)
    words(558, y + 5, merge, "left", bold=True)
    _name_tag(ax, 540, y, "main")
    style.dtext(ax, 666, y + 5, "2 parents:", size=15, kind="bold")
    style.dcode(ax, 746, y - 6, hers["id"], color=COMMIT)
    style.dcode(ax, 746, y + 16, his["id"], color=OTHER)
    style.save(fig, "viz_p05_merge")


def _remote_clone():
    """Three copies with the same six commits, aad8806 to 2bf681e: Tomas
    cloned, committed 2bf681e and pushed; Smiltė pulled."""
    fig, ax = style.diagram(FULL_W, 104)
    bw = 236
    gap = (FULL_W - 3 * bw) / 2
    for k, title in enumerate(("Smiltė's laptop", "GitHub", "Tomas's laptop")):
        x = k * (bw + gap)
        style.dbox(ax, x + 1, 1, bw - 2, 102, tone=REMOTE if k == 1 else None)
        style.dtext(ax, x + 14, 24, title, size=15, kind="bold", color=REMOTE if k == 1 else FG)
        xs = [x + 22 + 38.4 * j for j in range(len(SIX))]
        _line(ax, [(xs[0], 50), (xs[-1], 50)])
        for cx, cid in zip(xs, SIX):
            _node(ax, cx, 50, _author(cid), solid=cid == SIX[-1])
        style.dcode(ax, x + 14, 84, SIX[0], color=FG2)
        style.dcode(ax, x + bw - 14, 84, SIX[-1], color=OTHER, bold=True, ha="right")
    a, b = bw + 7, bw + gap - 7                 # the gap between Smiltė's laptop and GitHub
    c, d = 2 * bw + gap + 7, 2 * bw + 2 * gap - 7    # ... and between GitHub and Tomas's laptop
    _arrow_label(ax, (b, 56), (a, 56), "pull", FG2)
    _arrow_label(ax, (c, 36), (d, 36), "clone", FG2)
    _arrow_label(ax, (d, 78), (c, 78), "push", OTHER)
    style.save(fig, "viz_p05_remote_clone")


def _fork_branch():
    """master of root-project/root as a line of commits; the branch
    rhatcher/fix_year_2038 of nusense/root leaves it at e9d8214 (10
    December) with three commits of 11 December."""
    base = PR["master_from"]
    three = PR["branch"][:3]
    owner, branch = PR["fork_branch"].split(":")
    _need(base == num("root.pr.merge_base") == three[0]["parents"][0] == "e9d8214"
          and num("root.pr.merge_base_date_utc").startswith("2026-12-10")
          and num("root.pr.commits_when_opened") == len(three)
          and all(c["author_utc"].startswith("2026-12-11") for c in three)
          and all(b["parents"] == [a["id"]] for a, b in zip(three, three[1:])),
          "the branch of pull request #24588")
    fig, ax = style.diagram(FULL_W, 98)
    ym, yb, xbase = 34, 68, 300
    style.dcode(ax, 0, ym + 5, "root-project/root")
    style.dcode(ax, 0, yb + 5, f"{owner}/root")
    xs = [228, xbase, 392, 484, 576, 668]
    _line(ax, [(184, ym), (206, ym)], dashed=True)
    _line(ax, [(206, ym), (716, ym)])
    _line(ax, [(716, ym), (740, ym)], dashed=True)
    for x in xs:
        _node(ax, x, ym, COMMIT, ghost=x != xbase)
    style.dcode(ax, xbase, ym - 15, base, bold=True, ha="center")
    style.dtext(ax, xbase + 36, ym - 15, "10 December", size=T, color=FG2)
    style.dcode(ax, 752, ym + 5, "master", bold=True, color=COMMIT)
    bx = [372, 464, 556]
    _line(ax, [(xbase, ym), (xbase + 24, yb), (bx[-1], yb)], color=OTHER)
    for x, c in zip(bx, three):
        _node(ax, x, yb, OTHER)
        style.dcode(ax, x, yb + 26, c["id"], color=FG2, ha="center")
    style.dcode(ax, bx[-1] + 20, yb + 5, branch, bold=True, color=OTHER)
    style.dtext(ax, bx[-1] + 46, yb + 26, "3 commits, 11 December", size=T, color=FG2)
    style.save(fig, "viz_p05_fork_branch")


# ---- halving ---------------------------------------------------------------------------

def _halve(count, first_wrong):
    """Commits 1 ... count, the result wrong from first_wrong on: the commits
    tested and the candidates left after each test."""
    lo, hi, tests, left = 1, count, [], [(1, count)]
    while hi > lo:
        mid = lo + (hi - lo + 1) // 2 - 1
        wrong = mid >= first_wrong
        tests.append((mid, wrong))
        lo, hi = (lo, mid) if wrong else (mid + 1, hi)
        left.append((lo, hi))
    return tests, left


def _halving_16():
    """Sixteen commits, the result wrong from commit 11 on: the tests of 8,
    12, 10 and 11, and under them the commits still in question, 16, 8, 4,
    2, 1."""
    tests, left = _halve(16, 11)
    _need([t for t, _ in tests] == [8, 12, 10, 11] and [w for _, w in tests] == [False, True, False, True]
          and [b - a + 1 for a, b in left] == num("halving.16") and left[-1] == (11, 11),
          "the four tests of the 16 commits")
    fig, ax = style.diagram(HALF_W, 206)
    x0, dx, yn = 12, 22.6, 14

    def x(k):
        return x0 + dx * (k - 1)
    _line(ax, [(x(1), yn), (x(16), yn)])
    verdict = dict(tests)
    for k in range(1, 17):
        tested = k in verdict
        _node(ax, x(k), yn, (WARN if verdict[k] else OK) if tested else COMMIT, r=6,
              solid=tested, ghost=not tested)
        style.dtext(ax, x(k), yn + 28, str(k), size=T, ha="center",
                    kind="bold" if tested else "sans", color=FG if tested else FG2)
    for j, (a, b) in enumerate(left):
        y = 70 + 30 * j
        last = j == len(left) - 1
        _line(ax, [(x(a) - 7, y), (x(b) + 7, y)], color=WARN if last else FG2, lw=7)
        style.dtext(ax, HALF_W - 1, y + 5, str(b - a + 1), size=15, kind="bold", ha="right",
                    color=WARN if last else FG)
        if j:
            k, wrong = tests[j - 1]
            style.dtext(ax, x0 - 7, y + 5, f"test {k}: {'wrong' if wrong else 'right'}", size=T,
                        color=WARN if wrong else OK)
    style.save(fig, "viz_p05_halving_16")


def _halving_bar():
    """The 99 890 commits of ROOT's master as a bar, halved 17 times: every
    cut drawn to scale, on three bars, each the left end of the one above
    enlarged (1561 commits, then 25)."""
    total = num("root.commits_master")
    chain = [total]
    while chain[-1] > 1:
        chain.append(math.ceil(chain[-1] / 2))
    _need(chain == num("root.halving_chain") and len(chain) - 1 == num("root.halvings") == 17
          and total == 99890, "the 17 halvings of 99 890 commits")
    p16, p17 = num("pow2.16_17")
    _need(p16 < total < p17 and (p16, p17) == (2 ** 16, 2 ** 17), "2^16 < 99 890 < 2^17")
    bars = [chain[0:7], chain[6:13], chain[12:18]]       # each: its length, then its cuts
    _need(sum(len(b) - 1 for b in bars) == 17 and bars[1][0] == 1561 and bars[2][0] == 25,
          "17 cuts on three bars")
    fig, ax = style.diagram(HALF_W, 206)
    x0, w, bh = 1, HALF_W - 2, 28
    tops = [2, 89, 176]
    named = [{49945, 24973}, {781, 391}, {13, 7, 4, 2, 1}]
    for j, (bar, top) in enumerate(zip(bars, tops)):
        length, cuts = bar[0], bar[1:]
        ax.add_patch(Rectangle((x0, top), w, bh, fc=style._tint(COMMIT, 0.16), ec=COMMIT, lw=1.2 * PT))
        style.dtext(ax, x0 + w - 7, top + 19, f"{n(length)} commits", size=T, ha="right", kind="bold")
        for c in cuts:
            cx = x0 + w * c / length
            _line(ax, [(cx, top), (cx, top + bh)], color=FG, lw=1.4, zorder=4)
            if c in named[j]:
                style.dtext(ax, cx + 5, top + 19, n(c), size=T, color=FG2)
        if j < 2:                                # the left end, enlarged on the next bar
            end = x0 + w * cuts[-1] / length
            for p, q in (((x0, top + bh), (x0, tops[j + 1])), ((end, top + bh), (x0 + w, tops[j + 1]))):
                _line(ax, [p, q], color=DIM, lw=1.0, dashed=True, zorder=1)
    style.save(fig, "viz_p05_halving_bar")


FIGURES = {
    "viz_p05_changes": _changes,
    "viz_p05_places": _places,
    "viz_p05_add": _add,
    "viz_p05_commit": _commit,
    "viz_p05_branch": _branch,
    "viz_p05_merge": _merge,
    "viz_p05_remote_empty": lambda: _remote("viz_p05_remote_empty", HALF_W, pushed=False),
    "viz_p05_remote_pushed": lambda: _remote("viz_p05_remote_pushed", HALF_W, pushed=True),
    "viz_p05_push": _push,
    "viz_p05_restore": _restore,
    "viz_p05_revert": _revert,
    "viz_p05_ways_shared": _ways_shared,
    "viz_p05_ways_fork": _ways_fork,
    "viz_p05_remote_clone": _remote_clone,
    "viz_p05_fork_branch": _fork_branch,
    "viz_p05_halving_16": _halving_16,
    "viz_p05_halving_bar": _halving_bar,
}
