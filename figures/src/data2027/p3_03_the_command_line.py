#!/usr/bin/env python3
"""P3 · The Command Line: every number of the brief, from the two NASA logs.

Run with the canonical environment, isolated:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p3_03_the_command_line.py

It fetches the two access logs of NASA Kennedy Space Center's web server
(July and August 1995) from the Internet Traffic Archive into a cache
OUTSIDE the repository (~/claude_sessions/data-cache/course2027/p3/, or
$COURSE2027_CACHE/p3), checks each .gz against the SHA-256 recorded on
17 Dec 2026, unpacks it in memory, and recomputes every number the P3 brief
shows (docs/superpowers/specs/2027-briefs/P3-03-the-command-line.md).

The shell programs of the slides are emulated byte for byte as GNU
coreutils, GNU grep and gawk behave under LC_ALL=C:
  cut -d' ' -f4   a line without the delimiter is passed on whole
  cut -cA-B       characters A..B, 1-based, inclusive
  sort            byte order;  sort -n: leading number, then the whole line
  uniq -c         counts runs of equal neighbouring lines
  awk             fields split at runs of spaces and tabs; $NF the last;
                  a field that is no number adds as its numeric prefix (0)
  grep -c TEXT    lines that hold TEXT; a last line with no 0A counts too

Writes (all small, deterministic, sorted keys):
  lectures/content/data2027/p3.json               name -> {value, unit, how}
  lectures/content/data2027/p3_pipe.json          PipeStages, TallyChart
  lectures/content/data2027/p3_grep.json          GrepLines (twelve lines)
  lectures/content/data2027/p3_paths.json         PathWalk (home folders, the shells' cd messages)
  lectures/content/data2027/p3_line1.json         TextBytes, sum mode
  lectures/content/data2027/p3_slips.json         the 24 slips of the room
  lectures/content/data2027/p3_script.json        ScriptRun (each variant of rebuild.sh, recorded)
  lectures/content/data2027/p3_shell.json         ShellLine (seven typed lines, run in bash)
  lectures/content/data2027/p3_requests_per_hour.csv  662 hours, the figure

Per the archive's terms ("Please do not however attempt any analysis
beyond general traffic patterns") nothing is counted or printed per host:
the lines with a colon in the host name are counted, and only the number
of distinct such hosts is kept, never a name.
"""
from __future__ import annotations

import datetime as dt
import gzip
import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import urllib.request
import zlib
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
OUT = REPO / "lectures" / "content" / "data2027"
CACHE = Path(os.environ.get("COURSE2027_CACHE",
                            Path.home() / "claude_sessions" / "data-cache" / "course2027")) / "p3"

SOURCES = {
    "jul": {
        "url": "https://ita.ee.lbl.gov/traces/NASA_access_log_Jul95.gz",
        "file": "NASA_access_log_Jul95.gz",
        "sha256": "199109ed0f273e095da6ccd5fc9dc4cd8bb58daa06d62135e62090fea9d27488",
    },
    "aug": {
        "url": "https://ita.ee.lbl.gov/traces/NASA_access_log_Aug95.gz",
        "file": "NASA_access_log_Aug95.gz",
        "sha256": "14995aed0ba4558ab832613ebea9a3ef2d87cb4297fc67f5694e0032bbb6b788",
    },
}
PAGE = "https://ita.ee.lbl.gov/html/contrib/NASA-HTTP.html"
LICENCE = ('"The traces may be freely redistributed." and "Please do not however '
           'attempt any analysis beyond general traffic patterns." (' + PAGE + ", read 17 Dec 2026)")

N: dict[str, dict] = {}


def put(name, value, unit, how, **extra):
    if name in N:
        raise SystemExit(f"duplicate number {name}")
    N[name] = {"value": value, "unit": unit, "how": how, **extra}


