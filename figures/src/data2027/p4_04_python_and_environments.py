"""Numbers of week P4, "Python and Environments" (04-python-and-environments).

Run with the canonical environment, isolated:

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p4_04_python_and_environments.py

What it does, in order:

1. Fetches the three data files into the cache outside the repository,
   ~/claude_sessions/data-cache/course2027/p4/, if they are not there yet,
   and checks each against the SHA-256 recorded below. A mismatch stops the
   script: NOAA adds a row a month, so a new file is a deliberate re-record
   (fetch it, put its hash here, rerun, read "Disagrees with the brief").
2. Computes every number the brief's slides, demos, machine check and
   seminar show from those files, in plain Python.
3. Runs the code of the slides for real, in a child process of this same
   Python (`sys.executable -I`): the exit folder of section 2.1 (`co2.py`,
   `rise.py`, `sdev_mean.py`) in a temporary folder, the magic-move steps,
   the error messages and the two tracebacks, and pandas for the machine
   check's expected failure 2. Folder paths in a traceback are cut to `…`.
4. Adds the published numbers (row limits, the PHE count, the gene-name and
   Reinhart-Rogoff figures, the quote, the citations, the CMS records), each
   with the address opened on CHECKED_ON and the line quoted from it.
5. Writes lectures/content/data2027/p4.json (name -> value, unit, how,
   source, status, quote, brief, agrees), the demo table
   lectures/content/data2027/p4_co2.json, the two tracebacks of the demo
   TracebackSteps with the files they name,
   lectures/content/data2027/p4_tracebacks.json, and
   docs/research/2027/P4-numbers.md.

The slide numbers in `how` are the brief's (P4, 17 December 2026); the deck
has gained slides since.

Deterministic: no clock is read; two runs on the same cache write
byte-identical files.
"""

from __future__ import annotations

import ast
import csv
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[3]
CACHE = Path(os.environ.get("P4_CACHE", Path.home() / "claude_sessions/data-cache/course2027/p4/2026-12-21"))
OUT_DIR = ROOT_DIR / "lectures/content/data2027"
JSON_OUT = OUT_DIR / "p4.json"
TABLE_OUT = OUT_DIR / "p4_co2.json"
TRACEBACKS_OUT = OUT_DIR / "p4_tracebacks.json"
SEMINAR_PAGE = ROOT_DIR / "lectures/workbook/docs/seminars/seminar_04.md"
MD_OUT = ROOT_DIR / "docs/research/2027/P4-numbers.md"
CHECKED_ON = "2026-12-21"
UA = "course-data-script/1.0 (Python urllib)"

# name: (address, file in CACHE, SHA-256 recorded on CHECKED_ON, bytes, licence/terms)
SOURCES = {
    "co2_mm_mlo": (
        "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv",
        "co2_mm_mlo.csv",
        "6b9fb4b215dfc1b83c5248c37c2b6b2d87728600bbd920aaee7bc67b144a52a6",
        38894,
        "File header: \"These data are made freely available to the public and the "
        "scientific community ... To ensure that GML receives fair credit for their work "
        "please include relevant citation text in publications.\" Citation asked on "
        "gml.noaa.gov/ccgg/trends/data.html: \"Dr. Xin Lan, NOAA/GML (gml.noaa.gov/ccgg/trends/) "
        "and Dr. Ralph Keeling, Scripps Institution of Oceanography (scrippsco2.ucsd.edu/).\"",
    ),
    "n_12_extent": (
        "https://noaadata.apps.nsidc.org/NOAA/G02135/north/monthly/data/N_12_extent_v4.0.csv",
        "N_12_extent_v4.0.csv",
        "4bda9d85fd7212bb847dea3a19a5e6a28aa65bb6e38db6a586a88251049ffc94",
        2352,
        "NSIDC Sea Ice Index, Version 4 (G02135, DOI 10.7265/a98x-0f50); nsidc.org/data/g02135/versions/4: "
        "\"As a condition of using these data, you must cite the use of this data set.\" "
        "Citation: Fetterer, F., Knowles, K., Meier, W. N., Savoie, M., Windnagel, A. K. & Stafford, T. (2025). "
        "Sea Ice Index. (G02135, Version 4). [Data Set]. Boulder, Colorado USA. National Snow and Ice Data Center. "
        "https://doi.org/10.7265/a98x-0f50. No named licence on the page.",
    ),
    "ch4_mm_gl": (
        "https://gml.noaa.gov/webdata/ccgg/trends/ch4/ch4_mm_gl.csv",
        "ch4_mm_gl.csv",
        "d3c7dd3557720cc08d069b6ee10e223b955a86c741e4cead06bf301d3d775e2c",
        24097,
        "Same NOAA GML header as the CO2 file (\"made freely available to the public and the "
        "scientific community\"; citation asked).",
    ),
}

NUMBERS: dict[str, dict] = {}


def put(name, value, unit, how, *, source="co2_mm_mlo", status="computed", quote=None, brief=None,
        agrees=None):
    """Record one number. `brief` is the brief's value in the same form; `agrees`
    defaults to value == brief when a brief value is given."""
    if name in NUMBERS:
        raise SystemExit(f"duplicate number {name}")
    e = {"value": value, "unit": unit, "how": how,
         "source": SOURCES[source][0] if source in SOURCES else source, "status": status}
    if quote is not None:
        e["quote"] = quote
    if brief is not None:
        e["brief"] = brief
        e["agrees"] = (value == brief) if agrees is None else agrees
    NUMBERS[name] = e


def r2(x):
    return round(x, 2)


# ------------------------------------------------------------------ fetch
def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fetch_all() -> dict[str, Path]:
    CACHE.mkdir(parents=True, exist_ok=True)
    paths = {}
    for name, (url, fname, want, nbytes, _lic) in SOURCES.items():
        p = CACHE / fname
        if not p.exists():
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as resp:
                p.write_bytes(resp.read())
        got = sha256(p)
        if got != want:
            raise SystemExit(f"{p}: SHA-256 {got} is not the recorded {want}; the file changed "
                             f"upstream. Re-record deliberately.")
        if p.stat().st_size != nbytes:
            raise SystemExit(f"{p}: {p.stat().st_size} bytes, recorded {nbytes}")
        paths[name] = p
    return paths


# ------------------------------------------------------------------ child Python
def run_py(code: str, cwd: str | None = None, args: tuple = (), flags: tuple = ("-I",)) -> tuple[str, str, int]:
    proc = subprocess.run([sys.executable, *flags, "-c", code, *args], cwd=cwd,
                          capture_output=True, text=True, env={"PYTHONHASHSEED": "0", "LC_ALL": "C.UTF-8"})
    return proc.stdout, proc.stderr, proc.returncode


def run_file(script: str, cwd: str) -> tuple[str, str, int]:
    proc = subprocess.run([sys.executable, script], cwd=cwd, capture_output=True, text=True,
                          env={"PYTHONHASHSEED": "0", "LC_ALL": "C.UTF-8"})
    return proc.stdout, proc.stderr, proc.returncode


def last_line(text: str) -> str:
    return text.strip().splitlines()[-1]


def stdout_of(code: str) -> str:
    out, err, rc = run_py(code)
    if rc != 0:
        raise SystemExit(f"snippet failed:\n{code}\n{err}")
    return out.rstrip("\n")


def error_of(code: str) -> str:
    out, err, rc = run_py(code)
    if rc == 0:
        raise SystemExit(f"snippet was expected to fail:\n{code}")
    return last_line(err)


# ------------------------------------------------------------------ the exit folder (brief 2.1)
CO2_PY = '''# co2.py: read NOAA's monthly CO2 file

def read_rows(path):
    rows = []
    for line in open(path):
        if line.startswith("#"):
            continue
        if line.startswith("year"):
            continue
        parts = line.split(",")
        rows.append([int(parts[0]), float(parts[3]), float(parts[6])])
    return rows


def yearly_mean(rows, year):
    total = 0.0
    count = 0
    for row in rows:
        if row[0] == year:
            total = total + row[1]
            count = count + 1
    return total / count
'''

RISE_PY = '''import co2

rows = co2.read_rows("co2_mm_mlo.csv")
first = co2.yearly_mean(rows, 1969) - co2.yearly_mean(rows, 1959)
last = co2.yearly_mean(rows, 2025) - co2.yearly_mean(rows, 2015)
print(len(rows), round(first, 2), round(last, 2))
'''

SDEV_MEAN_PY = '''import co2

rows = co2.read_rows("co2_mm_mlo.csv")
total = 0.0
count = 0
for row in rows:
    if row[2] < 0:
        continue
    total = total + row[2]
    count = count + 1
print(count, round(total / count, 2))
'''

SDEV_MEAN_NO_IF_PY = SDEV_MEAN_PY.replace("    if row[2] < 0:\n        continue\n", "")

CYCLE_PY = '''import co2

rows = co2.read_rows("co2_mm_mlo.csv")
for year in [1959, 2025]:
    values = []
    for row in rows:
        if row[0] == year:
            values.append(row[1])
    print(year, round(max(values) - min(values), 2))
'''

COUNT_LINES_PY = '''lines = 0
comments = 0
rows = 0
for line in open("co2_mm_mlo.csv"):
    lines = lines + 1
    if line.startswith("#"):
        comments = comments + 1
        continue
    if line.startswith("year"):
        continue
    rows = rows + 1
print(lines, comments, rows)
'''

SDEV_DICTREADER_PY = '''import csv

lines = []
for line in open("co2_mm_mlo.csv"):
    if not line.startswith("#"):
        lines.append(line)
values = []
for row in csv.DictReader(lines):
    values.append(float(row["sdev"]))
print(len(values), round(sum(values) / len(values), 2))
kept = []
for value in values:
    if value < 0:
        continue
    kept.append(value)
print(len(kept), round(sum(kept) / len(kept), 2))
'''


def exit_folder(co2_path: Path):
    res = {}
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        (d / "co2_mm_mlo.csv").write_bytes(co2_path.read_bytes())
        (d / "co2.py").write_text(CO2_PY)
        for fname, code in [("rise.py", RISE_PY), ("sdev_mean.py", SDEV_MEAN_PY),
                            ("sdev_mean_no_if.py", SDEV_MEAN_NO_IF_PY), ("cycle.py", CYCLE_PY),
                            ("count_lines.py", COUNT_LINES_PY),
                            ("sdev_dictreader.py", SDEV_DICTREADER_PY)]:
            (d / fname).write_text(code)
            out, err, rc = run_file(fname, td)
            if rc != 0:
                raise SystemExit(f"{fname} failed: {err}")
            res[fname] = out.rstrip("\n")
        # traceback case 1: the header test taken out of co2.py
        broken = CO2_PY.replace('        if line.startswith("year"):\n            continue\n', "")
        assert broken != CO2_PY
        (d / "co2.py").write_text(broken)
        out, err, rc = run_file("rise.py", td)
        assert rc != 0
        tb = err.replace(str(d.resolve()), "…").replace(str(d), "…").rstrip("\n")
        res["traceback_case1"] = tb
        res["co2_py_broken"] = broken
        res["co2_py_append_line_broken"] = broken.splitlines().index(
            '        rows.append([int(parts[0]), float(parts[3]), float(parts[6])])') + 1
        # a year the file does not have
        (d / "co2.py").write_text(CO2_PY)
        (d / "missing_year.py").write_text('import co2\nrows = co2.read_rows("co2_mm_mlo.csv")\n'
                                           'print(co2.yearly_mean(rows, 1950))\n')
        out, err, rc = run_file("missing_year.py", td)
        res["missing_year_error"] = last_line(err)
        # the slide 25-28 steps on the real file
        steps = {
            "s25": 'count = 0\nfor line in open("co2_mm_mlo.csv"):\n    count = count + 1\nprint(count)\n',
            "s25_first_line": 'for line in open("co2_mm_mlo.csv"):\n    print(line)\n    break\n',
            "s26_1": 'count = 0\nfor line in open("co2_mm_mlo.csv"):\n    if line.startswith("#"):\n'
                     '        continue\n    count = count + 1\nprint(count)\n',
            "s26_2": 'count = 0\nfor line in open("co2_mm_mlo.csv"):\n    if line.startswith("#"):\n'
                     '        continue\n    parts = line.split(",")\n    year = int(parts[0])\n'
                     '    count = count + 1\nprint(count)\n',
            "s26_3": 'count = 0\nfor line in open("co2_mm_mlo.csv"):\n    if line.startswith("#"):\n'
                     '        continue\n    if line.startswith("year"):\n        continue\n'
                     '    parts = line.split(",")\n    year = int(parts[0])\n    count = count + 1\nprint(count)\n',
            "s28": 'rows = []\nfor line in open("co2_mm_mlo.csv"):\n    if line.startswith("#"):\n'
                   '        continue\n    if line.startswith("year"):\n        continue\n'
                   '    parts = line.split(",")\n'
                   '    rows.append([int(parts[0]), float(parts[3]), float(parts[6])])\n'
                   'print(len(rows), rows[0], rows[len(rows) - 1])\n',
            "s33_raw": CO2_PY + '\nrows = read_rows("co2_mm_mlo.csv")\n'
                       'print((yearly_mean(rows, 1969) - yearly_mean(rows, 1959)) / 10)\n'
                       'print((yearly_mean(rows, 2025) - yearly_mean(rows, 2015)) / 10)\n',
        }
        for k, code in steps.items():
            (d / f"{k}.py").write_text(code)
            out, err, rc = run_file(f"{k}.py", td)
            res[k] = out.rstrip("\n") if rc == 0 else "ERROR " + last_line(err)
        # the machine check's failure 2: pandas without comment="#"
        out, err, rc = run_py('import pandas as pd\npd.read_csv("co2_mm_mlo.csv")\n', cwd=td)
        res["pandas_error"] = last_line(err) if rc else "no error"
        res["pandas_version"] = stdout_of("import pandas; print(pandas.__version__)")
    return res


