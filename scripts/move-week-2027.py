#!/usr/bin/env python3
"""Move "Algorithms and Data Structures" from week 6 to week 12, 2027 edition only.

A one-off tool (owner's decision of 22 December 2026, decisions log). It does
the mechanical part; what needs judgement is a separate edit list. Run it from
the repository root, on a clean tree, after the correction branches are merged:

    python3 scripts/move-week-2027.py --dry-run     # print every change, write nothing
    python3 scripts/move-week-2027.py               # do it (git mv, edits; no commit)
    node scripts/gen-entries.mjs                    # then: glossary.md, symbols.md

Old week -> new week: 6 -> 12, 7 -> 6, 8 -> 7, 9 -> 8, 10 -> 9, 11 -> 10, 12 -> 11;
1 to 5, 13 and 14 stay. Every number goes through MAP once, on the text as it was
read, so 6 -> 12 is never taken on to 11.

What it changes
  decks.json       slug, source file, seminar and order of the 2027 lines; the block
                   of Algorithms (BLOCK_OF_12). Lines without "edition": 2027 stay
                   as they are, byte for byte.
  files (git mv)   2027 slide files, glossary/2027/NN.md, lecture_N.md, seminar_NN.md
  mkdocs.yml       the numbered nav lines of both groups, and their order
  pages and decks  links to lecture_N.md and seminar_NN.md, page headings, the
                   "Paired lecture" line, "Lecture N", "Seminar N" and "week N", the
                   folders a seminar makes (figures-s07, seminar-08)
  notation.json    week, first, meaning, rule, budget, budget_notes
  terms.json       week, meaning, note
  datasets.json    "Seminar N" in its texts
  style-guide.md   P-numbers (there they are weeks)
  code             the week numbers of check-style.test.mjs and one comment of
                   notation.mjs; WEEKS in figures/src/p01_figures.py
  notes            the deck agent's brief: the old-to-new table, and the paths of the
                   reference deck and its page; the kit contract: its example entry of
                   decks.json; one dated entry in the decisions log

What it leaves
  ids of the build: figure families p01-p14, viz_pNN_*.svg, data2027/pNN*.json,
  deck="pNN" and src="pNN", img/sNN folders of the workbook, brief names P1-P14
  ("P6 brief", "source" fields, docs/research/2027/PNN*). The table says so.
  The briefs, the review and the 2026 edition. Ranges and lists of weeks
  ("weeks 8-12", "Seminars 6 and 7"). Old slugs and slide file names outside the
  files above. All of these are printed at the end; those in history (briefs,
  review, research, delivery log, parked and 2026 decks) only as a count per file.

Exit status: 0 done; 1 refused, nothing written; 2 done, but an expected exact
text was not found (listed under NOT APPLIED).
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

MAP = {6: 12, 7: 6, 8: 7, 9: 8, 10: 9, 11: 10, 12: 11}
STEMS = {  # old week -> the words of its slug: the script refuses when they differ
    6: "algorithms-and-data-structures", 7: "data-visualisation-2027",
    8: "describing-data-and-probability", 9: "uncertainty-of-a-measurement",
    10: "fitting-by-gradient-descent", 11: "a-signal-on-a-background",
    12: "reproducible-workflows-and-tests"}
SLUG_STEM = {"data-visualisation-2027": "data-visualisation"}      # free under number 06
FILE_STEM = {"Data_Visualisation_2027": "Data_Visualisation"}
BLOCK_OF_12 = "C"          # weeks 13 and 14 are in C; "A" is Foundations & Tooling

DECKS = "lectures/content/decks.json"
NAV = "lectures/workbook/mkdocs.yml"
SLIDES = "lectures/content/slides/"
GLOSSARY = "lectures/content/glossary/2027/"
LECTURES = "lectures/workbook/docs/lectures/"
SEMINARS = "lectures/workbook/docs/seminars/"
NOTATION = "lectures/content/notation.json"
TERMS = "lectures/content/terms.json"
DATASETS = "lectures/content/datasets.json"
STYLE = "docs/style-guide.md"
BRIEF = "docs/superpowers/specs/2026-12-21-course-2027-deck-agent-brief.md"
CONTRACT = "docs/superpowers/specs/2026-12-21-course-2027-kit-contract.md"
LOG = "docs/superpowers/specs/2026-12-21-course-2027-decisions.md"


def new(n):
    return MAP.get(int(n), int(n))


def like(old):
    """The new number, written as the old one was: 08 -> 07, 6 -> 12, 10 -> 9."""
    if int(old) not in MAP:
        return old
    return f"{new(old):02d}" if old.startswith("0") else str(new(old))


class Refused(Exception):
    pass


class Move:
    def __init__(self):
        self.old = {}            # path -> text as read
        self.new = {}            # path -> text to write
        self.spans = {}          # path -> [(start, end)] of the old text that was changed
        self.lines = {}          # path -> [(line number, old line, new line)]
        self.kinds = Counter()
        self.renames = []        # (old path, new path)
        self.missing = []

    def read(self, path):
        if path not in self.old:
            # newline="" keeps CRLF files as they are
            with open(path, encoding="utf-8", newline="") as f:
                self.old[path] = f.read()
            self.new[path] = self.old[path]
        return self.old[path]

    def sub(self, path, rules):
        """Every rule on the text as read, in one pass. A rule is
        (kind, regex, function of the match); two rules never touch the same span."""
        text = self.read(path)
        hits = []
        for kind, rx, fn in rules:
            for m in re.finditer(rx, text, re.M):
                out = fn(m)
                if out is not None:
                    hits.append((m.start(), m.end(), out, kind))
        hits.sort()
        for a, b in zip(hits, hits[1:]):
            if b[0] < a[1]:
                raise Refused(f"{path}: two rules on one text: {text[a[0]:b[1]]!r}")
        out, at = [], 0
        for start, end, repl, kind in hits:
            out += [text[at:start], repl]
            at = end
            if repl != text[start:end]:
                self.kinds[kind] += 1
                self.spans.setdefault(path, []).append((start, end))
        self.new[path] = "".join(out) + text[at:]

    def exact(self, path, pairs, kind):
        """Fixed texts; each must stand exactly once in the file."""
        self.read(path)
        for a, b in pairs:
            text = self.new[path]
            if text.count(a) != 1:
                self.missing.append(f"{path}: found {text.count(a)} times, expected once: {a!r}")
                continue
            self.new[path] = text.replace(a, b)
            self.kinds[kind] += 1
            at = self.old[path].find(a)
            if at >= 0:
                self.spans.setdefault(path, []).append((at, at + len(a)))


# ---- decks.json ----------------------------------------------------------------------

def slug_and_file(deck):
    n, stem = deck["slug"].split("-", 1)
    num, name = deck["srcs"][0].split("_", 1)
    name = name[:-3]
    w = new(n)
    return f"{w:02d}-{SLUG_STEM.get(stem, stem)}", f"{w:02d}_{FILE_STEM.get(name, name)}.md"


def move_decks(mv):
    text = mv.read(DECKS)
    decks = json.loads(text)["decks"]
    ours = {int(d["slug"][:2]): d for d in decks if d.get("edition") == 2027 and d["slug"][:2].isdigit()}
    if ours.get(12, {}).get("slug", "").endswith(STEMS[6]) or not ours.get(6, {}).get("slug", "").endswith(STEMS[6]):
        raise Refused("Algorithms and Data Structures is not week 6 of the 2027 edition: already moved?")
    for n, stem in STEMS.items():
        d = ours.get(n)
        if not d or d["slug"] != f"{n:02d}-{stem}":
            raise Refused(f"decks.json: week {n} is {d and d['slug']}, expected {n:02d}-{stem}")
        if len(d["srcs"]) != 1 or d["srcs"][0][:2] != f"{n:02d}" or d.get("seminar") != n or "week" in d:
            raise Refused(f"decks.json: {d['slug']} has an unexpected form (srcs, seminar or week)")
    others = {d["slug"] for d in decks if d.get("edition") != 2027}
    files = {s for d in decks if d.get("edition") != 2027 for s in d["srcs"]}
    new_name = {n: slug_and_file(ours[n]) for n in STEMS}
    for slug, file in new_name.values():
        if slug in others or file in files:
            raise Refused(f"{slug} or {file} is a 2026 deck")

    lines = text.split("\n")
    at = [i for i, l in enumerate(lines) if '"edition": 2027' in l and re.search(r'"slug": "\d\d-', l)]
    if len(at) != len(ours):
        raise Refused("decks.json: a 2027 deck is not on one line of its own")
    if at != list(range(at[0], at[-1] + 1)):
        raise Refused("decks.json: the 2027 decks do not stand together")
    commas = [l.rstrip().endswith(",") for l in (lines[i] for i in at)]
    moved = []
    for i in at:
        l = lines[i].rstrip().rstrip(",")
        n = int(re.search(r'"slug": "(\d\d)-', l).group(1))
        if n in MAP:
            slug, file = new_name[n]
            for a, b in ((f'"slug": "{ours[n]["slug"]}"', f'"slug": "{slug}"'),
                         (f'"{ours[n]["srcs"][0]}"', f'"{file}"'),
                         (f'"seminar": {n}', f'"seminar": {MAP[n]}')):
                if l.count(a) != 1:
                    raise Refused(f"decks.json: {a} not found once in the line of {ours[n]['slug']}")
                l = l.replace(a, b)
            mv.kinds["decks.json: slug, source, seminar"] += 3
            if MAP[n] == 12 and ours[n]["block"] != BLOCK_OF_12:
                l = l.replace(f'"block": "{ours[n]["block"]}"', f'"block": "{BLOCK_OF_12}"')
                mv.kinds["decks.json: block"] += 1
            mv.renames.append((SLIDES + ours[n]["srcs"][0], SLIDES + file))
        moved.append((new(n), l))
    moved.sort()
    for i, comma, (_, l) in zip(at, commas, moved):
        lines[i] = l + ("," if comma else "")
    out = "\n".join(lines)
    a = [d for d in json.loads(text)["decks"] if d.get("edition") != 2027]
    b = [d for d in json.loads(out)["decks"] if d.get("edition") != 2027]
    assert a == b
    assert [l for l in text.split("\n") if '"edition": 2027' not in l] == \
           [l for l in out.split("\n") if '"edition": 2027' not in l]
    start = sum(len(l) + 1 for l in text.split("\n")[:at[0]])
    end = sum(len(l) + 1 for l in text.split("\n")[:at[-1] + 1])
    mv.spans[DECKS] = [(start, end)]
    mv.new[DECKS] = out
    return [SLIDES + s for d in ours.values() for s in d["srcs"]]


# ---- the workbook's navigation -------------------------------------------------------

def move_nav(mv):
    text = mv.read(NAV)
    lines = text.split("\n")
    for what, rx, put in (
        ("lecture", r"^(\s+- )(\d\d)( .*: lectures/lecture_)(\d+)(\.md\s*)$",
         lambda m, w: f"{m[1]}{w:02d}{m[3]}{w}{m[5]}"),
        ("seminar", r"^(\s+- )(\d\d)( · .*\(Seminar )(\d+)(\): seminars/seminar_)(\d\d)(\.md\s*)$",
         lambda m, w: f"{m[1]}{w:02d}{m[3]}{w}{m[5]}{w:02d}{m[7]}")):
        slots, rows = [], []
        for i, l in enumerate(lines):
            m = re.match(rx, l)
            if m:
                if int(m[2]) != int(m[4]):
                    raise Refused(f"mkdocs.yml, line {i + 1}: two numbers on one line: {l}")
                slots.append(i)
                rows.append((new(m[2]), put(m, new(m[2]))))
                mv.kinds[f"mkdocs.yml: nav line, {what}"] += int(m[2]) in MAP
        if [r[0] for r in sorted(rows)] != list(range(1, 15)):
            raise Refused(f"mkdocs.yml: the {what} lines are not 1 to 14")
        for i, (_, l) in zip(slots, sorted(rows)):
            lines[i] = l
        offs = [0]
        for l in text.split("\n"):
            offs.append(offs[-1] + len(l) + 1)
        mv.spans.setdefault(NAV, []).extend((offs[i], offs[i + 1] - 1) for i in slots)
    mv.new[NAV] = "\n".join(lines)


# ---- text of the edition --------------------------------------------------------------

# no range or list after the number: "week 8–12", "Seminar 6 and 7" need a reader
ALONE = r"(?!\d)(?!\s*(?:[–—-]|to|and|or|,)\s*\d)"
LINK_LECTURE = ("link to a lecture page", r"\blecture_(\d{1,2})(?=\.md)", lambda m: f"lecture_{new(m[1])}")
LINK_SEMINAR = ("link to a seminar page", r"\bseminar_(\d\d)(?=\.md)", lambda m: f"seminar_{new(m[1]):02d}")
PROSE = ("Lecture N, Seminar N, week N in text", r"\b([Ll]ecture|[Ss]eminar|[Ww]eek)(\s+)(\d{1,2})" + ALONE,
         lambda m: f"{m[1]}{m[2]}{like(m[3])}")
SEMINAR_ONLY = ("Seminar N in datasets.json", r"\b(Seminar )(\d{1,2})" + ALONE,
                lambda m: f"{m[1]}{like(m[2])}")
TITLE = ("lecture page heading", r"\A# (\d{1,2})(?=: )", lambda m: f"# {new(m[1])}")
PAIRED = ("Paired lecture line", r"(?<=^\*\*Paired lecture:\*\* )(\d\d)(?= )", lambda m: f"{new(m[1]):02d}")
FOLDER = ("folder a seminar makes", r"(?<=[A-Za-z0-9])(-[sS])(\d\d)\b", lambda m: f"{m[1]}{new(m[2]):02d}")
FOLDER_LONG = ("folder a seminar makes", r"\b(seminar-|SEMINAR-)(\d\d)\b", lambda m: f"{m[1]}{new(m[2]):02d}")


def p_weeks(text):
    """P-numbers that are weeks; 'P6 brief' and 'brief P6' are names of files."""
    return re.sub(r"(?<!brief )\bP(\d{1,2})\b(?! brief)", lambda m: f"P{new(m[1])}", text)


def move_pages(mv, decks):
    links = [LINK_LECTURE, LINK_SEMINAR, PROSE]
    for path in decks:
        mv.sub(path, links)
    for n in range(1, 15):
        g, l, s = f"{GLOSSARY}{n:02d}.md", f"{LECTURES}lecture_{n}.md", f"{SEMINARS}seminar_{n:02d}.md"
        for p in (g, l, s):
            if not Path(p).exists():
                raise Refused(f"{p} is missing")
        mv.sub(g, links)
        mv.sub(l, links + [TITLE])
        mv.sub(s, links + [PAIRED, FOLDER, FOLDER_LONG])
        if n in MAP:
            mv.renames += [(g, f"{GLOSSARY}{MAP[n]:02d}.md"), (l, f"{LECTURES}lecture_{MAP[n]}.md"),
                           (s, f"{SEMINARS}seminar_{MAP[n]:02d}.md")]
    mv.sub("lectures/workbook/docs/setup.md", links)
    mv.sub(DATASETS, [SEMINAR_ONLY])


# ---- the registries ------------------------------------------------------------------

ABOUT = (" P1 to P14 in first, meaning, rule, budget and budget_notes are weeks in the order since"
         " Algorithms moved to week 12; in source, and in \\\"P6 brief\\\", they are the names of the"
         " briefs, in the order before it.")


def move_registry(mv, path, fields, about):
    text = mv.read(path)

    def text_field(m):
        return m[1] + p_weeks(m[2])

    mv.sub(path, [
        (f"{Path(path).name}: week", r'^(\s*"week": )(\d+)', lambda m: f"{m[1]}{new(m[2])}"),
        (f"{Path(path).name}: P-numbers in a text", rf'^(\s*"(?:{fields})": ")(.*)$', text_field),
        (f"{Path(path).name}: budget", r'^(\s*)"P(\d+)"(: )(.*?)(,?)$',
         lambda m: f'{m[1]}"P{new(m[2])}"{m[3]}{p_weeks(m[4]) if m[4].startswith(chr(34)) else m[4]}{m[5]}'),
    ])
    lines = mv.new[path].split("\n")
    i = 0
    while i < len(lines):                      # each run of "PN": lines back in the order of the weeks
        j = i
        while j < len(lines) and re.match(r'\s*"P\d+": ', lines[j]):
            j += 1
        if j > i:
            last = [l.endswith(",") for l in lines[i:j]]
            rows = sorted((l.rstrip(",") for l in lines[i:j]), key=lambda l: int(re.search(r'"P(\d+)"', l)[1]))
            lines[i:j] = [l + ("," if c else "") for l, c in zip(rows, last)]
        i = j + 1
    out = "\n".join(lines)
    if about:
        out, n = re.subn(r'^(\s*"_about": ".*?)(",?)$', lambda m: m[1] + ABOUT + m[2], out, count=1, flags=re.M)
        mv.kinds[f"{Path(path).name}: a sentence in _about"] += n
    json.loads(out)
    mv.new[path] = out


# ---- code, style guide, notes --------------------------------------------------------

def move_code(mv):
    mv.exact("scripts/check-style.test.mjs", [
        ("GOOD is a 2027 deck of week 10 ", "GOOD is a 2027 deck of week 9 "),
        ("(m, P11, in P10)", "(m, P10, in P9)"),
        ("budget: { P10: 8 }", "budget: { P9: 8 }"),
        ("edition2027: true, week: 10, notation", "edition2027: true, week: 9, notation"),
    ], "check-style.test.mjs: week")
    mv.exact("scripts/notation.mjs", [("(`f`: the line in P10,", "(`f`: the line in P9,")], "comment")
    mv.exact("figures/src/p07_figures.py", [
        ("deck 07_Data_Visualisation_2027.md", "deck 06_Data_Visualisation.md")], "comment")
    mv.exact("figures/src/p01_figures.py", [
        ('"Git and GitHub", "Algorithms and Data Structures",', '"Git and GitHub",'),
        ('"Reproducible Workflows and Tests", "From a Laptop to the Grid"',
         '"Reproducible Workflows and Tests", "Algorithms and Data Structures",\n    "From a Laptop to the Grid"'),
    ], "p01_figures.py: WEEKS")
    mv.sub(STYLE, [("style-guide.md: P-numbers", r"\bP(\d{1,2})\b", lambda m: f"P{new(m[1])}")])


def table(mv, names):
    """The image folder is the one the 2027 seminar page shows images from, if any:
    img/s08, s09 and s10 exist too, but belong to pages of 2026."""
    rows = ["| Week now | Lecture | Week before; name of its brief | Ids that keep the old number |", "|--|--|--|--|"]
    for old, week in sorted(MAP.items(), key=lambda kv: kv[1]):
        folders = sorted(set(re.findall(r"\bimg/s\d\d\w*(?=/)", mv.old[f"{SEMINARS}seminar_{old:02d}.md"])))
        img = "".join(f", `{f}/`" for f in folders)
        rows.append(f"| {week} | {names[old]} | {old}; P{old} | `data2027/p{old}*.json`, `deck=\"p{old}\"`,"
                    f" `viz_p{old:02d}_*.svg`, `p{old:02d}_figures.py`{img} |")
    return rows


def move_notes(mv, day):
    names = {int(d["slug"][:2]): d["title"].split(",")[0] for d in json.loads(mv.old[DECKS])["decks"]
             if d.get("edition") == 2027 and d["slug"][:2].isdigit()}
    mv.exact(BRIEF, [
        ("slides/10_Fitting_by_Gradient_Descent.md`", "slides/09_Fitting_by_Gradient_Descent.md`"),
        ("docs/lectures/lecture_10.md`", "docs/lectures/lecture_9.md`"),
    ], "deck agent's brief: the reference deck and its page")
    mv.exact(CONTRACT, [
        ('{"slug": "10-fitting-by-gradient-descent"', '{"slug": "09-fitting-by-gradient-descent"'),
        ('"srcs": ["10_Fitting_by_Gradient_Descent.md"]', '"srcs": ["09_Fitting_by_Gradient_Descent.md"]'),
        ('"edition": 2027, "seminar": 10}', '"edition": 2027, "seminar": 9}'),
    ], "kit contract: the example entry")
    text = mv.new[BRIEF]
    head = "\n## Slide form (as the reference deck)\n"
    if text.count(head) != 1:
        mv.missing.append(f"{BRIEF}: the heading {head.strip()!r} is not there once; the table was not added")
    else:
        note = ["", "## Week numbers and ids since Algorithms moved to week 12", "",
                f"Moved on {day} (decisions log; `scripts/move-week-2027.py`). Weeks 1 to 5, 13 and 14",
                "stay. Slide files, slugs, workbook pages, the glossary sources, `decks.json`, and the",
                "weeks in `notation.json` and `terms.json` carry the week of now. The ids of the build,",
                "which no reader sees, keep the number of the week before, and so do the comments of",
                "components and scripts (\"week 8\" in `MissSquares2027.vue` is Describing Data), the",
                "briefs, the research notes and the review. New images of a seminar page go into",
                "the folder of the table's row. A row without one has none yet and takes a new name:",
                "`img/s08/`, `img/s09/` and `img/s10/` belong to pages of 2026.", "", *table(mv, names), ""]
        mv.new[BRIEF] = text.replace(head, "\n".join(note) + head)
        mv.kinds["note: old-to-new table"] += 1
    text = mv.read(LOG)
    entry = [f"- **Algorithms and Data Structures is week 12** (done on {day}; the owner's answer 1",
             "  above). `scripts/move-week-2027.py` renamed the files and changed the numbers of the",
             "  2027 edition; the texts that needed a reader were edited by hand from its list. New",
             "  order: 6 Data Visualisation, 7 Describing Data and Probability, 8 Uncertainty of a",
             "  Measurement, 9 Fitting by Gradient Descent, 10 A Signal on a Background,",
             "  11 Reproducible Workflows and Tests, 12 Algorithms and Data Structures. The briefs",
             "  (`2027-briefs/`), the review and the entries above keep the old numbers; which id",
             "  belongs to which week stands in the deck agent's brief, under \"Week numbers and ids\"."]
    mv.new[LOG] = text.rstrip("\n") + "\n" + "\n".join(entry) + "\n"
    mv.kinds["note: decisions log"] += 1


# ---- what is left --------------------------------------------------------------------

WORDS = "six|seven|eight|nine|ten|eleven|twelve|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth"
MENTION = re.compile(
    r"\b(?i:weeks?|lectures?|seminars?|decks?)[ \n-]+(?P<a>\d{1,2})(?!\d)(?P<range>\s*(?:[–—-]|to|and|or|,)\s*\d+)?"
    rf"|\b(?i:weeks?|lectures?|seminars?)\s+(?i:{WORDS})\b|\b(?i:{WORDS})\s+(?i:weeks?|lectures?|seminars?)\b"
    r"|\b(?i:last|next|previous|earlier|later|coming)\s+(?i:week|lecture|seminar)s?\b"
    r"|\b(?P<f>0[6-9]|1[0-2])[-_](?i:algorithms[-_]and|data[-_]visualisation[-_]2027|describing[-_]data"
    r"|uncertainty[-_]of|fitting[-_]by|a[-_]signal|reproducible[-_]workflows)[\w-]*(?:\.md)?"
    r"|\bP(?P<b>\d{1,2})\b|\blecture_(?P<c>\d+)|\bseminar_(?P<d>\d+)|\b[\w-]*-s(?P<e>\d\d)\b")
BRIEF_NAME = re.compile(r"\bP\d{1,2} brief|\bbrief,? P\d{1,2}\b|\bP\d{1,2}[- ](?:\d+(?:\.\d+)?\b|numbers|machine-check)|2027-briefs/P\d")
IDS = re.compile(r"\bviz_p\d\d\w*|\bp\d{1,2}b?(?:_\w+)?(?:\.json|\.py)?\b|\bimg/s\d\d\b")
HISTORY = ("docs/superpowers/", "docs/research/", "docs/delivery-log.md", "lectures/content/parked/",
           "lectures/workbook/parked/", "misc/", ".claude/", ".agents/", "ff2026/", "patches/")
GENERATED = ("lectures/workbook/docs/glossary.md", "lectures/workbook/docs/symbols.md")
CODE = (".py", ".mjs", ".js", ".ts", ".mts", ".vue", ".css", ".json", ".sh", ".yml", ".yaml")


def leftovers(mv, decks, tracked):
    """(group -> rows, group -> file -> lines, counters): what the change did not touch.
    Line numbers are those of the file before it; only p01_figures.py gains a line."""
    now = dict(mv.renames)
    ours = set(decks) | {NOTATION, TERMS, DATASETS, STYLE, "lectures/workbook/docs/setup.md", NAV,
                         SLIDES + "99_Kit_Gallery.md"}
    for n in range(1, 15):
        ours |= {f"{GLOSSARY}{n:02d}.md", f"{LECTURES}lecture_{n}.md", f"{SEMINARS}seminar_{n:02d}.md"}
    full = {"text of the 2027 edition": [], "workbook pages about the 2026 lectures": [],
            "the deck agent's brief (PNN there names a brief)": []}
    short = {"names of briefs (they keep their numbers)": {}, "code, comments and data files": {},
             "text of the repository and the 2026 edition": {}}
    stays, ids, history = Counter(), Counter(), Counter()
    for path in tracked:
        if path in GENERATED or path.endswith((".svg", ".csv", ".png", ".jpg", ".lock", "pnpm-lock.yaml")) \
                or path == "scripts/move-week-2027.py":
            continue
        try:
            with open(path, encoding="utf-8", newline="") as f:
                text = mv.old.get(path) or f.read()
        except (UnicodeDecodeError, IsADirectoryError, FileNotFoundError):
            continue
        masked = list(text)
        for a, b in mv.spans.get(path, []):
            masked[a:b] = ["\n" if c == "\n" else " " for c in masked[a:b]]
        masked = "".join(masked)
        for m in MENTION.finditer(masked):
            number = next((int(g) for g in (m["a"], m["b"], m["c"], m["d"], m["e"], m["f"]) if g), None)
            in_range = m["range"] and any(int(k) in MAP for k in re.findall(r"\d+", m["range"]))
            if number is not None and number not in MAP and not in_range:
                stays[path in ours] += 1
                continue
            if (path.startswith(HISTORY) and path != BRIEF) or (path.startswith(SLIDES) and path not in ours):
                history[path] += 1
                continue
            line = masked.count("\n", 0, m.start()) + 1
            what = " ".join(m[0].split())
            around = masked[max(0, m.start() - 14):m.end() + 14]
            if BRIEF_NAME.search(around) or (m["b"] and path == DATASETS):
                key = "names of briefs (they keep their numbers)"
            elif path in ours or path == BRIEF or path.startswith("lectures/workbook/docs/"):
                lo = masked.rfind("\n", 0, m.start()) + 1
                hi = masked.find("\n", m.start())
                row = text[lo:hi if hi >= 0 else None]
                k = max(0, m.start() - lo - 60)
                full["text of the 2027 edition" if path in ours else
                     "the deck agent's brief (PNN there names a brief)" if path == BRIEF else
                     "workbook pages about the 2026 lectures"].append(
                    (now.get(path, path), line, what, row[k:k + 150].strip()))
                continue
            else:
                key = "code, comments and data files" if path.endswith(CODE) or path.startswith("figures/") else \
                    "text of the repository and the 2026 edition"
            short[key].setdefault(now.get(path, path), []).append((line, what))
        if path in ours:
            for m in IDS.finditer(text):
                ids["viz_pNN" if m[0].startswith("viz") else "img/sNN" if m[0].startswith("img") else "pNN"] += 1
    return full, short, stays, ids, history


def changed_lines(old, text):
    import difflib
    a, b = old.split("\n"), text.split("\n")
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != "equal":
            yield i1 + 1, a[i1:i2], b[j1:j2]


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true", help="print every change and write nothing")
    ap.add_argument("--no-leftovers", action="store_true", help="do not print the mentions that were left")
    args = ap.parse_args()
    if not Path(DECKS).exists() or not Path(".git").exists():
        raise Refused("run it from the repository root")
    mv = Move()
    decks = move_decks(mv)                      # refuses content that has moved already
    dirty = git("status", "--porcelain", "--untracked-files=no").splitlines()
    if dirty and not args.dry_run:
        raise Refused("the tree has changes that are not committed:\n  " + "\n  ".join(dirty[:10]))
    move_nav(mv)
    move_pages(mv, decks)
    move_registry(mv, NOTATION, "first|meaning|rule", True)
    move_registry(mv, TERMS, "meaning|note", False)
    move_code(mv)
    move_notes(mv, datetime.date.today().strftime("%-d %B %Y"))

    sources = {a for a, _ in mv.renames}
    for a, b in mv.renames:
        if Path(b).exists() and b not in sources:
            raise Refused(f"{b} exists already")
    mv.kinds["file renamed (git mv)"] = len(mv.renames)
    tracked = git("ls-files").splitlines()
    full, short, stays, ids, history = leftovers(mv, decks, tracked)

    if args.dry_run:
        for a, b in mv.renames:
            print(f"git mv {a} {b}")
        for path in sorted(mv.new):
            if mv.new[path] != mv.old[path]:
                print(f"\n{path}")
                for line, a, b in changed_lines(mv.old[path], mv.new[path]):
                    print(*(f"  {line + k}: - {l}" for k, l in enumerate(a)), *(f"  {line}: + {l}" for l in b), sep="\n")
    else:
        for path, text in mv.new.items():
            if text != mv.old[path]:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(text)
        for a, b in mv.renames:                 # a cycle: through names nobody has
            git("mv", a, a + ".moving")
        for a, b in mv.renames:
            git("mv", a + ".moving", b)

    if not args.no_leftovers:
        print("\nLEFT AS THEY ARE: mentions of a week that moved, of a range, or in words")
        for key, rows in full.items():
            print(f"\n  {key}: {len(rows)}")
            for path, line, what, row in rows:
                print(f"    {path}:{line}: [{what}] {row}")
        for key, files in short.items():
            print(f"\n  {key}: {sum(map(len, files.values()))} in {len(files)} files (path: line [mention])")
            for path, hits in files.items():
                print(f"    {path}: " + ", ".join(f"{line} [{what}]" for line, what in hits))
        print(f"\n  history, parked and 2026 decks, not listed line by line: {sum(history.values())} "
              f"mentions in {len(history)} files")
        for path, n in sorted(history.items()):
            print(f"    {n:4d}  {path}")
        print("\n  ids that keep their numbers, in the 2027 text: "
              + ", ".join(f"{n} {k}" for k, n in sorted(ids.items())))
        print(f"  mentions of weeks that do not move (1-5, 13, 14 and above): {stays[True]} in the 2027 "
              f"text, {stays[False]} elsewhere")

    print("\n" + ("WOULD CHANGE" if args.dry_run else "CHANGED"))
    for kind, n in sorted(mv.kinds.items()):
        if n:
            print(f"  {n:4d}  {kind}")
    print(f"  in {sum(mv.new[p] != mv.old[p] for p in mv.new)} files")
    if mv.missing:
        print("\nNOT APPLIED (edit by hand)")
        for m in mv.missing:
            print("  " + m)
    if not args.dry_run:
        print("\nNext: node scripts/gen-entries.mjs (glossary.md, symbols.md), then the edit list, then "
              "figures/src/build.py --only p01.")
    return 2 if mv.missing else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refused as e:
        print(f"move-week-2027: refused, nothing written: {e}", file=sys.stderr)
        sys.exit(1)