# ---------------------------------------------------------------- fetch
def fetch(key: str) -> bytes:
    src = SOURCES[key]
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / src["file"]
    if not path.exists():
        tmp = path.with_suffix(".part")
        req = urllib.request.Request(src["url"], headers={"User-Agent": "course-data-script/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(tmp, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
        tmp.rename(path)
    raw = path.read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    if got != src["sha256"]:
        raise SystemExit(f"{path}: SHA-256 {got}, expected {src['sha256']}")
    return raw


# ---------------------------------------------------------------- shell emulation
def cut_f(line: bytes, delim: bytes, n: int) -> bytes:
    """cut -d<delim> -f<n>: no delimiter -> the whole line; too few fields -> empty."""
    if delim not in line:
        return line
    parts = line.split(delim)
    return parts[n - 1] if len(parts) >= n else b""


def cut_c(line: bytes, a: int, b: int) -> bytes:
    return line[a - 1:b]


AWK_SPLIT = re.compile(rb"[ \t\n]+")


def awk_fields(line: bytes) -> list[bytes]:
    return [f for f in AWK_SPLIT.split(line) if f]


NUM_PREFIX = re.compile(rb"^[ \t]*([+-]?)(\d*)(\.\d*)?")


def numeric_prefix(s: bytes) -> float:
    m = NUM_PREFIX.match(s)
    digits = (m.group(2) or b"") + (m.group(3) or b"")
    if not digits.strip(b"."):
        return 0.0
    v = float(digits.decode())
    return -v if m.group(1) == b"-" else v


def sort_n(lines: list[bytes]) -> list[bytes]:
    """GNU sort -n under LC_ALL=C: numeric prefix, ties by the whole line in byte order."""
    return sorted(lines, key=lambda s: (numeric_prefix(s), s))


def tally_sorted(keys: list[bytes]) -> list[tuple[int, bytes]]:
    """sort | uniq -c"""
    c = Counter(keys)
    return [(c[k], k) for k in sorted(c)]


def runs(keys: list[bytes]) -> list[tuple[int, bytes]]:
    """uniq -c without sort: runs of equal neighbours."""
    out: list[list] = []
    for k in keys:
        if out and out[-1][1] == k:
            out[-1][0] += 1
        else:
            out.append([1, k])
    return [(n, k) for n, k in out]


def uniq_line(n: int, k: bytes) -> bytes:
    return b"%7d %s" % (n, k)  # GNU uniq -c padding


def sort_n_tally(t: list[tuple[int, bytes]]) -> list[tuple[int, bytes]]:
    return sorted(t, key=lambda r: (r[0], uniq_line(*r)))


def s(b: bytes) -> str:
    return b.decode("ascii", errors="backslashreplace")


def xxd(data: bytes) -> str:
    """xxd's default line for up to 16 bytes from offset 0."""
    hexpart = " ".join(data[i:i + 2].hex() for i in range(0, len(data), 2))
    text = "".join(chr(c) if 32 <= c < 127 else "." for c in data)
    return f"00000000: {hexpart:<39}  {text}"


def parse_time(tf: bytes) -> dt.datetime:
    return dt.datetime.strptime(s(tf).lstrip("["), "%d/%b/%Y:%H:%M:%S")


def r(x, nd):
    return round(x, nd)


# ---------------------------------------------------------------- the shells' cd messages
# Observed on 22 Dec 2026 (zsh 5.9, GNU bash 5.2.26) in interactive shells fed
# on stdin, as a typed line gives them. A non-interactive run prints another
# form ("zsh:cd:1: ...", "bash: line 1: cd: ..."), which no slide shows.
CD_SHELLS = {
    "zsh": {"label": "zsh on macOS", "argv": ["zsh", "-f", "-i"],
            "no_such_file": "cd: no such file or directory: {path}",
            "not_a_directory": "cd: not a directory: {path}", "dash": "{tilde}"},
    "gitbash": {"label": "Git Bash", "argv": ["bash", "--norc", "--noprofile", "-i"],
                "no_such_file": "bash: cd: {path}: No such file or directory",
                "not_a_directory": "bash: cd: {path}: Not a directory", "dash": "{dir}"},
}
CD_CASES = [("no_such_file", "data/row", "nasa-log"), ("not_a_directory", "README.md", "nasa-log"),
            ("no_such_file", "data/raw", "nasa-log/data/raw"), ("no_such_file", "nasa-log", "nasa-log")]


def check_cd_messages() -> dict:
    """Run the cases in each shell that is installed; a message that differs from the record stops the script."""
    ran = {}
    for name, sh in CD_SHELLS.items():
        if not shutil.which(sh["argv"][0]):
            ran[name] = False
            continue
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "nasa-log" / "data" / "raw").mkdir(parents=True)
            (root / "nasa-log" / "results").mkdir()
            (root / "nasa-log" / "README.md").write_text("")
            for kind, path, where in CD_CASES:
                out = subprocess.run(sh["argv"], input=f"cd {path}\nexit\n", cwd=root / where, text=True,
                                     capture_output=True, timeout=30, env={"PATH": os.environ.get("PATH", ""), "HOME": tmp, "TERM": "dumb"})
                want = sh[kind].format(path=path)
                got = [l for l in (out.stdout + out.stderr).splitlines() if l.endswith(want)]
                if not got:
                    raise SystemExit(f"{name}: 'cd {path}' in {where} did not print {want!r}:\n{out.stdout}{out.stderr}")
            # `cd -` goes back and prints the folder: {dir} in full, {tilde} with the home folder as ~
            real = root.resolve()
            out = subprocess.run(sh["argv"], input="cd data/raw\ncd ..\ncd -\nexit\n", cwd=real / "nasa-log", text=True,
                                 capture_output=True, timeout=30, env={"PATH": os.environ.get("PATH", ""), "HOME": str(real), "TERM": "dumb"})
            want = sh["dash"].format(dir=f"{real}/nasa-log/data/raw", tilde="~/nasa-log/data/raw")
            if not [l for l in (out.stdout + out.stderr).splitlines() if l.endswith(want)]:
                raise SystemExit(f"{name}: 'cd -' did not print {want!r}:\n{out.stdout}{out.stderr}")
        ran[name] = True
    return ran


# ---------------------------------------------------------------- the order of sort under two languages
SORT_ORDERS = {"en_US.UTF-8": ["a", "A", "b", "B"], "C": ["A", "B", "a", "b"]}


def check_sort_orders() -> list[str]:
    """Sort four letters under each locale that is installed; an order that differs from the record stops the script."""
    have = subprocess.run(["locale", "-a"], capture_output=True, text=True).stdout.lower().replace("utf-8", "utf8").split()
    ran = []
    for loc, want in SORT_ORDERS.items():
        if loc.lower().replace("utf-8", "utf8") not in have:
            continue
        got = subprocess.run(["sort"], input="b\nA\na\nB\n", capture_output=True, text=True, env={"PATH": os.environ.get("PATH", ""), "LC_ALL": loc}).stdout.split()
        if got != want:
            raise SystemExit(f"sort under {loc}: {got}, recorded {want}")
        ran.append(loc)
    return ran


# ---------------------------------------------------------------- the shell's six steps on a typed line (ShellLine)
# Each line is typed into an interactive GNU bash (Git Bash is bash and GNU coreutils) in a folder
# nasa-log/ laid out as on the slides, with the unpacked July log in data/raw/. The words before
# the shell replaces anything are split here (spaces outside quotes); the words after it, the
# program it finds and what the line prints come from bash itself, every run of this script.
SHELL_LINES = [
    "wc -l data/raw/jul95.log",
    "echo data/raw/*",
    "echo 'data/raw/*'",
    "wc -l nasa log.txt",
    'wc -l "nasa log.txt"',
    "hed -n 1 data/raw/jul95.log",
    "echo ~",
]
SHELL_HOME = "/c/Users/you"     # Git Bash writes the disk C: as /c (path_homes)
SHELL_ARGV = ["bash", "--norc", "--noprofile", "-i"]
# what bash printed and the status it kept, 31 Dec 2026 (GNU bash 5.2.26, GNU coreutils 9.5);
# a line that prints otherwise stops the script
SHELL_RECORD = {
    "wc -l data/raw/jul95.log": {"out": ["1891714 data/raw/jul95.log"], "err": [], "status": 0},
    "echo data/raw/*": {"out": ["data/raw/jul95.log data/raw/jul95.log.gz"], "err": [], "status": 0},
    "echo 'data/raw/*'": {"out": ["data/raw/*"], "err": [], "status": 0},
    "wc -l nasa log.txt": {"out": ["0 total"], "err": ["wc: nasa: No such file or directory", "wc: log.txt: No such file or directory"], "status": 1},
    'wc -l "nasa log.txt"': {"out": [], "err": ["wc: 'nasa log.txt': No such file or directory"], "status": 1},
    "hed -n 1 data/raw/jul95.log": {"out": [], "err": ["bash: hed: command not found"], "status": 127},
    "echo ~": {"out": [SHELL_HOME], "err": [], "status": 0},
}


def typed_words(line: str) -> list[str]:
    """Split at spaces outside quotes; the quotes stay (the shell takes them off later)."""
    words, cur, q = [], "", None
    for c in line:
        if q:
            cur += c
            q = None if c == q else q
        elif c in "'\"":
            cur += c
            q = c
        elif c == " ":
            if cur:
                words.append(cur)
            cur = ""
        else:
            cur += c
    if cur:
        words.append(cur)
    return words


def run_bash(cwd: Path, text: str) -> tuple[list[str], list[str]]:
    p = subprocess.run(SHELL_ARGV, input=text + "\nexit\n", cwd=cwd, text=True, capture_output=True, timeout=120,
                       env={"PATH": "/usr/bin:/bin", "HOME": SHELL_HOME, "TERM": "dumb", "PS1": "", "LC_ALL": "C"})
    noise = ("bash: cannot set terminal process group", "bash: no job control in this shell")
    typed = set(text.splitlines()) | {"exit"}           # bash with no terminal echoes each line read on stderr
    err = [l for l in p.stderr.splitlines() if l.strip() and not l.startswith(noise) and l not in typed]
    return p.stdout.splitlines(), err


def check_shell_lines(data: bytes, gz: bytes) -> list[dict]:
    if not shutil.which("bash"):
        raise SystemExit("bash not found: the ShellLine records need it")
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "nasa-log"
        (root / "data" / "raw").mkdir(parents=True)
        (root / "results").mkdir()
        (root / "README.md").write_text("")
        (root / "data" / "raw" / "jul95.log").write_bytes(data)
        (root / "data" / "raw" / "jul95.log.gz").write_bytes(gz)
        for line in SHELL_LINES:
            words = typed_words(line)
            # what each typed word becomes: bash itself prints the words `set --` received
            groups = []
            for w in words:
                o, _ = run_bash(root, f"set -- {w}; printf '<%s>\\n' \"$@\"")
                groups.append([x[1:-1] for x in o])
            first = groups[0][0]
            o, _ = run_bash(root, f"type -t {first}; type -P {first}")
            kind = o[0] if o else ""
            program = ({"kind": "file", "path": o[1]} if kind == "file" else
                       {"kind": "builtin"} if kind == "builtin" else {"kind": "none"})
            o, e = run_bash(root, f"{line}\necho \"@@ $?\"")
            status = int(o[-1].split()[1])
            rec = {"out": o[:-1], "err": e, "status": status}
            if rec != SHELL_RECORD[line]:
                raise SystemExit(f"bash on {line!r} gave {rec}, recorded {SHELL_RECORD[line]}")
            out.append({"typed": line, "words": words, "expanded": groups, "program": program,
                        "out": rec["out"], "err": rec["err"], "status": status})
    return out


# ---------------------------------------------------------------- rebuild.sh, each variant (ScriptRun)
# Run once each on 31 Dec 2026 (Linux, WSL2; GNU bash 5.2.26, curl, Perl shasum, GNU coreutils 9.5),
# from the archive's addresses, in a folder left by one good run (July's .gz in data/raw/, jul95.sha256
# beside it), with a line after each command that printed the status of the command before. The
# statuses below are that record, one per command line in order; with set -e the run ends at the
# first status that is not 0. The texts the lines print are put together from the record in main().
REBUILD_IDS = ["lc", "mkdir", "curl", "shasum", "gzip", "tally", "tail"]
REBUILD_31DEC = {
    "Jul95|no set -e|shasum": [0, 0, 0, 0, 0, 0, 0], "Jul95|no set -e|no shasum": [0, 0, 0, 0, 0, 0],
    "Jul95|set -e|shasum": [0, 0, 0, 0, 0, 0, 0], "Jul95|set -e|no shasum": [0, 0, 0, 0, 0, 0],
    "Jul96|no set -e|shasum": [0, 0, 22, 0, 0, 0, 0], "Jul96|no set -e|no shasum": [0, 0, 22, 0, 0, 0],
    "Jul96|set -e|shasum": [0, 0, 22], "Jul96|set -e|no shasum": [0, 0, 22],
    "Aug95|no set -e|shasum": [0, 0, 0, 1, 0, 0, 0], "Aug95|no set -e|no shasum": [0, 0, 0, 0, 0, 0],
    "Aug95|set -e|shasum": [0, 0, 0, 1], "Aug95|set -e|no shasum": [0, 0, 0, 0, 0, 0],
}
REBUILD_EXIT = {k: (v[-1] if "|set -e|" in k else 0) for k, v in REBUILD_31DEC.items()}


# ---------------------------------------------------------------- main
def main() -> int:
    gz = fetch("jul")
    data = gzip.decompress(gz)
    gz_a = fetch("aug")
    data_a = gzip.decompress(gz_a)

    # ---- the file
    put("jul_gz_bytes", len(gz), "bytes", "len of the .gz fetched from " + SOURCES["jul"]["url"])
    put("jul_gz_sha256", hashlib.sha256(gz).hexdigest(), "hex", "SHA-256 of the .gz")
    crc_stored = int.from_bytes(gz[-8:-4], "little")
    isize = int.from_bytes(gz[-4:], "little")
    assert crc_stored == zlib.crc32(data) and isize == len(data) % 2**32
    put("jul_gz_crc32", f"{crc_stored:08x}", "hex", "CRC-32 in the gzip trailer (gzip -lv), equal to zlib.crc32 of the unpacked bytes")
    put("jul_gz_tail8_xxd", xxd(gz[-8:]), "text", "tail -c 8 jul95.log.gz | xxd: CRC-32 then size, each lowest byte first")
    put("jul_bytes", len(data), "bytes", "wc -c of the unpacked file")
    put("jul_sha256", hashlib.sha256(data).hexdigest(), "hex", "SHA-256 of the unpacked file")
    put("jul_blocks_4096", [len(data) // 4096, len(data) % 4096], "[blocks, rest]", "divmod(bytes, 4096)")
    put("jul_bytes_sum", sum(data), "", "sum of all byte values of the unpacked file")
    put("jul_bytes_sum_mod256", sum(data) % 256, "", "that sum mod 256")

    nl = data.count(b"\n")
    lines = data.split(b"\n")
    piece = lines[-1]
    reqs = lines[:-1]                       # whole lines, each ended by 0A
    read = reqs + ([piece] if piece else [])  # what a line reader receives
    put("jul_requests", nl, "lines", "count of byte 0A (wc -l)")
    put("jul_lines_read", len(read), "lines", "lines a line reader receives (grep -c '', cut | wc -l): the 0A-ended lines and the piece")
    put("jul_piece", s(piece), "text", "bytes after the last 0A")
    put("jul_piece_bytes", len(piece), "bytes", "length of the piece")
    put("jul_tail12_xxd", xxd(data[-12:]), "text", "tail -c 12 jul95.log | xxd")
    put("jul_line1", s(reqs[0]), "text", "head -n 1")
    put("jul_line2", s(reqs[1]), "text", "line 2")
    put("jul_last_whole_line", s(reqs[-1]), "text", "tail -n 2 | head -n 1")
    put("jul_first_time", s(cut_f(reqs[0], b" ", 4)), "text", "field 4 of line 1")
    put("jul_last_time", s(cut_f(reqs[-1], b" ", 4)), "text", "field 4 of the last whole line")
    put("jul_high_byte_lines", sum(1 for l in reqs if any(c > 127 for c in l)), "lines", "lines holding a byte above 127")

    # ---- line 1 and its checksum by hand
    l1 = reqs[0] + b"\n"
    put("line1_chars", len(reqs[0]), "characters", "length of line 1 without its 0A")
    put("line1_bytes", len(l1), "bytes", "line 1 with its 0A")
    put("line1_sum", sum(l1), "", "sum of the 87 bytes, 0A included")
    put("line1_divmod256", list(divmod(sum(l1), 256)), "[whole 256s, remainder]", "divmod(sum, 256)")
    put("line1_mod256_hex", f"{sum(l1) % 256:02x}", "hex", "the remainder in hexadecimal")
    for label, new in (("6246", b"6246"), ("6254", b"6254")):
        l = l1.replace(b"6245", new)
        put(f"line1_sum_{label}", [sum(l), *divmod(sum(l), 256)], "[sum, whole 256s, remainder]", f"line 1 with 6245 -> {label}")
    tail2 = b"200 6245"
    assert reqs[0].endswith(tail2)
    put("fields_200_6245_bytes", list(tail2), "byte values", "bytes of the last two fields of line 1")
    put("fields_200_6245_hex", tail2.hex(" "), "hex", "the same in hexadecimal")
    put("fields_200_6245_sum", [sum(tail2), *divmod(sum(tail2), 256)], "[sum, whole 256s, remainder]", "sum and divmod 256")
    put("sum_404", sum(b"404"), "", "sum of the bytes of 404 (52 + 48 + 52)")
    put("bits_per_byte_values", 2**8, "values", "2^8")
    put("sha256_bits", 64 * 4, "bits", "64 hexadecimal digits x 4 bits")

    # ---- sizes of lines
    lens = [len(l) for l in reqs]
    put("bytes_per_request_mean", r(len(data) / nl, 1), "bytes", "file bytes / requests")
    put("request_len_min_max_without_0A", [min(lens), max(lens)], "bytes", "shortest and longest request, line end not counted")
    put("request_len_min_max_with_0A", [min(lens) + 1, max(lens) + 1], "bytes", "the same with the 0A")
    put("bytes_div_87", round(len(data) / 87), "lines", "file bytes / 87, rounded: lines if every line were as long as line 1")

    # ---- fields
    put("zone_minus0400_requests", sum(1 for l in reqs if cut_f(l, b" ", 5) == b"-0400]"), "lines", "requests with field 5 (space-split) = -0400]")
    put("fields23_dash_requests", sum(1 for l in reqs if l.split(b" ")[1:3] == [b"-", b"-"]), "lines", "requests with fields 2 and 3 both -")
    nfs = [len(awk_fields(l)) for l in reqs]
    put("awk_nf_min_max", [min(nfs), max(nfs)], "fields", "NF as awk splits (runs of spaces and tabs) over the requests")
    put("awk_nf_piece", len(awk_fields(piece)), "fields", "NF of the piece")
    # the two lines of the slide on awk's fields: 10 fields, and 8 (a request with no method and no version)
    for name, i in (("line1", 1), ("line1421675", 1421675)):
        f = awk_fields(reqs[i - 1])
        put(f"awk_{name}", {"n": i, "text": s(reqs[i - 1]), "fields": [s(x) for x in f], "NF": len(f), "$1": s(f[0]), "$4": s(f[3]),
                            "$NF": s(f[-1]), "$(NF-1)": s(f[-2]), "substr($4,2,14)": s(cut_c(f[3], 2, 15)),
                            "cut -d' ' -f9": s(cut_f(reqs[i - 1], b" ", 9))},
            "text", f"head -n {i} | tail -n 1 | awk '{{print ...}}'; the last entry is cut -d' ' -f9")
    put("space_fields_max", max(l.count(b" ") + 1 for l in reqs), "fields", "fields when every single space separates (cut -d' ')")
    tf = b"[13/Jul/1995:09:41:55"
    put("timefield_example", {"text": s(tf), "chars": len(tf),
                              "colon_fields": [s(x) for x in tf.split(b":")],
                              "c2_3": s(cut_c(tf, 2, 3)), "c2_15": s(cut_c(tf, 2, 15)), "c2_18": s(cut_c(tf, 2, 18)),
                              "c14_15": s(cut_c(tf, 14, 15))},
        "text", "the time field of 13 July 09:41:55, cut by colons and by characters")

    # ---- keys of every line read (cut -d' ' -f4 first)
    f4 = [cut_f(l, b" ", 4) for l in read]
    k_hour = [cut_f(x, b":", 2) for x in f4]
    k_dh = [cut_c(x, 2, 15) for x in f4]
    k_day = [cut_c(x, 2, 3) for x in f4]
    k_min = [cut_c(x, 2, 18) for x in f4]
    put("cut_f4_lines", len(f4), "lines", "cut -d' ' -f4 | wc -l")
    put("cut_f4_head2", [s(x) for x in f4[:2]], "text", "cut -d' ' -f4 | head -n 2")
    put("cut_hour_head2", [s(x) for x in k_hour[:2]], "text", "... | cut -d: -f2 | head -n 2")
    put("cut_hour_sort_tail2", [s(x) for x in sorted(k_hour)[-2:]], "text", "... | cut -d: -f2 | sort | tail -n 2")

    t_hour = tally_sorted(k_hour)
    t_dh = tally_sorted(k_dh)
    t_day = tally_sorted(k_day)
    t_min = tally_sorted(k_min)
    put("tally_hour_of_day", [[n, s(k)] for n, k in t_hour], "[count, key]", "cut -d' ' -f4 | cut -d: -f2 | sort | uniq -c")
    hod = [n for n, k in t_hour if k != piece]
    put("hour_of_day_counts_00_23", hod, "requests", "the 24 rows that are hours, 00 to 23")
    put("hour_of_day_sum", sum(hod), "requests", "sum of the 24 rows")
    put("rows_hour_of_day", len(t_hour), "rows", "rows of the tally by hour of the day")
    put("rows_day_hour", len(t_dh), "rows", "rows of cut -c2-15 | sort | uniq -c")
    put("rows_day", len(t_day), "rows", "rows of cut -c2-3 | sort | uniq -c")
    put("rows_nosort", {"hour_of_day": len(runs(k_hour)), "day_hour": len(runs(k_dh)), "day": len(runs(k_day))},
        "rows", "uniq -c without sort: runs of equal neighbours")
    put("piece_rows", {"hour_of_day": s(cut_f(cut_f(piece, b" ", 4), b":", 2)),
                       "day_hour": s(cut_c(piece, 2, 15)), "day": s(cut_c(piece, 2, 3)), "minute": s(cut_c(piece, 2, 18))},
        "text", "the key the piece becomes under each cut")
    sn = sort_n_tally(t_hour)
    put("hour_of_day_sortn_tail3", [[n, s(k)] for n, k in sn[-3:]], "[count, key]", "... | uniq -c | sort -n | tail -n 3")
    text_sorted = sorted(uniq_line(n, k) for n, k in t_hour)
    put("hour_of_day_plain_sort_last", s(text_sorted[-1]).strip(), "text",
        "uniq -c lines (GNU padding %7d) sorted as text: the last line; equals sort -n when counts are padded")
    put("hour_of_day_max", [sn[-1][0], s(sn[-1][1])], "[count, key]", "largest row of the tally by hour of the day")

    # day and hour
    dh = {k: n for n, k in t_dh if k != cut_c(piece, 2, 15)}
    snd = sort_n_tally(t_dh)
    put("day_hour_sortn_tail3", [[n, s(k)] for n, k in snd[-3:]], "[count, key]", "cut -c2-15 | sort | uniq -c | sort -n | tail -n 3")
    put("hours_with_requests", len(dh), "hours", "rows of the tally by day and hour that are hours")
    first = parse_time(f4[0]).replace(minute=0, second=0)
    last = parse_time(cut_f(reqs[-1], b" ", 4)).replace(minute=0, second=0)
    span_h = int((last - first).total_seconds() // 3600) + 1
    put("hours_in_span", span_h, "hours", "hours from 1 July 00:00 to 28 July 13:00 inclusive = 27 x 24 + 14")
    put("hours_27x24p14", 27 * 24 + 14, "hours", "arithmetic")
    counts = list(dh.values())
    put("hour_mean", r(sum(counts) / len(counts), 1), "requests per hour", "requests / hours with requests")
    put("hour_median", statistics.median(counts), "requests per hour", "median of the 662 hourly counts")
    kmin = min(dh, key=lambda k: (dh[k], k))
    put("hour_fewest", [dh[kmin], s(kmin)], "[count, key]", "smallest hourly count and its hour")
    top6 = sorted(dh.items(), key=lambda kv: (-kv[1], kv[0]))[:6]
    put("hours_top6", [[n, s(k)] for k, n in top6], "[count, key]", "six largest hours of the file")
    put("busiest_hour_over_mean", r(top6[0][1] / (sum(counts) / len(counts)), 1), "", "14 926 / mean hour")
    other = [n for k, n in dh.items()                # 09:00-10:00 on the other weekdays, Monday to Friday
             if k.endswith(b":09") and k != b"13/Jul/1995:09"
             and dt.datetime.strptime(s(k), "%d/%b/%Y:%H").weekday() < 5]
    put("hour09_other_weekdays", {"days": len(other), "min": min(other), "max": max(other), "mean": r(statistics.mean(other), 1)},
        "requests", "09:00-10:00 on the other weekdays of 1-28 July")
    put("hour09_13jul_over_other_weekdays", r(dh[b"13/Jul/1995:09"] / statistics.mean(other), 1), "", "14 926 / mean of the other weekdays")
    put("hours07_10_13jul_over_other_weekdays", {f"{h:02d}": r(dh[b"13/Jul/1995:%02d" % h] / statistics.mean(
            n for k, n in dh.items() if k.endswith(b":%02d" % h) and k != b"13/Jul/1995:%02d" % h
            and dt.datetime.strptime(s(k), "%d/%b/%Y:%H").weekday() < 5), 1) for h in range(7, 11)},
        "", "13 July / mean of the same hour on the other weekdays")
    put("grep_c_13Jul_1", sum(1 for l in read if b"13/Jul/1995:1" in l), "lines", "grep -c '13/Jul/1995:1': the hours 10 to 19")
    put("grep_c_13Jul_09", sum(1 for l in read if b"13/Jul/1995:09" in l), "lines", "grep -c '13/Jul/1995:09'")

    # days
    day_counts = {int(k): n for n, k in t_day if k.isdigit()}
    put("days_with_requests", len(day_counts), "days", "rows of the tally by day that are days")
    put("requests_per_day_1_28", [day_counts[d] for d in range(1, 29)], "requests", "tally by day, 1 to 28 July")
    put("day_max", [max(day_counts.values()), max(day_counts, key=day_counts.get)], "[count, day of July]", "busiest day")
    put("weekday_1jul_13jul", [dt.date(1995, 7, 1).strftime("%A"), dt.date(1995, 7, 13).strftime("%A")], "", "calendar")
    whole = {d: day_counts[d] for d in range(1, 28)}
    low6 = sorted(whole, key=whole.get)[:6]
    put("six_lowest_whole_days", [[d, dt.date(1995, 7, d).strftime("%a"), whole[d]] for d in sorted(low6)],
        "[day, weekday, requests]", "six smallest of the whole days 1-27 July")
    put("day_sortn_tail2", [[n, s(k)] for n, k in sort_n_tally(t_day)[-2:]], "[count, key]", "cut -c2-3 | sort | uniq -c | sort -n | tail -n 2")

    # whole-line cut -d: -f2 (the machine's variant) and the colon hosts
    k_line_colon = [cut_f(l, b":", 2) for l in read]
    t_lc = tally_sorted(k_line_colon)
    put("rows_cut_colon_whole_line", len(t_lc), "rows", "cut -d: -f2 on the whole line | sort | uniq -c")
    colon_host = [l for l in reqs if b":" in l.split(b" ", 1)[0]]
    put("colon_host_lines", len(colon_host), "lines", "requests whose host field holds a colon (no host printed)")
    put("colon_host_distinct", len({l.split(b" ", 1)[0] for l in colon_host}), "hosts", "distinct such host fields (count only)")
    lc = dict((k, n) for n, k in t_lc)
    hd = dict((k, n) for n, k in t_hour)
    lost = {s(k): hd[k] - lc.get(k, 0) for k in hd if k != piece and hd[k] != lc.get(k, 0)}
    put("cut_colon_hours_losing", lost, "lines", "hours whose count drops when the whole line is cut at colons")
    put("cut_colon_hour14", lc.get(b"14"), "lines", "hour 14 under that cut")
    # the expected machine line: awk '{print $4}' | cut -d: -f2 | sort | uniq -c | sort -nr | head -1
    k_awk4 = [cut_f((awk_fields(l) + [b""] * 4)[3], b":", 2) for l in read]
    t_awk4 = tally_sorted(k_awk4)
    top_awk4 = max(t_awk4, key=lambda r_: (r_[0], uniq_line(*r_)))
    put("machine_expected_line_output", [top_awk4[0], s(top_awk4[1])], "[count, key]",
        "awk '{print $4}' | cut -d: -f2 | sort | uniq -c | sort -nr | head -1")
    put("machine_expected_line_rows", len(t_awk4), "rows", "rows of that tally (the piece gives an empty key)")

    # UTC
    def utc_dh(k: bytes) -> bytes:
        t = dt.datetime.strptime(s(k), "%d/%b/%Y:%H") + dt.timedelta(hours=4)
        return t.strftime("%d/%b/%Y:%H").encode()
    dh_utc = {utc_dh(k): n for k, n in dh.items()}
    hod_utc = Counter()
    day_utc = Counter()
    for k, n in dh_utc.items():
        hod_utc[k[12:14]] += n
        day_utc[k[0:2]] += n
    m = max(hod_utc, key=hod_utc.get)
    put("utc_hour_of_day_max", [hod_utc[m], s(m)], "[count, key]", "tally by hour of the day after adding 4 h")
    mk = max(dh_utc, key=dh_utc.get)
    put("utc_day_hour_max", [dh_utc[mk], s(mk)], "[count, key]", "largest hour in UTC")
    put("day13_as_written_utc", [day_counts[13], day_utc[b"13"]], "requests", "requests of 13 July, as written and by UTC day")
    put("utc_day_rows", len(day_utc), "rows", "days in UTC (the piece not included)")
    put("utc_example_launch", "13:41:55", "UTC", "09:41:55 + 4 h")
    put("utc_example_2130", "13/Jul 01:30", "UTC", "12 July 21:30 + 4 h")

    # status and size (awk)
    flds = [awk_fields(l) for l in read]
    status = [f[-2] if len(f) > 1 else (f[0] if f else b"") for f in flds]   # $(NF-1); NF=1 -> $0
    last = [f[-1] if f else b"" for f in flds]
    t_status = tally_sorted(status)
    put("tally_status_sortn", [[n, s(k)] for n, k in sort_n_tally(t_status)], "[count, key]",
        "awk '{print $(NF-1)}' | sort | uniq -c | sort -n")
    dash = [i for i, x in enumerate(last) if x == b"-"]
    put("size_dash_requests", len(dash), "requests", "awk '$NF == \"-\"' | wc -l")
    put("size_dash_by_status", {s(k): n for k, n in sorted(Counter(status[i] for i in dash).items())}, "requests", "status of those requests")
    by_status = Counter(status[:len(reqs)])
    put("size_dash_of_status", {s(k): [n, by_status[k]] for k, n in sorted(Counter(status[i] for i in dash).items())}, "[no size, requests]",
        "for each status, the requests whose last field is - and all its requests")
    put("size_dash_by_status_sortn", [[n, s(k)] for n, k in sort_n_tally(tally_sorted([status[i] for i in dash]))], "[count, key]",
        "awk '$NF == \"-\" {print $(NF-1)}' | sort | uniq -c | sort -n")
    dash_page = sum(1 for i in dash if status[i] in (b"404", b"302"))
    put("size_dash_404_302", [dash_page, len(dash), r(100 * dash_page / len(dash), 1)], "[part, whole, %]", "requests with no size whose status is 404 or 302")
    zero = Counter(status[i] for i in range(len(reqs)) if last[i] == b"0")
    put("size_zero_by_status", {s(k): n for k, n in sorted(zero.items())}, "requests", "requests whose last field is 0, by status")
    put("size_dash_share", r(len(dash) / nl, 4), "", "19 726 / 1 891 714")
    put("size_dash_pct", r(100 * len(dash) / nl, 2), "%", "the same in percent")
    put("awk_not_dash_lines", sum(1 for x in last if x != b"-"), "lines", "awk '$NF != \"-\"' | wc -l (the piece included)")
    with_size = sum(1 for i, x in enumerate(last) if x != b"-" and i < len(reqs))
    put("requests_with_size", with_size, "requests", "requests whose last field is not -")
    put("awk_status_404", sum(1 for x in status if x == b"404"), "lines", "awk '$(NF-1) == 404' | wc -l")
    total = 0
    odd_last = 0
    for x in last:
        v = numeric_prefix(x)
        total += int(v)
        if not (x.isdigit() or x == b"-"):
            odd_last += 1
    put("last_field_not_digits_or_dash", odd_last, "lines", "last fields that are neither digits nor - (the piece)")
    put("bytes_sent_sum", total, "bytes", "awk '{s += $NF} END {print s}' (- and the piece add 0)")
    put("bytes_sent_mean_all", round(total / nl), "bytes", "sum / 1 891 714 requests")
    put("bytes_sent_mean_with_size", round(total / with_size), "bytes", "sum / requests with a size")
    sent = [int(last[i]) for i in range(len(reqs)) if status[i] == b"200" and last[i] != b"-"]
    put("bytes_sent_mean_200", [sum(sent), len(sent), round(sum(sent) / len(sent))], "[bytes, requests, mean]", "requests with status 200 and a size")
    put("last_field_sort_tail3", [s(x) for x in sorted(last)[-3:]], "text", "awk '{print $NF}' | sort | tail -n 3")
    srt = sort_n(last)
    put("last_field_sortn_tail1", s(srt[-1]), "text", "... | sort -n | tail -n 1")
    put("last_field_sortn_head1", s(srt[0]), "text", "... | sort -n | head -n 1")

    # grep
    def gc(pat: bytes, invert=False) -> int:
        return sum(1 for l in read if (pat in l) != invert)
    put("grep_c", {"13/Jul/1995:09": gc(b"13/Jul/1995:09"), "404": gc(b"404"), "\" 404 ": gc(b'" 404 '),
                   "-v GET": gc(b"GET", True), "31/Jul/1995": gc(b"31/Jul/1995"), "13/Jul/1995:09:49": gc(b"13/Jul/1995:09:49"),
                   "''": len(read)},
        "lines", "grep -c PATTERN (fixed text) over the lines read; grep exits 1 when the count is 0")
    meth = Counter()
    for l in read:
        if b"GET" in l:
            continue
        q = l.split(b'"')
        word = q[1].split(b" ")[0] if len(q) > 1 else None
        meth[s(word) if word in (b"HEAD", b"POST") else ("piece" if l == piece else "no method")] += 1
    put("grep_v_get_breakdown", dict(sorted(meth.items())), "lines", "lines without GET by what the request starts with")
    nometh = [l for l in reqs if not re.match(rb'^[^"]*"(GET|HEAD|POST) ', l)]
    put("no_method_requests", len(nometh), "requests", "requests whose quoted request starts with no GET, HEAD or POST")
    put("no_method_status", sorted({s(awk_fields(l)[-2]) for l in nometh}), "status", "their statuses")

    # ---- the twelve lines of GrepLines
    twelve_nums = [1, 4, 48, 51, 281, 1079, 936332, 936360, 939693, 1092621, 1421675, len(read)]
    twelve = [read[i - 1] for i in twelve_nums]
    pats = [("404", b"404", False), ('" 404 ', b'" 404 ', False), ("13/Jul/1995:09", b"13/Jul/1995:09", False), ("-v GET", b"GET", True)]
    # the command as the deck types it (slides 30, 33; -v GET as grep -c -v GET)
    GREP_CMD = {"404": "grep -c 404 data/raw/jul95.log", '" 404 ': "grep -c '\" 404 ' data/raw/jul95.log",
                "13/Jul/1995:09": "grep -c '13/Jul/1995:09' data/raw/jul95.log", "-v GET": "grep -c -v GET data/raw/jul95.log"}
    grep_json = {
        "lines": [{"n": n, "text": s(l), "status": s(status[n - 1]), "size": s(last[n - 1])} for n, l in zip(twelve_nums, twelve)],
        "presets": [{"label": lab, "pattern": s(p), "invert": inv, "command": GREP_CMD[lab],
                     "lit": [n for n, l in zip(twelve_nums, twelve) if (p in l) != inv],
                     "count_twelve": sum(1 for l in twelve if (p in l) != inv),
                     "count_file": gc(p, inv), "prints": str(gc(p, inv))} for lab, p, inv in pats],
        "source": SOURCES["jul"]["url"],
    }
    put("grep_twelve_counts", {p["label"]: p["count_twelve"] for p in grep_json["presets"]}, "lines", "matches among the twelve lines")
    dash12 = sum(1 for n in twelve_nums[:-1] if last[n - 1] == b"-")
    put("twelve_requests_dash", [dash12, len(twelve_nums) - 1, r(dash12 / (len(twelve_nums) - 1), 2)], "[part, whole, share]",
        "requests among the twelve whose size is -")

    # ---- the 24 slips
    idx = [i for i, k in enumerate(k_dh) if k in (b"13/Jul/1995:08", b"13/Jul/1995:09", b"13/Jul/1995:10")]
    assert idx == list(range(idx[0], idx[-1] + 1))
    chosen = [idx[j] for j in range(764, len(idx), 1529)]
    slips = [{"n": i + 1, "hour": s(k_hour[i]), "text": s(read[i])} for i in chosen]
    put("slip_pool", len(idx), "requests", "requests of 13 July 08:00-10:59")
    put("slips", [len(slips), [x["n"] for x in slips][:2] + [slips[-1]["n"]]], "[slips, first line numbers..., last]",
        "every 1529th of them from the 765th")
    put("slips_by_hour", dict(sorted(Counter(x["hour"] for x in slips).items())), "slips", "tally of the 24 slips")

    # ---- minutes (seminar)
    put("rows_minute", len(t_min), "rows", "cut -c2-18 | sort | uniq -c | wc -l")
    tmn = sort_n_tally(t_min)
    put("minute_sortn_tail3", [[n, s(k)] for n, k in tmn[-3:]], "[count, key]", "... | sort -n | tail -n 3")
    f0 = parse_time(f4[0]).replace(second=0)
    l0 = parse_time(cut_f(reqs[-1], b" ", 4)).replace(second=0)
    span_m = int((l0 - f0).total_seconds() // 60) + 1
    put("minutes_in_span", span_m, "minutes", "1 July 00:00 to 28 July 13:32 inclusive = 27 x 1440 + 813")
    present = len(t_min) - 1
    put("minutes_without_request", span_m - present, "minutes", "span minus minutes in the tally")

    # ---- 404 per day (seminar)
    k404 = [cut_c(cut_f(l, b" ", 4), 2, 3) for l in read if b'" 404 ' in l]
    t404 = tally_sorted(k404)
    d404 = {int(k): n for n, k in t404}
    put("rows_404_per_day", len(t404), "rows", "grep '\" 404 ' | cut -d' ' -f4 | cut -c2-3 | sort | uniq -c | wc -l")
    put("404_sortn_tail3", [[n, s(k)] for n, k in sort_n_tally(t404)[-3:]], "[count, key]", "... | sort -n | tail -n 3")
    put("404_day13_day28", [d404[13], d404[28]], "requests", "404 replies on 13 and 28 July")
    put("404_sum", sum(d404.values()), "requests", "sum of the rows")
    put("404_shares", {"06": r(d404[6] / day_counts[6], 8), "13": r(d404[13] / day_counts[13], 8), "all": r(sum(d404.values()) / nl, 8)},
        "", "404 replies / requests of the day; awk prints %.6g: 640/100960 -> " + "%.6g" % (d404[6] / day_counts[6]))

    # ---- ten lines (seminar)
    ten = b"".join(l + b"\n" for l in reqs[:10])
    put("ten_lines_bytes", len(ten), "bytes", "wc -c of the first ten lines")
    put("ten_lines_bytes_crlf", len(ten) + 10, "bytes", "the same with CRLF line ends")
    put("ten_lines_sha256", hashlib.sha256(ten).hexdigest(), "hex", "shasum -a 256 ten.log")
    put("ten_lines_status_tally", [[n, s(k)] for n, k in tally_sorted([cut_f(l, b" ", 9) for l in reqs[:10]])], "[count, key]",
        "cut -d' ' -f9 ten.log | sort | uniq -c")

    # ---- August (seminar problem)
    a_lines = data_a.split(b"\n")
    a_piece = a_lines[-1]
    a_reqs = a_lines[:-1]
    put("aug_gz_bytes", len(gz_a), "bytes", "len of the .gz fetched from " + SOURCES["aug"]["url"])
    put("aug_gz_sha256", hashlib.sha256(gz_a).hexdigest(), "hex", "SHA-256 of the .gz")
    put("aug_bytes", len(data_a), "bytes", "wc -c unpacked")
    put("aug_sha256", hashlib.sha256(data_a).hexdigest(), "hex", "SHA-256 unpacked")
    put("aug_requests", data_a.count(b"\n"), "lines", "wc -l")
    put("aug_ends_with_0a", a_piece == b"", "", "nothing after the last 0A")
    put("aug_first_last_time", [s(cut_f(a_reqs[0], b" ", 4)), s(cut_f(a_reqs[-1], b" ", 4))], "text", "field 4 of the first and last line")
    a_f4 = [cut_f(l, b" ", 4) for l in a_reqs]
    a_dh = [cut_c(x, 2, 15) for x in a_f4]
    a_day = Counter(cut_c(x, 2, 3) for x in a_f4)
    put("aug_rows_day", len(a_day), "rows", "tally by day")
    put("aug_days_missing", sorted(int(d) for d in {b"%02d" % i for i in range(1, 32)} - set(a_day)), "day of August", "days without a line")
    a_dhs = set(a_dh)
    put("aug_rows_day_hour", len(a_dhs), "rows", "tally by day and hour")
    put("aug_hours_missing", 31 * 24 - len(a_dhs), "hours", "744 - rows")
    hrs_per_day = Counter(k[:2] for k in a_dhs)
    put("aug_hours_per_day_not24", {s(d): n for d, n in sorted(hrs_per_day.items()) if n != 24}, "hours",
        "days with fewer than 24 hours with a line")
    put("aug_day_hour_sortn_tail3", [[n, s(k)] for n, k in sort_n_tally(tally_sorted(a_dh))[-3:]], "[count, key]",
        "cut -d' ' -f4 | cut -c2-15 | sort | uniq -c | sort -n | tail -n 3 on the August file")
    runs_dh = [k for _, k in runs(a_dh)]
    runs_day = runs([k[:2] for k in runs_dh])
    put("aug_uniq_pipeline_not24", {s(k): n for n, k in runs_day if n != 24}, "hours",
        "cut -c2-15 | uniq | cut -c1-2 | uniq -c, rows not 24")
    put("aug_uniq_pipeline_rows", len(runs_day), "rows", "rows of that pipeline")
    gi = next(i for i, l in enumerate(a_reqs) if b"03/Aug/1995" in l)
    put("aug_grep_n_03Aug_first", gi + 1, "line number", "grep -n '03/Aug/1995' | head -n 1")
    before, after = parse_time(a_f4[gi - 1]), parse_time(a_f4[gi])
    put("aug_gap_lines", [s(a_reqs[gi - 1]), s(a_reqs[gi])], "text", "head -n N | tail -n 2")
    gap = after - before
    hh, rem = divmod(int(gap.total_seconds()), 3600)
    put("aug_gap", [before.isoformat(), after.isoformat(), f"{hh}:{rem // 60:02d}:{rem % 60:02d}"], "[from, to, h:mm:ss]",
        "the two lines on either side of the silence")
    put("archive_total_requests", nl + data_a.count(b"\n"), "requests", "July requests + August requests")

    # ---- published, opened 17 Dec 2026
    P = "published, opened 17 Dec 2026"
    put("pub_archive_files", "Jul 01 to Jul 31, ASCII format, 20.7 MB gzip compressed, 205.2 MB uncompressed; "
        "Aug 04 to Aug 31, ASCII format, 21.8 MB gzip compressed, 167.8 MB uncompressed", "text", P, source=PAGE,
        quote="Jul 01 to Jul 31, ASCII format, 20.7 MB gzip compressed , 205.2 MB uncompressed, and Aug 04 to Aug 31, "
              "ASCII format, 21.8 MB gzip compressed , 167.8 MB uncompressed.")
    put("pub_archive_total", 3461612, "requests", P, source=PAGE, quote="In this two week period there were 3,461,612 requests.")
    put("pub_archive_measurement", "31 days; 7 days", "text", P, source=PAGE,
        quote="The first log was collected from 00:00:00 July 1, 1995 through 23:59:59 July 31, 1995, a total of 31 days. "
              "The second log was collected from 00:00:00 August 1, 1995 through 23:59:59 Agust 31, 1995, a total of 7 days.")
    put("pub_archive_timestamp", "DAY MON DD HH:MM:SS YYYY", "text", P, source=PAGE,
        quote='timestamp in the format "DAY MON DD HH:MM:SS YYYY", ... The timezone is -0400.')
    put("pub_archive_erin", "01/Aug/1995:14:52:01 - 03/Aug/1995:04:36:13", "text", P, source=PAGE,
        quote="Note that from 01/Aug/1995:14:52:01 until 03/Aug/1995:04:36:13 there are no accesses recorded, "
              "as the Web server was shut down, due to Hurricane Erin.")
    put("pub_archive_terms", LICENCE, "text", P, source=PAGE,
        quote="The traces may be freely redistributed. / Please do not however attempt any analysis beyond general traffic patterns.")
    put("pub_archive_credit", "Jim Dumoulin (KSC); Martin Arlitt and Carey Williamson (U. Saskatchewan)", "text", P, source=PAGE,
        quote="The logs was collected by Jim Dumoulin of the Kennedy Space Center, and contributed by Martin Arlitt "
              "( ... ) and Carey Williamson ( ... ) of the University of Saskatchewan.")
    put("pub_sts70_launch", "1995-07-13 09:41:55.078 EDT", "local time", P, source="https://www.nasa.gov/mission/sts-70/",
        quote="Launched: July 13, 1995 at 9:41:55.078 a.m. EDT")
    put("pub_cern_batch_quickstart", "lxplus.cern.ch; executable/output/error lines", "text", P,
        source="https://batchdocs.web.cern.ch/local/quick.html",
        quote="To most people, that means logging into lxplus.cern.ch | executable = hello_world.sh | "
              "output = output/hello.$(ClusterId).$(ProcId).out | error = error/hello.$(ClusterId).$(ProcId).err | "
              "output: where the STDOUT of the command or script should be written to. | $ condor_submit hello.sub")
    put("pub_mcilroy_memo", "11 Oct 1964", "date", P,
        source="https://thocp.callapple.org/biographies/papers/pipeline_mcIllroy.htm (transcription of the scanned page; "
               "Ritchie's copy at nokia.com/bell-labs answered 403 on 17 Dec 2026)",
        quote="We should have some ways of coupling programs like garden hose--screw in another segment when it becomes "
              "necessary to massage data in another way. ... K. D. McIlroy Oct. 11 1964")
    put("pub_pipes_editions", "pipes v3, the sign | by v4", "text", P,
        source="https://www.cs.dartmouth.edu/~doug/reader.pdf (M. D. McIlroy, A Research UNIX Reader)",
        quote="The appearance of pipes elevated standard-in-standard-out design to the status of a 'philosophy' (v3). ... "
              "Thompson proposed the appealing infix |. Thus naturalized, pipelines became describable in just four sentences in v4.")
    put("pub_pipes_year_ritchie", 1972, "year", P,
        source="https://www.read.seas.harvard.edu/~kohler/class/aosref/ritchie84evolution.pdf (D. M. Ritchie, The Evolution of the Unix Time-sharing System)",
        quote="Pipes appeared in Unix in 1972, well after the PDP-11 version of the system was in operation, "
              "at the suggestion (or perhaps insistence) of M. D. McIlroy")

    # ---- observed once on 17 Dec 2026 (not recomputed: a run, not a file)
    O = "observed on 17 Dec 2026 on this workstation (Linux, WSL2), recorded, not recomputed by this script"
    put("obs_curl_404", {"message": "curl: (22) The requested URL returned error: 404", "exit": 22}, "", O,
        command="curl -fsS -o /dev/null https://ita.ee.lbl.gov/traces/NASA_access_log_Jul96.gz; echo $?")
    put("obs_tally_seconds", {"LC_ALL=C": [0.39, 0.39], "LC_ALL=en_US.utf8": [1.10, 1.14]}, "s (two runs each)", O,
        command="cut -d' ' -f4 jul95.log | cut -c2-15 | sort | uniq -c | sort -n  (GNU coreutils 9.5, 16 cores; "
                "outputs identical under both locales)")
    put("obs_grep_implementations", {"GNU grep 3.11": 4069, "ugrep 7.8.4": 4068}, "lines", O,
        command="grep -c -v GET jul95.log under LC_ALL=C; the brief's 4069 is GNU grep's (and this script's) count")

    O22 = ("observed on 22 Dec 2026 on this workstation (Linux, WSL2; zsh 5.9, GNU bash 5.2.26), recorded; "
           "this script runs the cases again in each of the two shells it finds and stops if a message differs")
    cd_ran = check_cd_messages()
    put("obs_cd_messages", {k: {"no_such_file": v["no_such_file"], "not_a_directory": v["not_a_directory"], "dash": v["dash"]} for k, v in CD_SHELLS.items()},
        "text, {path} = the path as typed; dash = what `cd -` prints: {dir} the folder in full, {tilde} with the home folder as ~", O22,
        command="cd data/row; cd README.md (in nasa-log); cd data/raw, cd .., cd -; typed into an interactive shell fed on stdin: "
                "zsh -f -i; bash --norc --noprofile -i. Git Bash is bash; a non-interactive run (zsh -c, bash -c) "
                "prints another form, with the shell's name and a line number")
    print("cd messages run again in:", ", ".join(k for k, v in cd_ran.items() if v) or "no shell found")
    # the scripts of the slides "rebuild.sh, Line by Line", "A Script Without set -e ..." and "The Checksum Line ...":
    # each run once from the archive's address in a folder with jul95.sha256
    ok, count = "data/raw/jul95.log.gz: OK", uniq_line(*snd[-1]).decode()
    a_top = uniq_line(*sort_n_tally(tally_sorted(a_dh))[-1]).decode()
    curl22 = "curl: (22) The requested URL returned error: 404"
    put("obs_rebuild_runs", {
        "Jul95": {"prints": [ok, count], "exit": 0},
        "Jul96, no set -e": {"prints": [curl22, ok, count], "exit": 0},
        "Jul96, set -e": {"prints": [curl22], "exit": 22},
        "Aug95, set -e, no shasum line": {"prints": [a_top], "exit": 0},
        "Aug95, set -e": {"prints": ["data/raw/jul95.log.gz: FAILED", "shasum: WARNING: 1 computed checksum did NOT match"], "exit": 1}},
        "", "observed on 22 Dec 2026 on this workstation (Linux, WSL2; GNU bash 5.2.26, GNU coreutils 9.5, Perl shasum), recorded; the counts are computed here",
        command="bash rebuild.sh; echo $?  (the name of the file in the address changed as in the key)")
    # ---- ScriptRun: every variant of rebuild.sh, line by line (record of 31 Dec 2026, above)
    failed = ["data/raw/jul95.log.gz: FAILED", "shasum: WARNING: 1 computed checksum did NOT match"]
    addr = {"Jul95": {"url": SOURCES["jul"]["url"], "label": "Jul95", "what": "the July log"},
            "Jul96": {"url": SOURCES["jul"]["url"].replace("Jul95", "Jul96"), "label": "Jul96", "what": "no such file: 404"},
            "Aug95": {"url": SOURCES["aug"]["url"], "label": "Aug95", "what": "the August log"}}
    script_runs = {}
    for key, statuses in REBUILD_31DEC.items():
        a, e, c = key.split("|")
        ids = [i for i in REBUILD_IDS if c == "shasum" or i != "shasum"]
        file_after = "Aug95" if a == "Aug95" else "Jul95"          # a 404 leaves July's file in place
        steps = []
        for i, st in zip(ids, statuses):
            prints = {("curl", 22): [curl22], ("shasum", 0): [ok], ("shasum", 1): failed,
                      ("tail", 0): [count if file_after == "Jul95" else a_top]}.get((i, st), [])
            steps.append({"id": i, "status": st, "prints": prints})
        stopped = e == "set -e" and statuses[-1] != 0
        script_runs[key] = {"steps": steps, "stopped": steps[-1]["id"] if stopped else None, "exit": REBUILD_EXIT[key],
                     "file_after": file_after}
    # the five runs of 22 Dec agree with this record
    for k22, k31 in (("Jul95", "Jul95|set -e|shasum"), ("Jul96, no set -e", "Jul96|no set -e|shasum"), ("Jul96, set -e", "Jul96|set -e|shasum"),
                     ("Aug95, set -e, no shasum line", "Aug95|set -e|no shasum"), ("Aug95, set -e", "Aug95|set -e|shasum")):
        old = N["obs_rebuild_runs"]["value"][k22]
        new = script_runs[k31]
        assert old["exit"] == new["exit"] and old["prints"] == [p for s_ in new["steps"] for p in s_["prints"]], (k22, old, new)
    script_json = {
        "lines": {"shebang": "#!/usr/bin/env bash", "set_e": "set -e", "lc": "export LC_ALL=C", "mkdir": "mkdir -p data/raw results",
                  "curl": "curl -fsS -o data/raw/jul95.log.gz {url}", "shasum": "shasum -a 256 -c jul95.sha256",
                  "gzip": "gzip -dc data/raw/jul95.log.gz > data/raw/jul95.log",
                  "tally": "cut -d' ' -f4 data/raw/jul95.log | cut -c2-15 | sort | uniq -c |\n  sort -n > results/per_hour.txt",
                  "tail": "tail -n 1 results/per_hour.txt"},
        "order": ["shebang", "set_e", *REBUILD_IDS],
        "addresses": addr, "address_order": ["Jul95", "Jul96", "Aug95"],
        "kept_sha256": SOURCES["jul"]["sha256"],
        "before": "data/raw/ holds July's .gz from an earlier run; jul95.sha256 is in the top folder",
        "file_before": "Jul95",
        "runs": script_runs,
        "observed": "31 Dec 2026, each variant run once (GNU bash 5.2.26, curl, Perl shasum, GNU coreutils 9.5)",
    }
    put("obs_rebuild_variants", {k: {"statuses": v, "exit": REBUILD_EXIT[k]} for k, v in REBUILD_31DEC.items()}, "",
        "observed on 31 Dec 2026 on this workstation (Linux, WSL2; GNU bash 5.2.26, Perl shasum, GNU coreutils 9.5): "
        "each variant run once from the archive's address in a folder left by one good run; the status of each command line in order",
        command="bash rebuild.sh, with `echo \"@@ $?\" >&2` after each command line")
    put("aug_busiest_hour_line", a_top, "text", "the last line of rebuild.sh on August's log: uniq -c | sort -n | tail -n 1")

    # ---- ShellLine: the six steps on seven typed lines, from bash itself
    shell_lines = check_shell_lines(data, gz)
    shell_json = {"shell": "Git Bash", "home": SHELL_HOME, "prompt": "~/nasa-log", "lines": shell_lines,
                  "observed": "run again by this script in GNU bash 5.2.26 (bash --norc --noprofile -i), a typed line; recorded 31 Dec 2026"}
    put("shell_lines", {x["typed"]: {"words": len(x["words"]), "args": sum(len(g) for g in x["expanded"]) - 1,
                                     "program": x["program"].get("path", x["program"]["kind"]), "status": x["status"]} for x in shell_lines},
        "", "typed into bash in nasa-log/: words split at spaces outside quotes; args after ~ and * are replaced; type -t / type -P; echo $?")

    # ---- SHA-256 of line 1 and two edits: the numbers of TextBytes digest="sha256" on the swap slide
    def sha_entry(b: bytes) -> dict:
        h = hashlib.sha256(b).hexdigest()
        base = hashlib.sha256(l1).hexdigest()
        return {"sha256": h, "sum": sum(b), "mod256": sum(b) % 256,
                "digits_changed": sum(x != y for x, y in zip(h, base)),
                "bits_changed": bin(int(h, 16) ^ int(base, 16)).count("1")}
    sha_json = {"text": s(reqs[0]), "line_end": "0a", "bytes": len(l1),
                "command": "head -n 1 data/raw/jul95.log | shasum -a 256",
                **sha_entry(l1),
                "presets": [{"label": f"6245 → {x}", "from": "6245", "to": x, **sha_entry(l1.replace(b"6245", x.encode()))}
                            for x in ("6246", "6254")],
                "file": {"sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}}
    put("line1_sha256", sha_json["sha256"], "hex", "head -n 1 data/raw/jul95.log | shasum -a 256 (87 bytes, 0A included)")
    for p in sha_json["presets"]:
        put(f"line1_sha256_{p['to']}", {k: p[k] for k in ("sha256", "mod256", "digits_changed", "bits_changed")}, "",
            f"line 1 with 6245 -> {p['to']}: SHA-256, sum mod 256, hex digits and bits that differ from line 1's")

    sorts = check_sort_orders()
    put("obs_sort_four_letters", {"numbers": {c: ord(c) for c in "ABab"}, **SORT_ORDERS}, "", "observed on 22 Dec 2026 with GNU sort 9.5 on Linux; this script runs it again "
        "for each locale installed and stops if an order differs. macOS and Git Bash: to record",
        command=r"printf 'b\nA\na\nB\n' | sort")
    print("sort orders run again under:", ", ".join(sorts) or "no locale found")
    put("path_homes", {"zsh": "/Users/you", "gitbash": "/c/Users/you"}, "path",
        "the home folder the slides write: macOS; Git Bash, where the disk C: is /c")

    # ---------------------------------------------------------------- derived files
    OUT.mkdir(parents=True, exist_ok=True)

    def stage_rows(key, keys_cut, sort_on):
        """Lines in/out of each stage for one key and sort state."""
        cut2 = keys_cut
        stages = [("jul95.log", None, read), ("cut -d' ' -f4", read, f4)]
        stages.append((KEYCMD[key], f4, cut2))
        prev = cut2
        if sort_on:
            srt_ = sorted(cut2)
            stages.append(("sort", cut2, srt_))
            prev = srt_
        t = tally_sorted(cut2) if sort_on else runs(cut2)
        tl = [uniq_line(n, k) for n, k in t]
        stages.append(("uniq -c", prev, tl))
        sn_ = [uniq_line(n, k) for n, k in sort_n_tally(t)]
        stages.append(("sort -n", tl, sn_))
        stages.append(("tail -n 1", sn_, sn_[-1:]))
        out = []
        for name, i, o in stages:
            out.append({"stage": name, "lines_in": None if i is None else len(i), "lines_out": len(o),
                        "first_in": None if i is None else [s(x) for x in i[:8]], "first_out": [s(x) for x in o[:8]]})
        return out, t

    KEYCMD = {"hour_of_day": "cut -d: -f2", "day_hour": "cut -c2-15", "day": "cut -c2-3"}
    KEYS = {"hour_of_day": k_hour, "day_hour": k_dh, "day": k_day}
    pipe = {"file": {"requests": nl, "piece": s(piece), "piece_bytes": len(piece), "lines_read": len(read)},
            "note": "uniq -c lines carry GNU's padding (%7d); macOS pads differently (at build)", "keys": {}}
    PIECE_KEY = {"hour_of_day": cut_f(cut_f(piece, b" ", 4), b":", 2), "day_hour": cut_c(piece, 2, 15), "day": cut_c(piece, 2, 3)}
    for key in KEYS:
        entry = {"command": KEYCMD[key], "piece_key": s(PIECE_KEY[key])}
        for sort_on in (True, False):
            st, t = stage_rows(key, KEYS[key], sort_on)
            entry["with_sort" if sort_on else "without_sort"] = {
                "stages": st, "rows": len(t), "tally": [[n, s(k)] for n, k in t],
                "last_after_sort_n": [sort_n_tally(t)[-1][0], s(sort_n_tally(t)[-1][1])]}
        pipe["keys"][key] = entry
    # UTC: computed by a program, not by a stage
    utc_t = {"hour_of_day": sorted(hod_utc.items()), "day_hour": sorted(dh_utc.items(),
             key=lambda kv: dt.datetime.strptime(s(kv[0]), "%d/%b/%Y:%H")), "day": sorted(day_utc.items())}
    pipe["utc"] = {"caption": "+4 h adds 4 hours to each time; the broken last line has no time and is dropped",
                   **{k: {"rows": len(v), "tally": [[n, s(kk)] for kk, n in v],
                          "largest": [max(n for _, n in v), s(max(v, key=lambda kv: kv[1])[0])]} for k, v in utc_t.items()}}

    # The same pipeline on UTC times. The shift is a program between the first cut and the key's cut:
    # it adds 4 h to each time field and passes on no line without a time (the piece).
    shift = {k: utc_dh(k) for k in dh}
    f4_utc = [b"[" + shift[x[1:15]] + x[15:] for x in f4 if x[1:15] in shift]
    assert len(f4_utc) == nl
    KEYS_UTC = {"hour_of_day": [cut_f(x, b":", 2) for x in f4_utc], "day_hour": [cut_c(x, 2, 15) for x in f4_utc],
                "day": [cut_c(x, 2, 3) for x in f4_utc]}
    for key, ku in KEYS_UTC.items():
        t = tally_sorted(ku)
        assert [[n, s(k)] for n, k in t] == sorted(pipe["utc"][key]["tally"], key=lambda r_: r_[1]), key
        tl = [uniq_line(n, k) for n, k in t]
        sn_ = [uniq_line(n, k) for n, k in sort_n_tally(t)]
        assert [sort_n_tally(t)[-1][0], s(sort_n_tally(t)[-1][1])] == pipe["utc"][key]["largest"], key
        srt_ = sorted(ku)
        st = [("jul95.log", None, read), ("cut -d' ' -f4", read, f4), ("+4 h", f4, f4_utc), (KEYCMD[key], f4_utc, ku),
              ("sort", ku, srt_), ("uniq -c", srt_, tl), ("sort -n", tl, sn_), ("tail -n 1", sn_, sn_[-1:])]
        pipe["utc"][key]["stages"] = [
            {"stage": name, "lines_in": None if i is None else len(i), "lines_out": len(o),
             "first_in": None if i is None else [s(x) for x in i[:8]], "first_out": [s(x) for x in o[:8]],
             **({"program": True} if name == "+4 h" else {})} for name, i, o in st]
        pipe["utc"][key]["last_after_sort_n"] = [sort_n_tally(t)[-1][0], s(sort_n_tally(t)[-1][1])]

    # TallyChart: the days of the file with their weekday, the lift-off, the end of the file
    pipe["days"] = [{"day": d, "weekday": dt.date(1995, 7, d).strftime("%A"), "weekend": dt.date(1995, 7, d).weekday() >= 5,
                     "requests": day_counts[d]} for d in range(1, 29)]
    lift = dt.datetime.strptime(N["pub_sts70_launch"]["value"].rsplit(" ", 1)[0], "%Y-%m-%d %H:%M:%S.%f")
    pipe["launch"] = {"key": lift.strftime("%d/%b/%Y:%H"), "time": lift.strftime("%H:%M:%S"), "what": "lift-off",
                      "source": N["pub_sts70_launch"]["source"]}
    assert pipe["launch"]["key"] in {s(k) for k in dh}
    end = parse_time(cut_f(reqs[-1], b" ", 4))
    pipe["file"]["last_time"] = {"key": end.strftime("%d/%b/%Y:%H"), "day": end.day, "time": end.strftime("%H:%M")}
    pipe["file"]["first_key"] = s(k_dh[0])
    # the hours of the tally are every hour from the first to the last: row i is hour i of the file
    hours_sorted = sorted(dh, key=lambda k: dt.datetime.strptime(s(k), "%d/%b/%Y:%H"))
    assert [dt.datetime.strptime(s(k), "%d/%b/%Y:%H") for k in hours_sorted] == [first + dt.timedelta(hours=i) for i in range(len(dh))]
    assert [k for _, k in t_dh if k in dh] == hours_sorted

    paths = {"home": N["path_homes"]["value"],
             "order": list(CD_SHELLS),
             "shells": {k: {"label": v["label"], "no_such_file": v["no_such_file"], "not_a_directory": v["not_a_directory"], "dash": v["dash"]}
                        for k, v in CD_SHELLS.items()},
             "observed": "22 Dec 2026: zsh 5.9 (zsh -f -i) and GNU bash 5.2.26 (bash --norc --noprofile -i), a typed line"}

    line1 = {"text": s(reqs[0]), "line_end": "0a", "bytes": list(l1), "hex": [f"{b:02x}" for b in l1],
             "sum": sum(l1), "whole_256s": sum(l1) // 256, "mod256": sum(l1) % 256,
             "readout_label": "sum of the bytes mod 256",
             "presets": [{"label": f"6245 → {x}", "from": "6245", "to": x,
                          "sum": sum(l1.replace(b"6245", x.encode())),
                          "whole_256s": sum(l1.replace(b"6245", x.encode())) // 256,
                          "mod256": sum(l1.replace(b"6245", x.encode())) % 256} for x in ("6246", "6254")]}

    slips_json = {"pool": "requests of 13 July 1995 08:00-10:59", "pool_size": len(idx), "step": 1529, "first": 765,
                  "slips": slips, "by_hour": dict(sorted(Counter(x["hour"] for x in slips).items())),
                  "source": SOURCES["jul"]["url"]}

    rows = ["key,start_local,requests"]
    for k in sorted(dh, key=lambda k: dt.datetime.strptime(s(k), "%d/%b/%Y:%H")):
        t0 = dt.datetime.strptime(s(k), "%d/%b/%Y:%H")
        rows.append(f"{s(k)},{t0.isoformat()},{dh[k]}")

    def dump(name, obj, compact=False):
        p = OUT / name
        txt = json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=None if compact else 1,
                         separators=(",", ":") if compact else None) + "\n"
        p.write_text(txt, encoding="utf-8")
        size = p.stat().st_size
        if size >= 200_000:
            raise SystemExit(f"{p} is {size} bytes, over 200 kB")
        return size

    numbers = {"_about": {"week": "P3 · The Command Line", "script": "figures/src/data2027/p3_03_the_command_line.py",
                          "data": {k: {**v, "licence": LICENCE} for k, v in SOURCES.items()}},
               **N}
    sizes = {"p3.json": dump("p3.json", numbers), "p3_pipe.json": dump("p3_pipe.json", pipe, compact=True),
             "p3_grep.json": dump("p3_grep.json", grep_json), "p3_line1.json": dump("p3_line1.json", line1),
             "p3_slips.json": dump("p3_slips.json", slips_json), "p3_paths.json": dump("p3_paths.json", paths),
             "p3_script.json": dump("p3_script.json", script_json), "p3_shell.json": dump("p3_shell.json", shell_json)}
    (OUT / "p3_requests_per_hour.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    sizes["p3_requests_per_hour.csv"] = (OUT / "p3_requests_per_hour.csv").stat().st_size

    for k, v in N.items():
        val = v["value"]
        txt = json.dumps(val, ensure_ascii=False)
        print(f"{k:34s} {txt[:110]}")
    for k, v in sizes.items():
        print(f"wrote {k}: {v} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