# ------------------------------------------------------------------ CO2
def read_co2(path: Path):
    raw = path.read_bytes()
    text = raw.decode("ascii")
    lines = text.split("\n")
    if lines[-1] == "":
        lines = lines[:-1]
    hash_lines = [i + 1 for i, l in enumerate(lines) if l.startswith("#")]
    header_no = next(i + 1 for i, l in enumerate(lines) if l.startswith("year"))
    rows = []
    for i, l in enumerate(lines):
        if l.startswith("#") or l.startswith("year"):
            continue
        p = l.split(",")
        rows.append({"line": i + 1, "year": int(p[0]), "month": int(p[1]), "dec": float(p[2]),
                     "average": float(p[3]), "deseason": float(p[4]), "ndays": int(p[5]),
                     "sdev": float(p[6]), "unc": float(p[7]), "verbatim": l,
                     "sdev_s": p[6], "unc_s": p[7]})
    return raw, lines, hash_lines, header_no, rows


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def ym(r):
    return f"{MONTHS[r['month'] - 1]} {r['year']}"


def loop_mean(values):
    total = 0.0
    count = 0
    for v in values:
        total = total + v
        count = count + 1
    return total, count


def co2_numbers(path: Path):
    raw, lines, hash_lines, header_no, rows = read_co2(path)
    n = len(rows)
    put("co2.bytes", len(raw), "bytes", "size of the cached file", brief=38821)
    put("co2.crlf", b"\r" in raw, "bool", "whether the file holds a CR byte (False = LF line ends)", brief=False)
    put("co2.lines", len(lines), "lines", "lines of the file", brief=865)
    put("co2.hash_lines", len(hash_lines), "lines", "lines starting with #", brief=40)
    put("co2.hash_lines_contiguous", hash_lines == list(range(1, len(hash_lines) + 1)), "bool", "the # lines are the first lines of the file")
    put("co2.header_line", header_no, "line number", "line that starts with 'year'", brief=41)
    put("co2.header", lines[header_no - 1], "text", "the header line verbatim",
        brief="year,month,decimal date,average,deseasonalized,ndays,sdev,unc")
    put("co2.rows", n, "rows", "data lines (not # and not the header)", brief=824)
    put("co2.lines_sum", f"{len(hash_lines)} + 1 + {n} = {len(hash_lines) + 1 + n}", "text", "# lines + header + rows",
        brief="40 + 1 + 824 = 865")
    fc = next(l for l in lines if l.startswith("# File Creation:"))
    put("co2.file_creation", fc[2:], "text", "the header's creation line", brief="File Creation: Thu Nov 19 14:14:34 2026")
    first, last = rows[0], rows[-1]
    put("co2.first_row_verbatim", first["verbatim"], "text", "first data line verbatim",
        brief="1958,3,1958.2027,315.71,314.44,-1,-9.99,-0.99")
    put("co2.first_row", f"{ym(first)}, {first['average']:.2f} ppm, line {first['line']}", "text",
        "first data row", brief="March 1958, 315.71 ppm, line 42")
    put("co2.last_row", f"{ym(last)}, {last['average']:.2f} ppm", "text", "last data row", brief="October 2026, 426.69 ppm")
    put("co2.last_row_sdev", last["sdev"], "ppm", "sdev of the last row", brief=0.35)
    lo = min(rows, key=lambda r: r["average"])
    hi = max(rows, key=lambda r: r["average"])
    put("co2.lowest_month", f"{lo['average']:.2f} ppm ({ym(lo)})", "text", "min of average", brief="312.42 ppm (October 1958)")
    put("co2.highest_month", f"{hi['average']:.2f} ppm ({ym(hi)})", "text", "max of average", brief="432.34 ppm (May 2026)")
    # marks
    sdev_m = [r for r in rows if r["sdev"] < 0]
    nd_m = [r for r in rows if r["ndays"] < 0]
    unc_m = [r for r in rows if r["unc"] < 0]
    av_m = [r for r in rows if r["average"] < 0]
    put("co2.marks.sdev", len(sdev_m), "rows", "rows with sdev < 0 (all are -9.99)", brief=196)
    put("co2.marks.sdev_values", sorted({r["sdev_s"] for r in sdev_m}), "text", "distinct negative sdev strings", brief=["-9.99"])
    put("co2.marks.ndays", len(nd_m), "rows", "rows with ndays < 0 (all are -1)", brief=195)
    put("co2.marks.ndays_values", sorted({r["ndays"] for r in nd_m}), "days", "distinct negative ndays", brief=[-1])
    put("co2.marks.unc", len(unc_m), "rows", "rows with unc < 0 (all are -0.99)", brief=194)
    put("co2.marks.unc_values", sorted({r["unc_s"] for r in unc_m}), "text", "distinct negative unc strings", brief=["-0.99"])
    put("co2.marks.average", len(av_m), "rows", "rows with average < 0", brief=0)
    sio = [r for r in rows if (r["year"], r["month"]) <= (1974, 4)]
    put("co2.rows_sio", len(sio), "rows", "rows March 1958 to April 1974 (Scripps)")
    put("co2.marks.sdev_sio_all", all(r["sdev"] < 0 for r in sio), "bool", "every Scripps row has sdev < 0")
    noaa_sdev = [ym(r) for r in sdev_m if (r["year"], r["month"]) > (1974, 4)]
    put("co2.marks.sdev_noaa_months", noaa_sdev, "months", "rows after April 1974 with sdev < 0",
        brief=["December 1975", "April 1984"])
    put("co2.marks.noaa_unc", [f"{ym(r)}: unc {r['unc_s']}, ndays {r['ndays']}" for r in sdev_m
                               if (r["year"], r["month"]) > (1974, 4)], "text",
        "unc and ndays of the two NOAA interpolated months", brief=None)
    put("co2.marks.sdev_not_ndays", [ym(r) for r in sdev_m if r["ndays"] >= 0], "months",
        "rows with sdev < 0 but ndays not -1")
    put("co2.marks.sdev_not_unc", [ym(r) for r in sdev_m if r["unc"] >= 0], "months",
        "rows with sdev < 0 but unc not negative")
    put("co2.sdev_zero_rows", sum(1 for r in rows if r["sdev"] == 0), "rows",
        "rows with sdev exactly 0 (an AVERAGEIF \">0\" would drop them, the script keeps them)")
    k = next(i for i, l in enumerate(lines) if l.startswith("# Missing months"))
    put("co2.header_mark_rule_lines", [k + 1, k + 3], "line numbers", "first and last line of the header's rule for the marks",
        brief=[32, 34])
    put("co2.header_lines_32_34", lines[k:k + 3], "text", "the header's rule for the marks, verbatim", brief=[
        "# Missing months have been interpolated, for NOAA data indicated by negative stdev",
        "# and uncertainty. We have no information for SIO data about Ndays, stdv, unc",
        "# so that they are also indicated by negative numbers"])
    k = next(i for i, l in enumerate(lines) if l.startswith("# NOTE: Due to the eruption"))
    put("co2.header_maunakea", lines[k:k + 4], "text", f"lines {k + 1}-{k + 4} verbatim (the eruption note)")
    k = next(i for i, l in enumerate(lines) if l.startswith("# Data from March 1958"))
    put("co2.header_keeling", lines[k:k + 3], "text", f"lines {k + 1}-{k + 3} verbatim (who made the data before May 1974)")
    k = next(i for i, l in enumerate(lines) if l.startswith("# These data are made freely"))
    k2 = next(i for i, l in enumerate(lines) if i > k and l.strip() == "#")
    put("co2.header_terms", lines[k:k2], "text", f"lines {k + 1}-{k2} verbatim (USE OF NOAA GML DATA)")
    mk = [r for r in rows if (2022, 12) <= (r["year"], r["month"]) <= (2023, 6)]
    put("co2.maunakea_full_months", len(mk), "months",
        "December 2022 to June 2023 (the header: 'Observations starting from December 2022 to July 4, 2023 "
        "are from a site at the Maunakea Observatories'); July 2023 is partly Maunakea (1-4 July)", brief=7)

    # spreadsheet: sheet row = file line; G = 7th column = sdev
    put("co2.sheet_sdev_range", f"G{rows[0]['line']}:G{rows[-1]['line']}", "cells", "first and last data line, column G",
        brief="G42:G865")
    s_all = sum(r["sdev"] for r in rows)
    put("co2.sdev.average_all", r2(s_all / n), "ppm", f"=AVERAGE over all {n} sdev cells: sum() / {n}",
        brief=-1.99)
    t_all, c_all = loop_mean([r["sdev"] for r in rows])
    put("co2.sdev.sum_all", r2(t_all), "ppm", "sum of all sdev cells", brief=-1638.73)
    good = [r["sdev"] for r in rows if r["sdev"] >= 0]
    t_g, c_g = loop_mean(good)
    put("co2.sdev.mean_without_marks", r2(t_g / c_g), "ppm", "mean of sdev >= 0", brief=0.51)
    put("co2.sdev.count_without_marks", c_g, "rows", "rows with sdev >= 0", brief=628)
    put("co2.sdev.range_without_marks", [min(good), max(good)], "ppm", "min and max of sdev >= 0", brief=[0.15, 1.31])
    # 1974
    y74 = [r for r in rows if r["year"] == 1974]
    put("co2.line_jan_1974", y74[0]["line"], "line number", "file line of January 1974", brief=232)
    put("co2.line_dec_1974", y74[-1]["line"], "line number", "file line of December 1974", brief=243)
    before = len(hash_lines) + 1 + 10 + 15 * 12
    put("co2.lines_before_jan_1974", f"{len(hash_lines)} + 1 + 10 + 15 × 12 = {before}", "text",
        "# lines + header + 10 months of 1958 + 15 full years 1959-1973", brief="40 + 1 + 10 + 15 × 12 = 231")
    put("co2.lines_before_jan_1974_check", before == y74[0]["line"] - 1, "bool", "the sum equals the line before January 1974")
    s74 = [r["sdev"] for r in y74]
    put("co2.sdev_1974", s74, "ppm", "the 12 sdev cells of 1974",
        brief=[-9.99] * 4 + [0.31, 0.37, 0.24, 0.31, 0.47, 0.22, 0.43, 0.29])
    t, c = loop_mean(s74)
    put("co2.sdev_1974.average", r2(t / c), "ppm", "AVERAGE of the 12", brief=-3.11)
    put("co2.sdev_1974.sum", r2(t), "ppm", "sum of the 12", brief=-37.32)
    g74 = [v for v in s74 if v >= 0]
    tg, cg = loop_mean(g74)
    put("co2.sdev_1974.mean_without_marks", r2(tg / cg), "ppm", "mean of the 8 cells >= 0", brief=0.33)
    put("co2.sdev_1974.sum_without_marks", r2(tg), "ppm", "sum of the 8", brief=2.64)
    put("co2.sdev_1974.count_without_marks", cg, "cells", "cells >= 0", brief=8)
    nd74 = [r["ndays"] for r in y74]
    put("co2.ndays_1974", nd74, "days", "the 12 ndays cells of 1974", brief=[-1] * 4 + [13, 25, 24, 26, 22, 24, 26, 29])
    put("co2.ndays_1974.sum", sum(nd74), "days", "sum of the 12", brief=185)
    put("co2.ndays_1974.average", round(sum(nd74) / 12, 1), "days", "AVERAGE of the 12, one decimal", brief=15.4)
    ndg = [v for v in nd74 if v >= 0]
    put("co2.ndays_1974.sum_without_marks", sum(ndg), "days", "sum of the 8 cells >= 0", brief=189)
    put("co2.ndays_1974.mean_without_marks", round(sum(ndg) / len(ndg), 1), "days", "189 / 8, one decimal", brief=23.6)
    put("co2.ndays_1974.quick_check", f"({sum(ndg)} − 4) ÷ 12 = {round((sum(ndg) - 4) / 12, 1)}", "text",
        "the quick check's arithmetic", brief="(189 − 4) ÷ 12 = 15.4")
    # room: May-September 1974
    room = [r for r in y74 if 5 <= r["month"] <= 9]
    rv = [r["sdev"] for r in room]
    put("co2.room.values", rv, "ppm", "sdev of May to September 1974", brief=[0.31, 0.37, 0.24, 0.31, 0.47])
    tot, totals = 0.0, []
    for v in rv:
        tot = tot + v
        totals.append(r2(tot))
    put("co2.room.totals", totals, "ppm", "running totals, rounded to 2", brief=[0.31, 0.68, 0.92, 1.23, 1.70])
    put("co2.room.mean", r2(tot / len(rv)), "ppm", "total / count", brief=0.34)
    put("co2.room.mean_unrounded_repr", repr(sum(rv) / len(rv)), "text", "Python's sum(cells) / len(cells), unrounded",
        brief="0.33999999999999997")
    # 1959
    y59 = [r["average"] for r in rows if r["year"] == 1959]
    put("co2.means_1959", y59, "ppm", "the twelve monthly means of 1959",
        brief=[315.58, 316.49, 316.65, 317.72, 318.29, 318.15, 316.54, 314.80, 313.84, 313.33, 314.81, 315.58])
    tot, totals, raws = 0.0, [], []
    for v in y59:
        tot = tot + v
        totals.append(r2(tot))
        raws.append(repr(tot))
    put("co2.totals_1959", totals, "ppm", "running totals of the loop, rounded to 2",
        brief=[315.58, 632.07, 948.72, 1266.44, 1584.73, 1902.88, 2219.42, 2534.22, 2848.06, 3161.39, 3476.20, 3791.78])
    put("co2.totals_1959_raw_second", raws[1], "text", "repr of the second running total", brief="632.0699999999999")
    put("co2.mean_1959_loop_repr", repr(tot / 12), "text", "loop total / count, unrounded", brief="315.9816666666667")
    put("co2.mean_1959_sum_repr", repr(sum(y59) / len(y59)), "text",
        "sum(year_1959) / len(year_1959), unrounded (Python >= 3.12 sums floats with compensation)",
        brief="315.9816666666666")
    # 1974 trace totals
    tot, tl = 0.0, []
    for v in s74:
        tot = tot + v
        tl.append(r2(tot))
    put("co2.trace_1974_no_if", tl, "ppm", "running totals without the if, rounded to 2",
        brief=[-9.99, -19.98, -29.97, -39.96, -39.65, -39.28, -39.04, -38.73, -38.26, -38.04, -37.61, -37.32])
    tot, tl, raws = 0.0, [], []
    for v in s74:
        if v < 0:
            continue
        tot = tot + v
        tl.append(r2(tot))
        raws.append(repr(tot))
    put("co2.trace_1974_with_if", tl, "ppm", "running totals with the if, rounded to 2",
        brief=[0.31, 0.68, 0.92, 1.23, 1.70, 1.92, 2.35, 2.64])
    put("co2.trace_1974_with_if_raw_second", raws[1], "text", "repr of the second total with the if", brief="0.6799999999999999")
    # yearly means
    years = sorted({r["year"] for r in rows})
    full = {y: [r["average"] for r in rows if r["year"] == y] for y in years}
    full = {y: v for y, v in full.items() if len(v) == 12}
    ymean = {y: sum(v) / 12 for y, v in full.items()}
    # the loop's own value (as co2.yearly_mean computes it)
    ylmean = {}
    for y, v in full.items():
        t, c = loop_mean(v)
        ylmean[y] = t / c
    put("co2.full_years", [min(full), max(full), len(full)], "years", "first, last and number of full calendar years",
        brief=[1959, 2025, 67])
    for y, b in [(1959, 315.98), (1969, 324.62), (2015, 401.01), (2025, 427.35)]:
        put(f"co2.yearly_mean.{y}", r2(ylmean[y]), "ppm", f"loop mean of the 12 months of {y}", brief=b)
    for y, b in [(1959, 3791.78), (1969, 3895.45), (2015, 4812.15), (2025, 5128.19)]:
        put(f"co2.yearly_sum.{y}", r2(loop_mean(full[y])[0]), "ppm", f"sum of the 12 months of {y}", brief=b)
    rise1 = ylmean[1969] - ylmean[1959]
    rise2 = ylmean[2025] - ylmean[2015]
    put("co2.rise_1959_1969", r2(rise1), "ppm", "yearly mean 1969 - 1959", brief=8.64)
    put("co2.rise_2015_2025", r2(rise2), "ppm", "yearly mean 2025 - 2015", brief=26.34)
    put("co2.rise_ratio", r2(rise2 / rise1), "ratio", "26.34 / 8.64 (unrounded rises)", brief=3.05)
    put("co2.rise_ratio_rounded_inputs", r2(26.34 / 8.64), "ratio", "26.34 ÷ 8.64 as on the slide", brief=3.05)
    put("co2.rise_1959_1969_1dp", round(rise1, 1), "ppm", "rounded to one decimal (opening figure)", brief=8.6)
    put("co2.rise_2015_2025_1dp", round(rise2, 1), "ppm", "rounded to one decimal (opening figure)", brief=26.3)
    put("co2.rate_first", r2(rise1 / 10), "ppm per year", "rise / 10 years", brief=0.86)
    put("co2.rate_last", r2(rise2 / 10), "ppm per year", "rise / 10 years", brief=2.63)
    put("co2.rate_first_back", round(r2(rise1 / 10) * 10, 1), "ppm", "0.86 × 10", brief=8.6)
    put("co2.rate_last_back", round(r2(rise2 / 10) * 10, 1), "ppm", "2.63 × 10", brief=26.3)
    put("co2.rate_round_numbers", f"({round(ylmean[1969])} − {round(ylmean[1959])}) ÷ 10 = "
        f"{(round(ylmean[1969]) - round(ylmean[1959])) / 10}", "text",
        "slide 32: the two yearly means rounded to whole ppm", brief="(325 − 316) ÷ 10 = 0.9")
    whole = r2(ylmean[2025]) - r2(ylmean[1959])
    put("co2.rise_1959_2025", r2(whole), "ppm", "427.35 - 315.98 (rounded means)", brief=111.37)
    put("co2.rate_1959_2025", r2(whole / 66), "ppm per year", "111.37 / 66 years", brief=1.69)
    put("co2.rate_1959_2025_unrounded_inputs", r2((ylmean[2025] - ylmean[1959]) / 66), "ppm per year",
        "from the unrounded means")
    # cycle
    for y, b in [(1959, "1959: 318.29 (May) to 313.33 (October), 4.96 ppm"),
                 (2025, "2025: 430.51 (May) to 424.37 (September), 6.14 ppm")]:
        rs = [r for r in rows if r["year"] == y]
        mx = max(rs, key=lambda r: r["average"])
        mn = min(rs, key=lambda r: r["average"])
        put(f"co2.cycle.{y}", f"{y}: {mx['average']:.2f} ({MONTHS[mx['month'] - 1]}) to {mn['average']:.2f} "
            f"({MONTHS[mn['month'] - 1]}), {mx['average'] - mn['average']:.2f} ppm", "text",
            "highest and lowest month of the year", brief=b)
    # trailing means (SmoothingWindow, For the Curious)
    av = [r["average"] for r in rows]
    falls = {}
    trail12 = None
    for w in range(1, 25):
        tm = [sum(av[i - w + 1:i + 1]) / w for i in range(w - 1, n)]
        diffs = [b - a for a, b in zip(tm, tm[1:])]
        falls[w] = [sum(1 for d in diffs if d < 0), len(diffs)]
        if w == 12:
            trail12 = tm
    put("co2.falls.1", falls[1], "[months falling, month-to-month steps]", "trailing mean, window 1", brief=[306, 823])
    put("co2.falls.6", falls[6], "[months falling, steps]", "trailing mean, window 6", brief=[368, 818])
    put("co2.falls.12", falls[12], "[months falling, steps]", "trailing mean, window 12", brief=[8, 812])
    put("co2.falls.24", falls[24], "[months falling, steps]", "trailing mean, window 24", brief=[1, 800])
    put("co2.trail12.points", len(trail12), "points", "12-month trailing means", brief=813)
    i_end_first = 11
    put("co2.trail12.first", f"{r2(trail12[0])} (to {ym(rows[i_end_first])})", "text", "first 12-month trailing mean",
        brief="315.37 (to February 1959)")
    put("co2.trail12.last", f"{r2(trail12[-1])} (to {ym(rows[-1])})", "text", "last 12-month trailing mean",
        brief="428.87 (to October 2026)")
    put("co2.trail12.min_max", [r2(min(trail12)), r2(max(trail12))], "ppm", "lowest and highest point of the 12-month line",
        brief=[315.37, 428.87])
    # the same line from January 2016 on (SmoothingWindow's button "2016–2026"): the points
    # of those months and the steps between them. In decimal arithmetic and rounded half up,
    # as the demo's fmt.js prints: the lowest 12-month mean is 401.225 exactly, shown as 401.23
    # (round() on the binary float gives 401.22).
    z0 = next(i for i, r in enumerate(rows) if (r["year"], r["month"]) == (2016, 1))
    put("co2.zoom2016.months", [n - z0, n - 1 - z0], "[months, steps]", "January 2016 to the last row")
    dav = [Decimal(f"{v:.2f}") for v in av]
    for w in (1, 12):
        tm = {i: sum(dav[i - w + 1:i + 1]) / w for i in range(max(w - 1, z0), n)}
        steps = [tm[i] - tm[i - 1] for i in range(z0 + 1, n)]
        put(f"co2.zoom2016.falls.{w}", [sum(1 for d in steps if d < 0), len(steps)], "[months falling, steps]",
            f"trailing mean, window {w}, from January 2016")
        put(f"co2.zoom2016.min_max.{w}",
            [float(v.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)) for v in (min(tm.values()), max(tm.values()))],
            "ppm", f"lowest and highest point of the {w}-month line from January 2016, rounded half up")
    # remainder
    put("co2.divmod_12", [n // 12, n % 12], "[rows of 12, left over]", f"{n} // 12, {n} % 12", brief=[68, 8])
    put("co2.divmod_check", (n // 12) * 12 + n % 12 == n, "bool", f"{n // 12} × 12 + {n % 12} = {n}")
    m58 = sum(1 for r in rows if r["year"] == 1958)
    m26 = sum(1 for r in rows if r["year"] == 2026)
    put("co2.calendar", f"{m58} + {len(full)} × 12 + {m26} = {m58 + len(full) * 12 + m26}", "text",
        "months of 1958, full years, months of 2026", brief="10 + 67 × 12 + 10 = 824")
    # six decades
    # Two conventions, both kept. The deck subtracts the printed (two-decimal) yearly means, so
    # that every line checks by hand (slide 33: 324.62 − 315.98 = 8.64); the unrounded means give
    # a value 0.01 away for some start years (1969: 12.21).
    y2 = {y: r2(ylmean[y]) for y in sorted(full)}
    six = [r2(y2[y + 10] - y2[y]) for y in range(1959, 2010, 10)]
    put("co2.rise_six_decades", six, "ppm",
        "two-decimal yearly mean of y+10 minus that of y, for y = 1959, 1969, ..., 2009 (slide 56)",
        brief=[8.64, 12.21, 16.37, 15.33, 19.10, 24.01])
    put("co2.rise_six_decades_unrounded_means", [r2(ylmean[y + 10] - ylmean[y]) for y in range(1959, 2010, 10)],
        "ppm", "the same from the unrounded yearly means, rounded to 2 at the end")
    # the demo RiseStep (slide 31): a step of n years from a start year, on the two-decimal means
    starts = [y for y in sorted(y2) if y + 10 in y2]
    rise10 = {y: r2(y2[y + 10] - y2[y]) for y in starts}
    put("co2.rise10_by_start", {str(y): rise10[y] for y in starts}, "ppm",
        f"two-decimal yearly mean of y+10 minus that of y, for the {len(starts)} start years "
        f"{starts[0]} to {starts[-1]}")
    put("co2.rise10_starts", len(starts), "start years", "start years with a full year ten years later")
    lo10 = min(starts, key=lambda y: rise10[y])
    hi10 = max(starts, key=lambda y: rise10[y])
    put("co2.rise10_lowest", [lo10, rise10[lo10]], "[start year, ppm]", "the smallest ten-year rise")
    put("co2.rise10_highest", [hi10, rise10[hi10]], "[start year, ppm]", "the largest ten-year rise")
    put("co2.rise10_differs_from_unrounded", sum(1 for y in starts if rise10[y] != r2(ylmean[y + 10] - ylmean[y])),
        "start years", "ten-year rises that differ by 0.01 between the two conventions")
    for y in (1979, 1987, 1991, 1997, 2016):
        put(f"co2.yearly_mean.{y}", y2[y], "ppm", f"loop mean of the 12 months of {y}")
    put("co2.rise_1987_1997", r2(y2[1997] - y2[1987]), "ppm", "two-decimal yearly means, 1997 - 1987")
    put("co2.rise_1959_1979", r2(y2[1979] - y2[1959]), "ppm", "two-decimal yearly means, 1979 - 1959 (20 years)")
    put("co2.rise_1959_1960", r2(y2[1960] - y2[1959]), "ppm", "two-decimal yearly means, 1960 - 1959 (1 year)")
    put("co2.rise_2015_2016", r2(y2[2016] - y2[2015]), "ppm",
        "two-decimal yearly means, 2016 - 2015 (RiseStep: years at 1, from at 2015)")
    put("co2.rise_1991_2025", r2(y2[2025] - y2[1991]), "ppm",
        "two-decimal yearly means, 2025 - 1991 (RiseStep: years at 34, from held at 1991)")
    # machine check, expected failures 3 and 4
    dec = {}
    for r in rows:
        dec.setdefault(r["year"] // 10 * 10, []).append(r["average"])
    dmean = {d: sum(v) / len(v) for d, v in dec.items()}
    put("co2.decade_months", {f"{d}s": len(v) for d, v in sorted(dec.items())}, "months", "rows per year // 10 * 10")
    put("co2.decade_months_1950s_2020s", [len(dec[1950]), len(dec[2020])], "months", "months in the 1950s and the 2020s",
        brief=[22, 82])
    put("co2.decade_rise_1950s_1960s", r2(dmean[1960] - dmean[1950]), "ppm", "mean of the 1960s rows - mean of the 1950s rows",
        brief=4.64)
    put("co2.decade_rise_2010s_2020s", r2(dmean[2020] - dmean[2010]), "ppm", "mean of the 2020s rows - mean of the 2010s rows",
        brief=21.04)
    # why 4.64 is not the rise of ten years: a mean stands in the middle of its months, and the
    # middles of the 22 months of the 1950s and of the 120 of the 1960s are not 120 months apart
    put("co2.decade_means_1950s_1960s", [round(dmean[1950], 3), round(dmean[1960], 3)], "ppm",
        "mean of the months of 1958 and 1959 in the file, and of the 120 months of the 1960s")
    middle = {}
    at = 0
    for d in sorted(dec):
        middle[d] = at + len(dec[d]) / 2
        at += len(dec[d])
    gap = middle[1960] - middle[1950]
    put("co2.decade_middles_1950s_1960s", int(gap) if gap == int(gap) else gap, "months",
        "from the middle of the 1950s' months (1 February 1959) to the middle of the 1960s' (1 January 1965)")
    put("co2.decade_rise_1950s_1960s_per_120", round((dmean[1960] - dmean[1950]) / gap * 120, 1), "ppm per 120 months",
        "the change of the two means ÷ the months between their middles × 120")
    put("co2.decade_group_of", {"1958 // 10": 1958 // 10, "1958 // 10 * 10": 1958 // 10 * 10,
                                "2026 // 10 * 10": 2026 // 10 * 10}, "int", "the machine's line on the first and the last year")
    slope_fl = (last["average"] - first["average"]) / (last["dec"] - first["dec"]) * 10
    put("co2.line_first_last_per_decade", r2(slope_fl), "ppm per decade",
        "(last average - first average) / (last decimal date - first decimal date) × 10", brief=16.18)
    xs = [r["dec"] for r in rows]
    mx_, my_ = sum(xs) / n, sum(av) / n
    sxy = sum((x - mx_) * (y - my_) for x, y in zip(xs, av))
    sxx = sum((x - mx_) ** 2 for x in xs)
    put("co2.line_least_squares_per_decade", r2(sxy / sxx * 10), "ppm per decade",
        f"least-squares slope of average on decimal date, all {n} months, × 10 (one straight line through all months)",
        brief=16.0, agrees=round(sxy / sxx * 10) == 16)
    # bytes of "315.71"
    put("co2.bytes_31571", " ".join(f"{b:02X}" for b in "315.71".encode("ascii")), "hex", "the six ASCII bytes",
        brief="33 31 35 2E 37 31")
    # demo table
    table = {
        "about": "NOAA GML co2_mm_mlo.csv, fetched " + CHECKED_ON + "; written by "
                 "figures/src/data2027/p4_04_python_and_environments.py",
        "fetched": CHECKED_ON,
        "file_creation": fc[2:].replace("File Creation: ", ""),
        "source": SOURCES["co2_mm_mlo"][0],
        "first": f"{first['year']}-{first['month']:02d}",
        "last": f"{last['year']}-{last['month']:02d}",
        "first_line": first["line"],
        "columns": ["average", "deseasonalized", "ndays", "sdev", "unc"],
        "average": av,
        "deseasonalized": [r["deseason"] for r in rows],
        "ndays": [r["ndays"] for r in rows],
        "sdev": [r["sdev"] for r in rows],
        "unc": [r["unc"] for r in rows],
        "yearly": {str(y): r2(ylmean[y]) for y in sorted(full)},
        "year_1959": y59,
        "sdev_1974": s74,
        "ndays_1974": nd74,
        "room": rv,
        "falls_by_window": {str(w): falls[w] for w in range(1, 25)},
    }
    return rows, table


# ------------------------------------------------------------------ Python behaviour of the slides
def python_numbers():
    ver = stdout_of("import sys; print('%d.%d.%d' % sys.version_info[:3])")
    put("python.version", ver, "version", "sys.version_info of the canonical figures env", source="local run", brief="3.14.4")
    put("py.s12", stdout_of("first = 315.71\nhighest = 432.34\nprint(highest - first)"), "output",
        "slide 12 run as written", source="local run", brief="116.63")
    put("py.s12_round", stdout_of("print(round(432.34 - 315.71, 2))"), "output", "the same, rounded to 2", source="local run")
    put("py.s13", stdout_of("year_1959 = [315.58, 316.49, 316.65, 317.72, 318.29, 318.15,\n"
                            "             316.54, 314.80, 313.84, 313.33, 314.81, 315.58]\n"
                            "print(year_1959[0])\nprint(year_1959[4])\nprint(len(year_1959))").split("\n"),
        "output lines", "slide 13", source="local run", brief=["315.58", "318.29", "12"])
    put("py.s14", stdout_of('line = "1958,3,1958.2027,315.71,314.44,-1,-9.99,-0.99"\nparts = line.split(",")\n'
                            'print(len(parts))\nprint(parts[3])\nprint(parts[3] + "1")').split("\n"),
        "output lines", "slide 14", source="local run", brief=["8", "315.71", "315.711"])
    put("py.s15_step1", error_of('text = "315.71"\nprint(text + 1)'), "error", "slide 15 step 1", source="local run",
        brief='TypeError: can only concatenate str (not "int") to str')
    put("py.s15_step2", stdout_of('text = "315.71"\nvalue = float(text)\nprint(value + 1)\nprint(int("1958") + 1)').split("\n"),
        "output lines", "slide 15 step 2", source="local run", brief=["316.71", "1959"])
    put("py.s15_step3", error_of('print(float("average"))'), "error", "slide 15 step 3", source="local run",
        brief="ValueError: could not convert string to float: 'average'")
    put("py.s16", stdout_of('print("-9.99" + "1")\nprint(float("-9.99") + 1)').split("\n"), "output lines",
        "quick check 16", source="local run", brief=["-9.991", "-8.99"])
    put("py.s17", stdout_of("count = 0\ncount = count + 1\ncount = count + 1\ncount = count + 1\nprint(count)"),
        "output", "slide 17", source="local run", brief="3")
    put("py.s18", stdout_of("cells = [0.31, 0.37, 0.24, 0.31, 0.47]\nfor value in cells:\n    print(value)").split("\n"),
        "output lines", "slide 18", source="local run", brief=["0.31", "0.37", "0.24", "0.31", "0.47"])
    put("py.s21", stdout_of("year_1959 = [315.58, 316.49, 316.65, 317.72, 318.29, 318.15,\n"
                            "             316.54, 314.80, 313.84, 313.33, 314.81, 315.58]\n"
                            "total = 0.0\ncount = 0\nfor value in year_1959:\n    total = total + value\n"
                            "    count = count + 1\nprint(round(total / count, 2))"),
        "output", "slide 21", source="local run", brief="315.98")
    put("py.s22", stdout_of("year_1959 = [315.58, 316.49, 316.65, 317.72, 318.29, 318.15,\n"
                            "             316.54, 314.80, 313.84, 313.33, 314.81, 315.58]\n"
                            "print(round(sum(year_1959) / len(year_1959), 2))\n"
                            "print(sum(year_1959) / len(year_1959))"),
        "output lines", "slide 22: rounded, then unrounded", source="local run", brief="315.98\n315.9816666666666")
    put("py.s22_named", stdout_of("year_1959 = [315.58, 316.49, 316.65, 317.72, 318.29, 318.15,\n"
                                  "             316.54, 314.80, 313.84, 313.33, 314.81, 315.58]\n"
                                  "total = sum(year_1959)\ncount = len(year_1959)\nmean = total / count\n"
                                  "print(round(mean, 2))\nprint(total)\nprint(count)\nprint(mean)").split("\n"),
        "output lines", "slide 22, one function a line: printed, then total, count and mean unrounded",
        source="local run")
    put("py.functions_so_far", stdout_of("print(float('315.71'))\nprint(int('1958'))\nprint('1958,3'.split(','))\n"
                                         "print(round(315.9817, 2))").split("\n"),
        "output lines", "the slide 'Functions So Far' (its yearly_mean row: co2.mean_1959_loop_repr)", source="local run")
    put("py.s23_step1", stdout_of('value = -9.99\nprint(value < 0)\nprint(value == -9.99)\nif value < 0:\n'
                                  '    print("a mark")').split("\n"), "output lines", "slide 23 step 1",
        source="local run", brief=["True", "True", "a mark"])
    put("py.s23_step2", stdout_of("for value in [-9.99, 0.31, 0.37]:\n    if value < 0:\n        continue\n"
                                  "    print(value)").split("\n"), "output lines", "slide 23 step 2",
        source="local run", brief=["0.31", "0.37"])
    s24 = ("cells = [-9.99, -9.99, -9.99, -9.99, 0.31, 0.37, 0.24, 0.31, 0.47, 0.22, 0.43, 0.29]\n"
           "total = 0.0\ncount = 0\nfor value in cells:\n    if value < 0:\n        continue\n"
           "    total = total + value\n    count = count + 1\nprint(count, round(total / count, 2))")
    put("py.s24_with_if", stdout_of(s24), "output", "slide 24, the switch on", source="local run", brief="8 0.33")
    put("py.s24_without_if", stdout_of(s24.replace("    if value < 0:\n        continue\n", "")), "output",
        "slide 24, the switch off", source="local run", brief="12 -3.11")
    n = NUMBERS["co2.rows"]["value"]
    s29 = stdout_of(f"print({n} // 12, {n} % 12)")
    if s29 != " ".join(str(v) for v in NUMBERS["co2.divmod_12"]["value"]):
        raise SystemExit(f"slide 29 prints {s29}, co2.divmod_12 is {NUMBERS['co2.divmod_12']['value']}")
    put("py.s29", s29, "output", f"slide 29: print({n} // 12, {n} % 12), the rows counted in the file; "
        "the same two numbers as co2.divmod_12", source="local run", brief="68 8")
    put("py.mcq3", stdout_of("total = 0.0\ncount = 0\nfor value in [-9.99, 0.31, 0.37]:\n    if value < 0:\n"
                             "        continue\n    total = total + value\n    count = count + 1\n"
                             "print(count, round(total, 2))"), "output", "MCQ 3: count and total", source="local run",
        brief="2 0.68")
    put("py.mcq3_distractor", stdout_of("print(round(-9.99 + 0.31 + 0.37, 2))"), "output", "MCQ 3 distractor −9.31",
        source="local run", brief="-9.31")
    put("py.mcq4", stdout_of("print(round((427.35 - 401.01) / 10, 2))"), "output", "MCQ 4 answer", source="local run",
        brief="2.63")
    put("py.seminar_part1", stdout_of("cells = [0.31, 0.37, 0.24, 0.31, 0.47]\nprint(round(sum(cells) / len(cells), 2))\n"
                                      "print(sum(cells) / len(cells))").split("\n"),
        "output lines", "seminar Part 1 step 3", source="local run", brief=["0.34", "0.33999999999999997"])
    put("py.syntax_missing_colon", error_of("cells = [1]\nfor value in cells\n    print(value)"), "error",
        "For the Curious 'Three Kinds of Error': a for line without ':'", source="local run")
    out, err, rc = run_py("import pandas as pd", flags=("-I", "-S"))
    put("py.module_not_found_pandas", last_line(err), "error",
        "not on a slide: the brief of 17 December expected `import pandas` first; the recorded script imports "
        "NumPy first (py.module_not_found_numpy). Run with -I -S (no site-packages)", source="local run", brief="ModuleNotFoundError: No module named 'pandas'")
    out, err, rc = run_py("import numpy as np", flags=("-I", "-S"))
    put("py.module_not_found_numpy", last_line(err), "error",
        "slide 46, the first import of the machine's script: `import numpy as np` run with -I -S (no site-packages: an environment without the package)",
        source="local run")
    out, err, rc = run_py("import uproot", flags=("-I", "-S"))
    put("py.module_not_found_uproot", last_line(err), "error",
        "slide 46 fallback and quick check 48: `import uproot` with -I -S", source="local run",
        brief="ModuleNotFoundError: No module named 'uproot'")
    out, err, rc = run_py("import uproot")
    put("py.uproot_in_figures_env", "not installed" if rc else "installed", "text",
        "whether the canonical figures env has uproot", source="local run")


def exit_numbers(co2_path: Path):
    res = exit_folder(co2_path)
    put("run.rise_py", res["rise.py"], "output", "python rise.py in a temp folder with co2.py of brief 2.1",
        source="local run", brief="824 8.64 26.34")
    put("run.sdev_mean_py", res["sdev_mean.py"], "output", "python sdev_mean.py", source="local run", brief="628 0.51")
    put("run.sdev_mean_no_if", res["sdev_mean_no_if.py"], "output", "sdev_mean.py with the two lines of the if taken out",
        source="local run", brief="824 -1.99")
    put("run.cycle_py", res["cycle.py"].split("\n"), "output lines", "seminar showcase 6, cycle.py (max - min of a year)",
        source="local run", brief=["1959 4.96", "2025 6.14"])
    put("run.count_lines_py", res["count_lines.py"], "output", "seminar showcase 4, three counters", source="local run",
        brief="865 40 824")
    put("run.sdev_dictreader", res["sdev_dictreader.py"].split("\n"), "output lines",
        "seminar showcase 5 with csv.DictReader on the non-# lines, without and with the if", source="local run",
        brief=["824 -1.99", "628 0.51"])
    put("run.traceback_case1", res["traceback_case1"], "text",
        "rise.py with the header test taken out of co2.py (slide 41); folder cut to …", source="local run",
        brief='Traceback (most recent call last):\n  File "…/rise.py", line 3, in <module>\n'
              '    rows = co2.read_rows("co2_mm_mlo.csv")\n  File "…/co2.py", line 9, in read_rows\n'
              '    rows.append([int(parts[0]), float(parts[3]), float(parts[6])])\n                 ~~~^^^^^^^^^^\n'
              "ValueError: invalid literal for int() with base 10: 'year'")
    put("run.traceback_case1_line", res["co2_py_append_line_broken"], "line number",
        "line of rows.append in co2.py without the header test", source="local run", brief=9)
    tracebacks = traceback_numbers(res)
    put("run.missing_year", res["missing_year_error"], "error", "co2.yearly_mean(rows, 1950)", source="local run",
        brief="ZeroDivisionError", agrees=res["missing_year_error"].startswith("ZeroDivisionError"))
    put("run.s25", res["s25"], "output", "slide 25: lines counted", source="local run", brief="865")
    put("run.s25_first_line", res["s25_first_line"], "output", "slide 25: print(line) of the first line (print adds a blank line)",
        source="local run")
    put("run.s26_step1", res["s26_1"], "output", "slide 26 step 1", source="local run", brief="825")
    put("run.s26_step2", res["s26_2"], "output", "slide 26 step 2", source="local run",
        brief="ERROR ValueError: invalid literal for int() with base 10: 'year'")
    put("run.s26_step3", res["s26_3"], "output", "slide 26 step 3", source="local run", brief="824")
    put("run.s28", res["s28"], "output", "slide 28", source="local run", brief="824 [1958, 315.71, -9.99] [2026, 426.69, 0.35]")
    put("run.s33_raw", res["s33_raw"].split("\n"), "output lines",
        "slide 33's code line, unrounded, for 1959-1969 and 2015-2025", source="local run")
    put("run.pandas_version", res["pandas_version"], "version", "pandas in the canonical figures env", source="local run",
        brief="3.1.1")
    put("run.pandas_read_csv_error", res["pandas_error"], "error",
        "pd.read_csv('co2_mm_mlo.csv') without comment='#' (machine check, expected failure 2)", source="local run",
        brief="pandas.errors.ParserError: Error tokenizing data. C error: Expected 1 fields in line 8, saw 2",
        agrees=res["pandas_error"].endswith("Error tokenizing data. C error: Expected 1 fields in line 8, saw 2"))
    return tracebacks


# ------------------------------------------------------------------ the two tracebacks (TracebackSteps)
FRAME = re.compile(r'^  File "(?:…/)?([^"]+)", line (\d+), in (.+)$')


def traceback_record(text: str, files: dict[str, list[str]], source: str) -> dict:
    """A traceback as the demo reads it: its text, its frames (the file, the line, the function,
    the quoted code and the rows of the text that belong to the frame, counted from 0), its last
    line cut at the first ": ", and the files it names (line by line; empty when not recorded)."""
    lines = text.split("\n")
    frames = []
    for i, l in enumerate(lines):
        m = FRAME.match(l)
        if m:
            frames.append({"file": m[1], "line": int(m[2]), "func": m[3], "code": lines[i + 1].strip(),
                           "rows": [i, i + 1]})
    if not frames or not lines[0].startswith("Traceback"):
        raise SystemExit(f"not a traceback:\n{text}")
    for j, f in enumerate(frames):
        f["rows"][1] = frames[j + 1]["rows"][0] - 1 if j + 1 < len(frames) else len(lines) - 2
        if f["file"] in files and files[f["file"]][f["line"] - 1].strip() != f["code"]:
            raise SystemExit(f"{f['file']} line {f['line']} is not the line the traceback quotes")
    kind, sep, message = lines[-1].partition(": ")
    if not sep:
        raise SystemExit(f"no error message in {lines[-1]!r}")
    return {"source": source, "text": text, "frames": frames,
            "last": {"type": kind, "message": message, "row": len(lines) - 1}, "files": files}


def seminar_traceback() -> str:
    """The run of the machine's script that the seminar page records (section 7), the folder cut
    to …. The script itself is not in the repository, so the text is taken from the page."""
    page = SEMINAR_PAGE.read_text(encoding="utf-8").split("\n")
    k = next(i for i, l in enumerate(page) if l.startswith("$ python machine_rise.py"))
    end = next(i for i in range(k, len(page)) if page[i].startswith("```"))
    text = "\n".join(page[k + 1:end])
    return re.sub(r'File "[^"]*/([^"/]+)"', r'File "…/\1"', text)


def traceback_numbers(res: dict) -> dict:
    case1 = traceback_record(res["traceback_case1"],
                             {"rise.py": RISE_PY.splitlines(), "co2.py": res["co2_py_broken"].splitlines()},
                             "recorded by this script: rise.py with the header test taken out of co2.py")
    text2 = seminar_traceback()
    put("run.traceback_case2", text2, "text",
        "the machine's script run in the environment analysis (slide 46), as recorded on the seminar page, "
        "section 7; folder cut to …", source="lectures/workbook/docs/seminars/seminar_04.md", status="recorded")
    case2 = traceback_record(text2, {}, "lectures/workbook/docs/seminars/seminar_04.md, section 7")
    want = NUMBERS["py.module_not_found_numpy"]["value"]
    got = f"{case2['last']['type']}: {case2['last']['message']}"
    if got != want:
        raise SystemExit(f"the seminar page's last line {got!r} is not this Python's {want!r}")
    put("run.traceback_case2_line", case2["frames"][-1]["line"], "line number",
        "the line of machine_rise.py the frame names", source="lectures/workbook/docs/seminars/seminar_04.md",
        status="recorded")
    return {"about": "The two tracebacks of the demo TracebackSteps and the files they name; written by "
                     "figures/src/data2027/p4_04_python_and_environments.py",
            "1": case1, "2": case2}


def traceback_fixes(case2: dict):
    """The two ways out of case 2 (after published_numbers: it reads the install's count)."""
    # the two ways out of case 2 (TracebackSteps `fixes`, added 31 Dec 2026): change the script, or change
    # the environment. Each names what is run next and what it gives, from numbers recorded above.
    adds = NUMBERS["conda.machine_imports_adds"]["value"]
    case2["fixes"] = [
        {"id": "script", "label": "edit the script",
         "change": "the script: rewritten with the standard library only, as rise.py",
         "command": "(analysis) $ python rise.py",
         "output": NUMBERS["run.rise_py"]["value"],
         "says": "the script changed; the environment did not"},
        {"id": "env", "label": "install into analysis",
         "change": "the environment: (analysis) $ conda install numpy pandas matplotlib",
         "installed": f"3 packages asked for, {adds} installed (Linux)",
         "command": "(analysis) $ python machine_rise.py co2_mm_mlo.csv",
         "output": "the imports run, then the machine's own method: lines fitted inside decades, "
                   "8.1 and 26.2 ppm per decade",
         "says": "the environment changed; environment.yml records it"},
    ]
    put("run.traceback_case2_fixes", [f["id"] for f in case2["fixes"]], "choices",
        "the two ways out of the ModuleNotFoundError: rise.py's output (run.rise_py); the install's count "
        "(conda.machine_imports_adds); run 1's fitted slopes, 8.10 and 26.15 ppm per decade (8.1 and 26.2 on the deck's machine-check slide), from "
        "the lecture page's record of run 1 (lectures/workbook/docs/lectures/lecture_4.md)", source="local run + recorded run")


# ------------------------------------------------------------------ the demos SearchOrder and PlusTypes (31 Dec 2026)
SEARCH_OUT = OUT_DIR / "p4_search.json"
PLUS_OUT = OUT_DIR / "p4_plustypes.json"
DEMO_TABLES: dict[str, dict] = {}


def _cut_prefix(path: str, prefix: str) -> str:
    return "…" + path[len(prefix):] if path.startswith(prefix) else path


def demo_numbers():
    """SearchOrder: where `import` and the shell look, in order, run for real in a temporary folder that holds
    co2.py; PlusTypes: `+` on two fields of the file's first two months, as text or as float, and on the
    whole number 1 and the header's word, each expression run in a child Python."""
    prefix = stdout_of("import sys; print(sys.prefix)")
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        (d / "co2.py").write_text(CO2_PY)
        (d / "where.py").write_text(
            "import sys\nprint(repr(sys.path))\n"
            "import co2, math, csv\n"
            "print(co2.__file__)\nprint(math.__name__ in sys.builtin_module_names or math.__file__)\n"
            "print(csv.__file__)\n"
            "import numpy\nprint(numpy.__file__)\n")
        out, err, rc = run_file("where.py", td)
        if rc != 0:
            raise SystemExit(f"where.py failed: {err}")
        lines = out.rstrip("\n").split("\n")
        path = [p for p in ast.literal_eval(lines[0]) if p]
        found = {"co2": lines[1], "math": lines[2], "csv": lines[3], "numpy": lines[4]}
        # the same imports with no site-packages (-S): the environment without NumPy
        proc = subprocess.run([sys.executable, "-S", "where.py"], cwd=td, capture_output=True, text=True,
                              env={"PYTHONHASHSEED": "0", "LC_ALL": "C.UTF-8"})
        no_site = last_line(proc.stderr) if proc.returncode else "no error"
        tdir = str(d.resolve())
    cut = [("…/the folder of the script" if p in (tdir, td) else _cut_prefix(p, prefix)) for p in path]
    assert cut[0].startswith("…/") and Path(found["co2"]).parent.name == Path(td).name
    lib = next(p for p in cut if re.fullmatch(r"…/lib/python3\.\d+", p))
    site = next(p for p in cut if p.endswith("site-packages"))
    assert _cut_prefix(found["csv"], prefix).startswith(lib + "/")
    assert _cut_prefix(found["numpy"], prefix).startswith(site + "/")
    assert no_site == NUMBERS["py.module_not_found_numpy"]["value"], no_site
    stdlib = stdout_of("import sys; print(len(sys.stdlib_module_names))")
    stdlib_has = stdout_of("import sys; n = sys.stdlib_module_names; print('math' in n, 'csv' in n, 'numpy' in n)")
    assert stdlib_has == "True True False", stdlib_has
    put("search.sys_path", cut, "folders", "sys.path of a script run from a folder holding co2.py, in the canonical "
        "env; the temporary folder cut to …/its name, sys.prefix to …", source="local run")
    put("search.stdlib_names", int(stdlib), "module names", "len(sys.stdlib_module_names) of this Python; math and "
        "csv among them, numpy not", source="local run")
    put("search.no_site_numpy", no_site, "error", "the same script run with -S (no site-packages): co2, math and "
        "csv are found, numpy is not", source="local run")
    # Miniforge's base environment, from its installer's specs (construct.yaml of conda-forge/miniforge, version
    # 26.11.1-0: python 3.14.*, conda, mamba 2.10.0, conda-libmamba-solver 26.12.0, pip, certifi,
    # ca-certificates), as a dry run on 31 December 2026 (micromamba 2.3.3, linux-64, conda-forge only)
    put("conda.miniforge_base", "114 packages: python 3.14.11, conda, mamba and pip among them; no numpy", "text",
        "micromamba create --dry-run -c conda-forge --override-channels python=3.14 conda=26.11 mamba=2.10.0 "
        "conda-libmamba-solver pip (linux-64), the specs of Miniforge3 26.11.1-0",
        source="https://raw.githubusercontent.com/conda-forge/miniforge/main/Miniforge3/construct.yaml + local run",
        status="computed")
    envs = {
        "base": {"label": "base", "prefix": "…", "packages": ["conda", "mamba", "pip"], "count": 114,
                 "numpy": False},
        "analysis": {"label": "analysis", "prefix": "…/envs/analysis", "packages": ["pip"], "count": 23,
                     "numpy": False},
        "installed": {"label": "analysis + install", "prefix": "…/envs/analysis",
                      "packages": ["numpy", "pandas", "matplotlib", "pip"],
                      "count": 23 + NUMBERS["conda.machine_imports_adds"]["value"], "numpy": True,
                      "command": "conda install numpy pandas matplotlib"},
    }
    assert "23 packages" in NUMBERS["conda.python_only_env"]["value"]
    assert "138 after" in NUMBERS["conda.machine_imports_adds"]["how"]
    ver = ".".join(NUMBERS["python.version"]["value"].split(".")[:2])
    DEMO_TABLES["search"] = {
        "about": "The demo SearchOrder: where `import` looks (the script's folder, the standard library, the "
                 "environment's packages) and where the shell looks for `python` (PATH, in order); written by "
                 "figures/src/data2027/p4_04_python_and_environments.py",
        "shelves": [
            {"id": "script", "name": "the script's folder", "folder": "the folder of rise.py",
             "names": ["co2", "rise", "sdev_mean"], "files": ["co2.py", "rise.py", "sdev_mean.py"]},
            {"id": "stdlib", "name": "the standard library", "folder": f"…/lib/python{ver}",
             "names": ["math", "csv", "os"], "count": int(stdlib)},
            {"id": "packages", "name": "the environment's packages", "folder": f"…/lib/python{ver}/site-packages"},
        ],
        "envs": envs,
        "imports": ["co2", "math", "numpy"],
        "error": NUMBERS["py.module_not_found_numpy"]["value"],
        "path": {
            "base": {"folders": NUMBERS["conda.path_base"]["value"], "python": NUMBERS["conda.type_python"]["value"][0]},
            "analysis": {"folders": NUMBERS["conda.path_analysis"]["value"],
                         "python": NUMBERS["conda.type_python"]["value"][1]},
        },
        "condabin": ["conda", "mamba"],
    }
    # PlusTypes: the `average` field of March and April 1958, the whole number 1 and the header's word
    first, second = "315.71", "317.45"
    header = NUMBERS.get("py.s15_step3", {}).get("value", "")
    assert "'average'" in header
    left = {"str": f'"{first}"', "float": f'float("{first}")'}
    right = {"field": {"str": f'"{second}"', "float": f'float("{second}")'},
             "one": {"int": "1"},
             "header": {"str": '"average"', "float": 'float("average")'}}
    results = {}
    for lk, lx in left.items():
        for rid, kinds in right.items():
            for rk, rx in kinds.items():
                expr = f"{lx} + {rx}"
                o, e, rc = run_py(f"x = {expr}\nprint(repr(x))\nprint(type(x).__name__)")
                if rc == 0:
                    v, t = o.rstrip("\n").split("\n")
                    results[f"{lk}|{rid}|{rk}"] = {"expr": expr, "value": v, "type": t}
                else:
                    results[f"{lk}|{rid}|{rk}"] = {"expr": expr, "error": last_line(e)}
    assert results["str|field|str"]["value"] == "'315.71317.45'"
    assert results["float|field|float"]["value"] == "633.16"
    assert results["str|one|int"]["error"] == NUMBERS["py.s15_step1"]["value"]
    assert results["float|one|int"]["value"] == "316.71"
    put("plus.results", {k: v.get("value", v.get("error")) for k, v in results.items()}, "values or errors",
        "`+` on the average of March 1958 (315.71) and of April 1958 (317.45), each as text or float, on 1 and on "
        "the header's word; every expression run in a child Python", source="local run")
    DEMO_TABLES["plus"] = {
        "about": "The demo PlusTypes: `+` on two fields of NOAA's file as text or as numbers; every result run in "
                 "Python; written by figures/src/data2027/p4_04_python_and_environments.py",
        "left": {"text": first, "from": "average, March 1958"},
        "right": [{"id": "field", "text": second, "from": "average, April 1958"},
                  {"id": "one", "text": "1", "from": "a whole number", "int": True},
                  {"id": "header", "text": "average", "from": "the header's fourth field"}],
        "results": results,
    }


# ------------------------------------------------------------------ sea ice and CH4
def seaice_numbers(path: Path):
    raw = path.read_bytes()
    text = raw.decode("ascii")
    lines = text.splitlines()
    put("ice.bytes", len(raw), "bytes", "size of the cached file", source="n_12_extent", brief=2352)
    put("ice.header", lines[0], "text", "header verbatim", source="n_12_extent",
        brief="year, mo,source_dataset, region, extent,   area")
    rows = list(csv.DictReader(io.StringIO(text)))
    put("ice.fieldnames_plain", list(csv.DictReader(io.StringIO(text)).fieldnames), "text",
        "csv.DictReader(f).fieldnames", source="n_12_extent",
        brief=["year", " mo", "source_dataset", " region", " extent", "   area"])
    try:
        rows[0]["extent"]
        ke = "no error"
    except KeyError as e:
        ke = f"KeyError: {e}"
    put("ice.keyerror", ke, "error", "row['extent'] with plain DictReader", source="n_12_extent", brief="KeyError: 'extent'")
    sk = list(csv.DictReader(io.StringIO(text), skipinitialspace=True))
    put("ice.fieldnames_skip", list(csv.DictReader(io.StringIO(text), skipinitialspace=True).fieldnames), "text",
        "fieldnames with skipinitialspace=True", source="n_12_extent",
        brief=["year", "mo", "source_dataset", "region", "extent", "area"])
    yrs = [int(r["year"]) for r in sk]
    ext = [float(r["extent"]) for r in sk]
    area = [float(r["area"]) for r in sk]
    put("ice.rows", len(sk), "rows", "data rows", source="n_12_extent", brief=48)
    put("ice.years", [min(yrs), max(yrs)], "years", "first and last year", source="n_12_extent", brief=[1978, 2025])
    put("ice.months", sorted({r["mo"] for r in sk}), "text", "month column values", source="n_12_extent", brief=["12"])
    bad = [(y, e, a) for y, e, a in zip(yrs, ext, area) if e < 0 or a < 0]
    put("ice.marks", [f"{y}: extent {e:g}, area {a:g}" for y, e, a in bad], "text", "rows with a negative value",
        source="n_12_extent", brief=["1987: extent -9999, area -9999"])
    put("ice.rows_used", sum(1 for e in ext if e >= 0), "rows", "rows with extent >= 0", source="n_12_extent", brief=47)
    put("ice.float_spaces", repr(float("  13.67")), "text", "float('  13.67')", source="local run", brief="13.67")
    put("ice.smallest", min(ext), "million km²", "smallest extent read", source="n_12_extent", brief=-9999.0)
    d = dict(zip(yrs, ext))
    first10 = [d[y] for y in range(1978, 1988)]
    good10 = [v for v in first10 if v >= 0]
    put("ice.first_ten_by_hand", r2(sum(good10) / len(good10)), "million km²",
        "mean of the Decembers 1978-1987 without the mark (9 values)", source="n_12_extent", brief=13.35)
    put("ice.first_ten_count", len(good10), "values", "values used of the first ten", source="n_12_extent", brief=9)
    put("ice.first_ten_with_mark", r2(sum(first10) / 10), "million km²", "mean of the ten with -9999 in it",
        source="n_12_extent", brief=-987.89)
    put("ice.single_1979_1989", r2((d[1989] - d[1979]) / 10 * 10), "million km² per decade",
        "(extent 1989 - extent 1979) / 10 years × 10", source="n_12_extent", brief=0.05)
    put("ice.single_2015_2025", r2((d[2025] - d[2015]) / 10 * 10), "million km² per decade",
        "(extent 2025 - extent 2015) / 10 years × 10", source="n_12_extent", brief=-0.82)
    last10 = [d[y] for y in range(2016, 2026)]
    m_last = sum(last10) / 10
    m_first = sum(good10) / len(good10)
    put("ice.last_ten_mean", r2(m_last), "million km²", "mean of 2016-2025", source="n_12_extent", brief=11.73)
    put("ice.diff_ten_year_means", r2(m_last - m_first), "million km²", "last-ten mean - first-ten mean (9 values)",
        source="n_12_extent", brief=-1.61)
    centre_first = (1978 + 1987) / 2
    centre_last = (2016 + 2025) / 2
    put("ice.years_apart", centre_last - centre_first, "years", "centre of 2016-2025 minus centre of 1978-1987",
        source="n_12_extent", brief=38.0)
    put("ice.per_decade", r2((m_last - m_first) / (centre_last - centre_first) * 10), "million km² per decade",
        "difference / 38 years × 10", source="n_12_extent", brief=-0.42)
    put("ice.year_extent", {str(y): e for y, e in zip(yrs, ext)}, "million km²", "December extent by year",
        source="n_12_extent")


def ch4_numbers(path: Path):
    raw = path.read_bytes()
    lines = raw.decode("ascii").split("\n")
    if lines[-1] == "":
        lines = lines[:-1]
    hashes = sum(1 for l in lines if l.startswith("#"))
    hi = next(i for i, l in enumerate(lines) if l.startswith("year"))
    put("ch4.bytes", len(raw), "bytes", "size of the cached file", source="ch4_mm_gl")
    put("ch4.hash_lines", hashes, "lines", "lines starting with #", source="ch4_mm_gl", brief=45)
    put("ch4.header", lines[hi], "text", "header verbatim", source="ch4_mm_gl")
    put("ch4.blank_after_header", lines[hi + 1] == "", "bool", "the line after the header is empty", source="ch4_mm_gl",
        brief=True)
    rows = [l.split(",") for l in lines[hi + 1:] if l.strip()]
    put("ch4.rows", len(rows), "months", "data rows", source="ch4_mm_gl", brief=518)
    put("ch4.first_last", [f"{rows[0][0]}-{int(rows[0][1]):02d}", f"{rows[-1][0]}-{int(rows[-1][1]):02d}"], "year-month",
        "first and last row", source="ch4_mm_gl", brief=["1983-07", None], agrees=rows[0][0] == "1983" and rows[0][1] == "7")
    marked = [r for r in rows if r[4].strip().startswith("-") or r[6].strip().startswith("-")]
    put("ch4.marks", len(marked), "months", "rows with a negative average_unc or trend_unc", source="ch4_mm_gl", brief=7)
    put("ch4.marks_last_rows", marked == rows[-len(marked):], "bool", "the marked rows are the last ones", source="ch4_mm_gl",
        brief=True)
    put("ch4.mark_values", sorted({r[4].strip() for r in marked} | {r[6].strip() for r in marked}), "text",
        "the mark as written", source="ch4_mm_gl", brief=["-9.99"])
    put("ch4.header_default_line", next(l for l in lines if "default value" in l), "text",
        "the header's own line on the mark (it says -9.9; the rows hold -9.99)", source="ch4_mm_gl")


# ------------------------------------------------------------------ published numbers (opened on CHECKED_ON)
def published_numbers():
    P = "published"
    put("pub.quote_sicp", "Thus, programs must be written for people to read, and only incidentally for machines to execute.",
        "text", "Preface to the First Edition of Structure and Interpretation of Computer Programs (Abelson and Sussman, "
        "MIT Press; the first edition is of 1985 — the page itself shows no year)",
        source="https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6515/sicp.zip/full-text/book/book-Z-H-7.html",
        status=P, quote="Thus, programs must be written for people to read, and only incidentally for machines to execute.",
        brief="Programs must be written for people to read, and only incidentally for machines to execute.",
        agrees=True)
    put("pub.quote_sicp_year", None, "year", "the preface page opened shows no date; 1985 is the first edition's year "
        "from memory, not confirmed on a page today", source="https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6515/sicp.zip/full-text/book/book-Z-H-7.html",
        status="UNVERIFIED", brief=1985, agrees=False)
    put("pub.xls_rows", 65536, "rows", "Excel 97-2003 worksheet height; = 2**16",
        source="https://support.microsoft.com/en-us/excel/worksheet-compatibility-issues", status=P,
        quote="Beginning with Excel 2007, worksheet size is 1,048,576 rows tall by 16,384 columns wide, but Excel 97-2003 is only 65,536 rows by 256 columns.",
        brief=65536)
    put("pub.xlsx_rows", 1048576, "rows", "Excel 2007+ worksheet height; = 2**20",
        source="https://support.microsoft.com/en-us/office/excel-specifications-and-limits-1672b34d-7043-467e-8e27-269d656771c3",
        status=P, quote="Total number of rows and columns on a worksheet | 1,048,576 rows by 16,384 columns", brief=1048576)
    put("calc.2_16", 2 ** 16, "patterns", "2**16", source="local run", brief=65536)
    put("calc.2_20", 2 ** 20, "patterns", "2**20", source="local run", brief=1048576)
    put("pub.phe_cases", 15841, "cases", "positive cases left out of England's daily figures",
        source="https://www.gov.uk/government/news/phe-statement-on-delayed-reporting-of-covid-19-cases", status=P,
        quote="we have identified that 15,841 cases between 25 September and 2 October were not included "
              "(PHE statement, 4 October 2020; the statement names a file size, not Excel: \"some files containing "
              "positive test results exceeded the maximum file size\")", brief=15841)
    put("pub.phe_dates", "25 September to 2 October 2020", "dates", "the window of the missing cases",
        source="https://www.gov.uk/government/news/phe-statement-on-delayed-reporting-of-covid-19-cases", status=P,
        quote="15,841 cases between 25 September and 2 October", brief="25 September to 2 October 2020")
    put("pub.phe_xls", 65536, "rows", "the .xls row limit named as the cause (press, not PHE)",
        source="https://www.theregister.com/2020/10/05/excel_england_coronavirus_contact_error/", status=P,
        quote="stored in rows in an older .XLS Excel format that limited the number of rows to 65,536 per spreadsheet, "
              "rather than the one-million row limit offered by the modern .XLSX file format (The Register, 5 October 2020)")
    put("pub.ziemann_papers", [704, 3597], "papers", "papers with gene name errors; papers with gene lists screened",
        source="https://pmc.ncbi.nlm.nih.gov/articles/PMC4994289/", status=P,
        quote="We confirmed gene name errors in 987 supplementary files from 704 published articles ... In total, we "
              "screened 35,175 supplementary Excel files, finding 7467 gene lists attached to 3597 published papers. "
              "(Ziemann, Eren and El-Osta, Genome Biol. 2016 Aug 23;17(1):177)", brief=[704, 3597])
    put("pub.ziemann_share", r2(704 / 3597 * 100), "%", "704 / 3597 × 100",
        source="https://pmc.ncbi.nlm.nih.gov/articles/PMC4994289/", status=P,
        quote="the proportion of published articles with Excel files containing gene lists that are affected by gene name errors is 19.6 %")
    put("pub.ziemann_sept2", "SEPT2 -> 2-Sep", "text", "the example on the slide",
        source="https://pmc.ncbi.nlm.nih.gov/articles/PMC4994289/", status=P,
        quote="gene symbols such as SEPT2 (Septin 2) and MARCH1 [...] are converted by default to ‘2-Sep’ and ‘1-Mar’, respectively.",
        brief="SEPT2 -> 2-Sep")
    put("pub.hgnc_renamed", 27, "genes", "human genes renamed so that Excel does not read them as dates (2020)",
        source="https://www.theverge.com/2020/8/6/21355674/human-genes-rename-microsoft-excel-misreading-dates",
        status="UNVERIFIED",
        quote="Search-result text of The Verge, 6 Aug 2020: \"Scientists have renamed some 27 human genes over the past "
              "year to stop Microsoft Excel misinterpreting their alphanumeric codes as dates\"; the article itself "
              "could not be opened (fetch refused), and the guideline paper (Bruford et al., Nat Genet, Aug 2020, "
              "doi 10.1038/s41588-020-0669-3, metadata from Crossref) gives no count in what was read. "
              "'Some 27' is a press figure, not an HGNC count.", brief=27)
    put("pub.rr_rows", "lines 30 to 44 instead of lines 30 to 49", "text", "the spreadsheet error",
        source="https://peri.umass.edu/images/WP322.pdf", status=P,
        quote="RR averaged cells in lines 30 to 44 instead of lines 30 to 49. (Herndon, Ash and Pollin, "
              "PERI working paper 322, April 15, 2013, footnote 5)", brief="rows 30 to 44 instead of 30 to 49",
        agrees=True)
    put("pub.rr_growth", [2.2, -0.1], "% per year", "average real GDP growth above 90% debt/GDP: corrected, published",
        source="https://peri.umass.edu/images/WP322.pdf", status=P,
        quote="the average real GDP growth rate for countries carrying a public-debt-to-GDP ratio of over 90 percent is "
              "actually 2.2 percent, not −0.1 percent as published in Reinhart and Rogoff. (abstract)", brief=[2.2, -0.1])
    put("pub.rr_spreadsheet_share", -0.3, "percentage points", "the part of the gap due to the spreadsheet error with other errors",
        source="https://peri.umass.edu/images/WP322.pdf", status=P,
        quote="This spreadsheet error, compounded with other errors, is responsible for a −0.3 percentage-point error in "
              "RR’s published average real GDP growth in the highest public debt/GDP category.")
    put("pub.rr_years", "2010 (Reinhart and Rogoff 2010a, 2010b); critique April 15, 2013", "text", "years of the row",
        source="https://peri.umass.edu/images/WP322.pdf", status=P,
        quote="We replicate Reinhart and Rogoff (2010a and 2010b) ... April 15, 2013", brief="2010, found in 2013", agrees=True)
    put("pub.noaa_citation", "Dr. Xin Lan, NOAA/GML (gml.noaa.gov/ccgg/trends/) and Dr. Ralph Keeling, Scripps Institution "
        "of Oceanography (scrippsco2.ucsd.edu/).", "text", "how to reference the trends page",
        source="https://gml.noaa.gov/ccgg/trends/data.html", status=P,
        quote="Dr. Xin Lan, NOAA/GML (gml.noaa.gov/ccgg/trends/) and Dr. Ralph Keeling, Scripps Institution of Oceanography (scrippsco2.ucsd.edu/).")
    put("pub.nsidc_terms", "As a condition of using these data, you must cite the use of this data set.", "text",
        "NSIDC terms of use for G02135 v4", source="https://nsidc.org/data/g02135/versions/4", status=P,
        quote="As a condition of using these data, you must cite the use of this data set.")
    put("pub.nsidc_version", "Sea Ice Index, Version 4 (G02135), DOI 10.7265/a98x-0f50", "text", "data set and version",
        source="https://nsidc.org/data/g02135/versions/4", status=P,
        quote="Fetterer, F., Knowles, K., Meier, W. N., Savoie, M., Windnagel, A. K. & Stafford, T. (2025). Sea Ice Index. "
              "(G02135, Version 4). [Data Set]. Boulder, Colorado USA. National Snow and Ice Data Center. "
              "https://doi.org/10.7265/a98x-0f50", brief="v4.0", agrees=True)
    put("pub.uproot_pypi", "5.7.9; BSD-3-Clause; requires Python >=3.10; needs awkward>=2.8.2, cramjam>=2.5.0, "
        "fsspec!=2026.2.0, numpy, packaging, xxhash", "text", "PyPI JSON of uproot (not conda-forge)",
        source="https://pypi.org/pypi/uproot/json", status=P,
        quote="info.version 5.7.9; info.requires_dist ['awkward>=2.8.2', 'cramjam>=2.5.0', 'fsspec!=2026.2.0', 'numpy', "
              "'packaging', 'xxhash', ...extras]")
    put("pub.uproot_conda_forge", "5.7.9 (noarch); depends on python >=3.10, awkward >=2.4.6, cramjam >=2.5.0, "
        "python-xxhash, numpy, fsspec !=2026.2.0, packaging, typing_extensions >=4.1.0", "text",
        "version and dependencies on conda-forge (api.anaconda.org, latest_version and its file's depends)",
        source="https://api.anaconda.org/package/conda-forge/uproot", status=P,
        quote="latest_version 5.7.9; noarch/uproot-5.7.9-pyhc364b38_0.conda depends ['python >=3.10', 'awkward >=2.4.6', "
              "'cramjam >=2.5.0', 'python-xxhash', 'numpy', 'fsspec !=2026.2.0', 'packaging', 'typing_extensions >=4.1.0']")
    put("conda.python_only_env", "23 packages, python 3.14.11 and pip 26.3.1 among them", "text",
        "micromamba 2.3.3 create --dry-run -c conda-forge --override-channels python=3.14 (linux-64)",
        source="local run", status="computed")
    put("conda.uproot_adds", "21 packages, 29.5 MB to download (linux-64): uproot 5.7.9, awkward 2.15.1, awkward-cpp, "
        "cramjam, fsspec, numpy 2.5.5, packaging, python-xxhash, xxhash, typing_extensions, importlib-metadata, zipp, "
        "lazy-importer, libblas, libcblas, liblapack, libopenblas, libgfortran, libgfortran5, libstdcxx, "
        "_x86_64-microarch-level", "text",
        "the same dry run with uproot added, minus the Python-only list; sizes of the added packages summed",
        source="local run", status="computed")
    # recorded by hand on 22 December 2026: conda 26.11.0 and Python in a folder laid out as Miniforge lays
    # out its own (channel conda-forge only), zsh 5.9, linux-64; the folder cut to …
    REC = "recorded run, 22 December 2026 (conda 26.11.0, zsh 5.9, linux-64)"
    put("conda.path_base", ["…/bin", "…/condabin", "/usr/local/bin"], "first lines",
        "echo $PATH | tr ':' '\\n' in (base)", source=REC, status="recorded")
    put("conda.path_analysis", ["…/envs/analysis/bin", "…/condabin", "/usr/local/bin"], "first lines",
        "the same after conda activate analysis: base's bin is replaced, the rest stays", source=REC, status="recorded")
    put("conda.type_python", ["python is …/bin/python", "python is …/envs/analysis/bin/python"], "output",
        "type python in (base) and in (analysis)", source=REC, status="recorded")
    put("conda.machine_imports_adds", 115, "packages",
        "conda install numpy pandas matplotlib in an environment of Python 3.14 alone: 23 packages before, 138 after; "
        "numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2; the three imports then run", source=REC, status="recorded")
    put("conda.export_from_history", {"before": ["python=3.14"], "after": ["python=3.14", "pandas", "numpy", "matplotlib"]},
        "dependencies", "conda env export --from-history before and after that install, in the order printed",
        source=REC, status="recorded")
    put("cern.nanoaod_uproot", "uproot named", "text", "CMS's getting-started page for NanoAOD names uproot",
        source="https://opendata.cern.ch/docs/cms-getting-started-nanoaod", status=P,
        quote="... interpreting ROOT file formats are found in the Scikit-HEP project (particularly uproot and awkward).")
    for rid, val, quote in [
        ("6004", {"title": "/DoubleMuParked/Run2012B-22Jan2013-v1/AOD", "doi": "10.7483/OPENDATA.CMS.YLIC.86ZZ",
                  "events": 29308627, "files": 2279, "bytes": 8650555403090, "licence": "CC0-1.0",
                  "release": "CMSSW_5_3_7_patch5", "analysis_release": "CMSSW_5_3_32",
                  "container": "cmssw_5_3_32-slc6_amd64_gcc472"},
         "date_created 2012, published 2017, 8TeV pp; distribution number_events 29308627, number_files 2279, size "
         "8650555403090; license CC0-1.0; methodology 'Step: RECO Release: CMSSW_5_3_7_patch5 Global tag: FT_R_53_V18::All'; "
         "system_details release CMSSW_5_3_32, global_tag FT53_V21A_AN6, container_images "
         "docker.io/cmsopendata/cmssw_5_3_32-slc6_amd64_gcc472:latest"),
        ("30522", {"title": "/DoubleMuon/Run2016G-UL2016_MiniAODv2_NanoAODv9-v2/NANOAOD",
                   "doi": "10.7483/OPENDATA.CMS.ZQS3.LGLP", "events": 45235604, "files": 29, "bytes": 42213844893,
                   "licence": "CC0-1.0", "release": "CMSSW_10_6_26"},
         "date_created 2016, published 2024, 13TeV pp; number_events 45235604, number_files 29, size 42213844893; "
         "license CC0-1.0; methodology 'Step NANO Release: CMSSW_10_6_26 Global tag: 106X_dataRun2_v35'; system_details: "
         "'NANOAOD datasets are in the ROOT tree format and their analysis does not require the use of CMSSW or CMS open "
         "data environments. They can be analysed with common ROOT and Python tools.'"),
    ]:
        put(f"cern.record_{rid}", val, "record fields", "CMS Open Data record " + rid,
            source=f"https://opendata.cern.ch/api/records/{rid}", status=P, quote=quote, brief=val)


# ------------------------------------------------------------------ output
def fmt(v):
    if isinstance(v, (dict, list)):
        s = json.dumps(v, ensure_ascii=False)
    elif v is None:
        s = "—"
    else:
        s = str(v)
    s = s.replace("|", "\\|").replace("\n", " ⏎ ")
    return s if len(s) <= 260 else s[:257] + "…"


def write_md():
    L = []
    L.append("# P4 · Python and Environments: the numbers")
    L.append("")
    L.append(f"Checked {CHECKED_ON}. Written by `figures/src/data2027/p4_04_python_and_environments.py` "
             "(run with `~/micromamba/envs/figures/bin/python -I`); the same numbers are in "
             "`lectures/content/data2027/p4.json`, the demo table in `lectures/content/data2027/p4_co2.json`, the "
             "tracebacks of the demo in `lectures/content/data2027/p4_tracebacks.json`. "
             "Do not edit by hand: rerun the script.")
    L.append("")
    L.append("Status: `computed` = from the cached file or a run of the code in this session's Python; "
             "`published` = from the page named, opened today, with the line quoted in the JSON; "
             "`recorded` = copied by the script from a run written down in the repository (the file named); "
             "`UNVERIFIED` = the source did not answer or does not state it (reason in the JSON's `quote`).")
    L.append("")
    L.append("## Data sets")
    L.append("")
    L.append("| Name | Address | Licence / terms (the source's own words) | Bytes | Rows | SHA-256 |")
    L.append("|--|--|--|--|--|--|")
    rows_of = {"co2_mm_mlo": f"{NUMBERS['co2.lines']['value']} lines: {NUMBERS['co2.hash_lines']['value']} `#`, 1 header, "
                             f"{NUMBERS['co2.rows']['value']} months",
               "n_12_extent": f"1 header, {NUMBERS['ice.rows']['value']} Decembers",
               "ch4_mm_gl": f"{NUMBERS['ch4.hash_lines']['value']} `#`, 1 header, 1 blank, {NUMBERS['ch4.rows']['value']} months"}
    for name, (url, fname, h, nb, lic) in SOURCES.items():
        L.append(f"| `{fname}` | {url} | {lic.replace('|', '/')} | {nb} | {rows_of[name]} | `{h}` |")
    L.append("| CMS Open Data records 6004, 30522 | https://opendata.cern.ch/api/records/6004 , /30522 | "
             "CC0-1.0 (each record's `license`) | — | — | — |")
    L.append("")
    L.append("Cache: `~/claude_sessions/data-cache/course2027/p4/2026-12-21/` (outside the repository). "
             "The fetch of 17 Dec 2026 (File Creation 19 Nov 2026: 40 `#` lines, 824 months, SHA-256 "
             "`163cadae…5549d16`) stays in `p4/`; NOAA's file of 16 Dec 2026 adds November 2026, one `#` line, "
             "and revises some monthly means in the second decimal.")
    L.append("")
    L.append("## Every number")
    L.append("")
    L.append("| Name | Value | Unit | Status | From | How |")
    L.append("|--|--|--|--|--|--|")
    for k, e in NUMBERS.items():
        src = e["source"]
        src = next((f"`{f}`" for (u, f, *_r) in SOURCES.values() if u == src), src)
        L.append(f"| `{k}` | {fmt(e['value'])} | {e['unit']} | {e['status']} | {src} | {fmt(e['how'])} |")
    L.append("")
    L.append("## Disagrees with the brief")
    L.append("")
    L.append("Each number whose value here differs from the brief's (or that could not be checked):")
    L.append("")
    L.append("| Name | Here | Brief | Note |")
    L.append("|--|--|--|--|")
    for k, e in NUMBERS.items():
        if "brief" in e and not e["agrees"]:
            L.append(f"| `{k}` | {fmt(e['value'])} | {fmt(e['brief'])} | {NOTES.get(k, e['status'])} |")
    L.append("")
    L.append("## Notes")
    L.append("")
    for n in GENERAL_NOTES:
        L.append(f"- {n}")
    L.append("")
    MD_OUT.parent.mkdir(parents=True, exist_ok=True)
    MD_OUT.write_text("\n".join(L), encoding="utf-8")


NOTES: dict[str, str] = {}
GENERAL_NOTES: list[str] = []


def annotate():
    """Notes on disagreements; written from the computed values, not assumed."""
    e = NUMBERS["py.s12"]
    if not e["agrees"]:
        NOTES["py.s12"] = ("`print(highest - first)` prints the float as it is; the slide's comment `# 116.63` "
                           "needs `round(highest - first, 2)` (prints " + NUMBERS["py.s12_round"]["value"] + ").")
    e = NUMBERS["py.s22"]
    if not e["agrees"]:
        NOTES["py.s22"] = "the brief's two lines compared as one text; see `co2.mean_1959_sum_repr`."
    for k in ("py.s13", "py.s14", "py.s15_step2", "py.s16", "py.s18", "py.s23_step1", "py.s23_step2",
              "py.seminar_part1", "run.cycle_py", "run.sdev_dictreader"):
        if not NUMBERS[k]["agrees"]:
            NOTES[k] = "a run prints this; the slide's comment must follow the run."
    NOTES["pub.quote_sicp_year"] = ("the preface page opened today shows no year; Wikipedia (read 21 Dec 2026) says "
                                    "MIT Press published the first edition in 1984; the deck names the book and its "
                                    "first edition's preface, no year.")
    NOTES["pub.hgnc_renamed"] = ("UNVERIFIED: 27 comes only from The Verge's search snippet ('some 27'); the article "
                                 "could not be opened and HGNC's paper was not read.")
    if not NUMBERS["co2.rise_six_decades"]["agrees"]:
        NOTES["co2.rise_six_decades"] = ("the brief subtracted the unrounded means (12.21 from 1969); the deck subtracts "
                                         "the printed two-decimal means, 336.84 − 324.62 = 12.22 "
                                         "(`co2.rise_six_decades_unrounded_means` keeps the other).")
    NOTES["ch4.first_last"] = "the brief gives no last month; here the last row is " + str(NUMBERS["ch4.first_last"]["value"][1])
    GENERAL_NOTES.extend([
        "Reinhart-Rogoff: the brief's row puts \"2.2%, not −0.1%\" beside \"a mean over rows 30 to 44 instead of 30 "
        "to 49\". The paper says the 2.2% is the result of correcting all three problems (coding error, excluded "
        "years, weighting); the spreadsheet error, \"compounded with other errors\", accounts for −0.3 percentage "
        "point of it. The row should not read as if the row range alone moved −0.1% to 2.2%.",
        "PHE: the statement of 4 October 2020 names \"the maximum file size\", not Excel; the .xls limit of 65 536 "
        "rows as the cause is from the press (The Register, 5 October 2020, quoted).",
        "Slide 3 note \"since the 2022 eruption seven months come from Maunakea\": the header says December 2022 to "
        "4 July 2023, i.e. seven full months (December to June) and four days of July.",
        "CH₄ fallback: the header says \"A default value (-9.9) indicates the uncertainty has not yet been calculated\", "
        "while the rows hold `-9.99`; the seminar page should quote the rows, not the header.",
        "`sum()` against the loop (slide 22): Python 3.12+ adds floats in `sum` with compensation, so `sum` and the "
        "loop can differ in the last digit; both values are recorded.",
        "The machine check's straight line: \"about 16 ppm per decade (first to last row: 16.18)\"; the least-squares "
        "line through all months is recorded beside it (`co2.line_least_squares_per_decade`).",
        "Paths: this script and JSON follow the task (`figures/src/data2027/`, `lectures/content/data2027/p4.json`, "
        "`p4_co2.json`), not the brief's `figures/src/p04_data.py` → `public/data/p04_co2.json`; the build decides "
        "which one the deck reads.",
        "uproot on conda-forge and the dry runs: read and run on 21 Dec 2026 (api.anaconda.org; micromamba 2.3.3 "
        "on linux-64, conda-forge only); the counts differ on macOS and Windows.",
        "Machine check, slide 46: the module is NumPy. The recorded run (seminar page, section 7) stops on line 2, "
        "`import numpy as np`; pandas and Matplotlib are that script's other imports (lecture page, run 1). The brief "
        "had expected pandas before any run was made.",
    ])


def main() -> int:
    paths = fetch_all()
    rows, table = co2_numbers(paths["co2_mm_mlo"])
    python_numbers()
    tracebacks = exit_numbers(paths["co2_mm_mlo"])
    seaice_numbers(paths["n_12_extent"])
    ch4_numbers(paths["ch4_mm_gl"])
    published_numbers()
    traceback_fixes(tracebacks["2"])
    demo_numbers()
    annotate()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    about = {"_about": {"deck": "04-python-and-environments", "checked_on": CHECKED_ON,
                        "script": "figures/src/data2027/p4_04_python_and_environments.py",
                        "cache": "~/claude_sessions/data-cache/course2027/p4",
                        "python": NUMBERS["python.version"]["value"],
                        "sources": {k: {"address": v[0], "file": v[1], "sha256": v[2], "bytes": v[3], "terms": v[4]}
                                    for k, v in SOURCES.items()}}}
    JSON_OUT.write_text(json.dumps({**about, **NUMBERS}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    TABLE_OUT.write_text(json.dumps(table, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    TRACEBACKS_OUT.write_text(json.dumps(tracebacks, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    SEARCH_OUT.write_text(json.dumps(DEMO_TABLES["search"], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    PLUS_OUT.write_text(json.dumps(DEMO_TABLES["plus"], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    write_md()
    bad = [k for k, e in NUMBERS.items() if "brief" in e and not e["agrees"]]
    print(f"{len(NUMBERS)} numbers; {len(bad)} differ from the brief or are unverified:")
    for k in bad:
        print(f"  {k}: here {NUMBERS[k]['value']!r}, brief {NUMBERS[k]['brief']!r}")
    for p in (JSON_OUT, TABLE_OUT, TRACEBACKS_OUT, SEARCH_OUT, PLUS_OUT, MD_OUT):
        print(f"{p.relative_to(ROOT_DIR)}: {p.stat().st_size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
