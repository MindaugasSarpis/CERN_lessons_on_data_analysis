"""Every number of week P2 (02-inside-a-computer), computed from its files.

Brief: docs/superpowers/specs/2027-briefs/P2-02-inside-a-computer.md.
Report: docs/research/2027/P2-numbers.md.

Files (read from the cache outside the repository; fetched when missing; each
checked against the SHA-256 recorded below):

- MasterclassData.root, CERN Open Data record 401 (LHCb, CC0 1.0),
  https://opendata.cern.ch/record/401/files/MasterclassData.root
- D0_KPi.csv, its four filled columns as text, written by
  lectures/workbook/docs/data/root_to_csv.py (read from the repository; this
  script also rebuilds it from the ROOT file and compares byte for byte)
- LH000026730.csv, NOAA GHCN-Daily, Vilnius, by-station file (the seminar),
  https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv
  (the file grows: the hash pins the copy of 17 Dec 2026)

The ROOT file is read by a small reader written here (the file's key list,
zlib baskets, the TTree header), because the canonical env `figures` has no
uproot; every number it gives was compared once with uproot 5.7.7.

Writes, in lectures/content/data2027/:

- p2.json               name -> {value, unit, how} (+ source, quote, read for
                        published numbers)
- p02_sizes.json        RowsTimesBytes: predicted and measured sizes
- p02_row.json          FetchExecute: the byte lengths of the first eight rows
- p02_transistors.json  LogAxes: the nine chips, with their sources
- p02_memory.json       MemoryScale: the levels, their times and sizes
- p02_adder.json        GateAdder: the width, the three sums and what they give
- p02_floats.json       FloatBits: the four numbers and what a float32 keeps
- p02_seek.json         SeekRow: where rows 1, 8, 1000 and 91 583 start

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p2_02_inside_a_computer.py

Deterministic: the same bytes on every run (the Python sizes depend on the
interpreter; the script records its version and checks 64-bit CPython 3.14).
"""
import array
import gzip
import hashlib
import io
import json
import math
import struct
import sys
import urllib.request
import zipfile
import zlib
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[3]
CACHE = Path.home() / "claude_sessions" / "data-cache" / "course2027" / "p2"
OUT = REPO / "lectures" / "content" / "data2027"

ROOT_URL = "https://opendata.cern.ch/record/401/files/MasterclassData.root"
ROOT_SHA = "8694a2ed518472b02994629154de3077fdff4aef1065691fa13ae9f6b23b039b"
CSV_PATH = REPO / "lectures" / "workbook" / "docs" / "data" / "D0_KPi.csv"
CSV_SHA = "25c3c97299ea844f27308fde20a00ecaa87580868f3c767d7ade5621c1505136"
GHCN_URL = ("https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/"
            "access/LH000026730.csv")
GHCN_SHA = "961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071"

N = {}  # name -> entry


def put(name, value, unit, how, **extra):
    assert name not in N, name
    N[name] = {"value": value, "unit": unit, "how": how, **extra}


def r(x, nd):
    """Round for the JSON (keeps it stable across platforms)."""
    return float(f"{x:.{nd}f}")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def fetch(url, path, sha):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "course-data-fetch/1.0"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            path.write_bytes(resp.read())
    data = path.read_bytes()
    got = sha256(data)
    if got != sha:
        sys.exit(f"{path}: sha256 {got}, expected {sha}")
    return data


# ---------------------------------------------------------------- ROOT reader

def tstring(buf, o):
    n = buf[o]
    o += 1
    if n == 255:
        n = struct.unpack_from(">i", buf, o)[0]
        o += 4
    return buf[o:o + n].decode("latin-1"), o + n


def read_keys(b):
    """The file header and every key record from fBEGIN to fEND."""
    version, begin = struct.unpack_from(">ii", b, 4)
    assert version < 1000000, "small-file header expected"
    (end, seek_free, nbytes_free, nfree, nbytes_name, units, compress,
     seek_info, nbytes_info) = struct.unpack_from(">iiiiiBiii", b, 12)
    head = dict(magic=b[:4].decode(), version=version, begin=begin, end=end,
                compress=compress)
    keys, pos = [], begin
    while pos < end:
        nbytes = struct.unpack_from(">i", b, pos)[0]
        if nbytes < 0:                     # a free gap
            keys.append(dict(cls="(gap)", name="", nbytes=-nbytes, pos=pos))
            pos += -nbytes
            continue
        kver, objlen, _datime, keylen, cycle = struct.unpack_from(">hiIhh", b, pos + 4)
        o = pos + 18 + (16 if kver > 1000 else 8)
        cls, o = tstring(b, o)
        name, o = tstring(b, o)
        _title, o = tstring(b, o)
        k = dict(cls=cls, name=name, nbytes=nbytes, pos=pos, objlen=objlen,
                 keylen=keylen, cycle=cycle)
        if cls == "TBasket":
            (_bver, _bufsize, nevbufsize, nevbuf, last,
             _flag) = struct.unpack_from(">hiiiib", b, o)
            k.update(nevbufsize=nevbufsize, nevbuf=nevbuf, last=last)
        keys.append(k)
        pos += nbytes
    assert pos == end == len(b)
    return head, keys


def payload(b, k):
    raw = b[k["pos"] + k["keylen"]:k["pos"] + k["nbytes"]]
    if len(raw) == k["objlen"]:
        return raw
    out, o = bytearray(), 0
    while o < len(raw):                    # ROOT blocks: 9-byte header + zlib
        assert raw[o:o + 2] == b"ZL", raw[o:o + 2]
        c = raw[o + 3] | raw[o + 4] << 8 | raw[o + 5] << 16
        out += zlib.decompress(raw[o + 9:o + 9 + c])
        o += 9 + c
    assert len(out) == k["objlen"]
    return bytes(out)


def ttree_header(blob):
    """fEntries, fTotBytes, fZipBytes and the sizes of fBranches and fLeaves
    from a TTree of class version 19 (ROOT 5.30), as ROOT wrote them."""
    o = 0

    def rd(fmt):
        nonlocal o
        v = struct.unpack_from(fmt, blob, o)
        o += struct.calcsize(fmt)
        return v

    def bcv():
        bc, v = rd(">Ih")
        return bc & ~0x40000000, v

    assert bcv()[1] == 19                  # TTree
    bcv(); rd(">hII")                      # TNamed, TObject
    for _ in range(2):                     # fName, fTitle
        n = blob[o]; o += 1 + n
    for fmt in (">hhh", ">hh", ">hhf"):    # TAttLine, TAttFill, TAttMarker
        bcv(); rd(fmt)
    entries, totbytes, zipbytes, _saved, _flushed = rd(">qqqqq")
    rd(">d"); rd(">iiiii"); rd(">qqqqqq")
    o += 2                                 # two empty cluster arrays
    arrays = []
    for _ in range(2):                     # fBranches, fLeaves
        start = o
        bc, ver = bcv()
        assert ver == 3                    # TObjArray
        rd(">hII")
        n = blob[o]; o += 1 + n
        nobj, _lower = rd(">ii")
        arrays.append(nobj)
        o = start + 4 + bc
    return dict(entries=entries, totbytes=totbytes, zipbytes=zipbytes,
                branches=arrays[0], leaves=arrays[1])


# ---------------------------------------------------------------- the files

root = fetch(ROOT_URL, CACHE / "MasterclassData.root", ROOT_SHA)
csv = CSV_PATH.read_bytes()
assert sha256(csv) == CSV_SHA
ghcn = fetch(GHCN_URL, CACHE / "LH000026730.csv", GHCN_SHA)

head, keys = read_keys(root)
baskets = [k for k in keys if k["cls"] == "TBasket"]
trees = sorted((k for k in keys if k["cls"] == "TTree"), key=lambda k: k["cycle"])
tree = ttree_header(payload(root, trees[-1]))

BRANCH = {"M": "D0_MM", "PT": "D0_PT", "TAU": "D0_TAU", "IPCHI2": "D0_MINIPCHI2"}
values = defaultdict(list)
for k in baskets:                          # file order = entry order (checked below)
    data = payload(root, k)
    assert k["nevbufsize"] == 4 and k["last"] - k["keylen"] == k["objlen"]
    values[k["name"]].append(np.frombuffer(data[:k["nevbuf"] * 4], ">f4"))
col32 = {c: np.concatenate(values[br]) for c, br in BRANCH.items()}
assert set(values) == set(BRANCH.values())

# The CSV rebuilt from the ROOT file, as root_to_csv.py writes it.
rebuilt = ",".join(BRANCH) + "\n" + "".join(
    ",".join(str(col32[c][i]) for c in BRANCH) + "\n" for i in range(tree["entries"]))
assert rebuilt.encode() == csv, "the CSV is not the ROOT file's text"

lines = csv.split(b"\n")
assert lines[-1] == b""
header, rows = lines[0], lines[1:-1]
n_rows = len(rows)
row_bytes = [len(x) + 1 for x in rows]
text_cols = list(zip(*(x.split(b",") for x in rows)))
M_text = [v.decode() for v in text_cols[0]]

# ---------------------------------------------------------------- data card

put("rows", n_rows, "rows", "data lines of D0_KPi.csv; = fEntries of DecayTree")
put("values", n_rows * 4, "values", "rows x 4 columns")
put("root_entries", tree["entries"], "entries", "fEntries in the TTree header of DecayTree;3")
put("root_branches", tree["branches"], "branches",
    "size of the TObjArray fBranches as ROOT wrote it in DecayTree;3 (fLeaves also "
    f"{tree['leaves']}); uproot 5.7.7 counts the same")
put("root_branches_filled", len(values), "branches", "branches that own baskets (TBasket keys)")
put("root_branches_empty", tree["branches"] - len(values), "branches", "declared minus filled")
put("root_filled_branch_names", sorted(values), "", "names of the TBasket keys")
put("root_tree_cycles", len(trees), "copies", "TTree keys named DecayTree (cycles 1, 2, 3); "
    f"sizes on disk {[k['nbytes'] for k in trees]} bytes")
put("root_writer_version", head["version"], "", "fVersion of the file header: ROOT 5.30/00")
put("root_compress", head["compress"], "", "fCompress of the file header (zlib, level 1)")
put("root_first_bytes", head["magic"], "", "the first four bytes of the file")
put("tau_minus100_rows", sum(v == b"-100.0" for v in text_cols[2]), "rows",
    "rows whose TAU text is -100.0")
put("tau_minus100_rows_float", int((col32["TAU"] == -100.0).sum()), "rows",
    "float32 values of D0_TAU equal to -100")
put("first_row_text", rows[0].decode(), "", "first data line of the CSV")
put("header_text", header.decode(), "", "first line of the CSV")
put("csv_equals_root_text", True, "", "the CSV rebuilt from the ROOT baskets (str of each "
    "float32, root_to_csv.py's rule) equals the file byte for byte: all 366 332 values, row order")

# ---------------------------------------------------------------- CSV sizes

put("csv_bytes", len(csv), "bytes", "length of D0_KPi.csv")
put("csv_line_ends", csv.count(b"\n"), "LF", "count of 0x0A")
put("csv_cr", csv.count(b"\r"), "CR", "count of 0x0D")
put("csv_header_bytes", len(header) + 1, "bytes", "header line with its line end")
put("row_bytes_mean", r((len(csv) - len(header) - 1) / n_rows, 2), "bytes",
    "(file - header) / rows, line end included")
put("row_bytes_min", min(row_bytes), "bytes", "shortest data line + 1")
put("row_bytes_max", max(row_bytes), "bytes", "longest data line + 1")
first = rows[0].split(b",")
put("first_row_bytes", row_bytes[0], "bytes", "first data line + line end")
put("first_row_field_chars", [len(f) for f in first], "characters", "M, PT, TAU, IPCHI2")
eight = row_bytes[:8]
put("first8_row_bytes", eight, "bytes", "first eight data lines, line end included")
run = list(np.cumsum(eight).tolist())
put("first8_running_sums", run, "bytes", "running sums of the eight")
put("eight_times_43", 8 * row_bytes[0], "bytes", "8 x first row")
mlen = Counter(len(v) for v in M_text)
put("M_text_length_counts", {str(k): mlen[k] for k in sorted(mlen, reverse=True)}, "rows",
    "rows by the number of characters of M")
pred_text = n_rows * row_bytes[0]
put("predicted_text_bytes", pred_text, "bytes", "rows x 43 (the first row)")
put("measured_vs_predicted_pct", r(100 * (len(csv) - pred_text) / pred_text, 2), "%",
    "(measured - predicted) / predicted")
# A second estimate from the first eight rows, and what no row can pass.
put("mean_of_first8", sum(eight) / 8, "bytes", "340 / 8")
pred8 = n_rows * sum(eight) / 8
put("predicted_text_first8", round(pred8 + 1e-9), "bytes", "rows x 42.5 = 3 892 277.5")
put("predicted_first8_vs_measured_pct", r(100 * (pred8 - len(csv)) / len(csv), 2), "%", "(predicted - measured) / measured")
put("predicted_first_vs_measured_pct", r(100 * (pred_text - len(csv)) / len(csv), 2), "%", "the same with 43")
put("predicted_text_bounds", [n_rows * min(row_bytes), n_rows * max(row_bytes)], "bytes", "rows x 32 and x 48")
assert n_rows * min(row_bytes) < len(csv) < n_rows * max(row_bytes)
pred_f32 = n_rows * 4 * 4
put("predicted_float32_bytes", pred_f32, "bytes", "rows x 4 values x 4 bytes")
gz = gzip.compress(csv, compresslevel=6, mtime=0)
put("csv_gzip6_bytes", len(gz), "bytes", "gzip.compress(level 6, mtime 0, no file name)")
zbuf = io.BytesIO()
with zipfile.ZipFile(zbuf, "w", zipfile.ZIP_DEFLATED) as zf:
    zi = zipfile.ZipInfo("D0_KPi.csv", date_time=(2026, 12, 17, 0, 0, 0))
    zi.compress_type = zipfile.ZIP_DEFLATED
    zf.writestr(zi, csv)
put("csv_zipfile_bytes", len(zbuf.getvalue()), "bytes",
    "Python zipfile, ZIP_DEFLATED (level 6), one member D0_KPi.csv")

# ---------------------------------------------------------------- ROOT sizes

put("root_bytes", len(root), "bytes", "length of MasterclassData.root")
per = {}
for c, br in BRANCH.items():
    ks = [k for k in baskets if k["name"] == br]
    per[br] = dict(baskets=len(ks), on_disk=sum(k["nbytes"] for k in ks),
                   values=sum(k["objlen"] for k in ks), key_headers=sum(k["keylen"] for k in ks))
put("root_column_bytes", {br: v["on_disk"] for br, v in per.items()}, "bytes",
    "sum of Nbytes of each branch's TBasket keys (4 baskets each), as on disk")
cols_disk = sum(v["on_disk"] for v in per.values())
put("root_columns_total", cols_disk, "bytes", "sum of the four; = fZipBytes "
    f"{tree['zipbytes']} in the TTree header")
put("root_description_bytes", len(root) - cols_disk, "bytes", "file minus the baskets")
desc = Counter()
desc["file header"] = head["begin"]
for k in keys:
    if k["cls"] != "TBasket":
        desc[f"{k['cls']} {k['name']}"] += k["nbytes"]
put("root_description_parts", dict(sorted(desc.items())), "bytes",
    "the non-basket bytes: file header, three TFile records (directory, keys list, "
    "free list), three cycles of the TTree header, StreamerInfo")
unc_vals = sum(v["values"] for v in per.values())
unc_hdr = sum(v["key_headers"] for v in per.values())
put("root_uncompressed_values", unc_vals, "bytes", "sum of ObjLen of the baskets")
put("root_uncompressed_key_headers", unc_hdr, "bytes", "sum of KeyLen of the baskets")
put("root_uncompressed_total", unc_vals + unc_hdr, "bytes",
    f"values + key headers; = fTotBytes {tree['totbytes']} in the TTree header")
put("root_column_share_pct", {br: r(100 * v["on_disk"] / v["values"], 1)
                              for br, v in per.items()}, "%", "on disk / 366 332")
nval = n_rows * 4
put("bytes_per_value", {"text": r(len(csv) / nval, 2), "text_gzip": r(len(gz) / nval, 2),
                        "float32": r(pred_f32 / nval, 2), "root": r(len(root) / nval, 2)},
    "bytes", "size / 366 332 values")
put("ratio_csv_root", r(len(csv) / len(root), 3), "", "csv / root")
put("ratio_csv_gzip", r(len(csv) / len(gz), 3), "", "csv / gzip")
put("gzip_minus_float32", len(gz) - pred_f32, "bytes", "gzipped text - four float32 columns")

# ---------------------------------------------------------------- one value in bits

m0 = col32["M"][0]
put("mass0_text_hex", " ".join(f"{c:02X}" for c in first[0]), "", "the 8 bytes of '1880.649'")
put("point_hex_value", 0x2E, "", "2E = 2 x 16 + 14")
m0_be = struct.pack(">f", float(m0))
put("mass0_float32_hex", " ".join(f"{c:02X}" for c in m0_be), "",
    "big-endian bytes (as in the ROOT basket)")
put("mass0_float32_bits", " ".join(f"{c:08b}" for c in m0_be), "", "the 32 bits")
put("mass0_stored_exact", str(Fraction(float(m0))), "", "exact value of the float32 as a fraction")
put("mass0_stored_decimal", f"{float(m0):.13f}".rstrip("0"), "", "exact decimal")
u = int.from_bytes(m0_be, "big")
nxt = struct.unpack(">f", (u + 1).to_bytes(4, "big"))[0]
put("mass0_step", float(nxt) - float(m0), "", "next float32 minus the stored value")
put("mass0_littleendian_hex", " ".join(f"{c:02X}" for c in struct.pack("<f", float(m0))), "",
    "the same float in little-endian order (x86, Apple silicon)")
put("this_machine_byteorder", sys.byteorder, "", "sys.byteorder")
e = math.floor(math.log2(1880.649))
put("mass0_power_of_two", e, "", "largest 2^k not above 1880.649")
put("mass0_digits", r(1880.649 / 2 ** e, 7), "", "1880.649 / 1024")
frac_bits = f"{u & 0x7FFFFF:023b}"
put("mass0_mantissa_bits", frac_bits, "", "the 23 stored digit bits")
put("mass0_binary_digits", "1." + frac_bits, "", "the 24 binary digits, leading 1 added")
put("mass0_exponent_field", f"{(u >> 23) & 0xFF:08b}", "", "8 power bits; value "
    f"{(u >> 23) & 0xFF} = {e} + 127")
row0 = b"".join(struct.pack(">f", float(col32[c][0])) for c in BRANCH)
put("row0_float32_hex", " ".join(f"{c:02X}" for c in row0), "", "the first row, 16 bytes")
put("tau0_text", first[2].decode(), "", "first row's TAU")
put("tau0_sci", r(float(first[2]) * 1e4, 7), "x 10^-4", "TAU x 10^4")
put("mass0_decimal_sci", r(1880.649 / 1000, 6), "x 10^3", "1880.649 / 1000")


def f32(x):
    return np.float32(x)


def f32_hex(x):
    return " ".join(f"{c:02X}" for c in struct.pack(">f", float(f32(x))))


def f32_step(x):
    u = int.from_bytes(struct.pack(">f", float(f32(abs(x)))), "big")
    return struct.unpack(">f", (u + 1).to_bytes(4, "big"))[0] - float(f32(abs(x)))


put("f32_0p1_hex", f32_hex(0.1), "", "struct.pack('>f', 0.1)")
put("f32_0p1_exact", str(Fraction(float(f32(0.1)))), "", "exact fraction")
put("f32_0p1_decimal", format(Fraction(float(f32(0.1))).numerator /
                              Fraction(float(f32(0.1))).denominator, ".15g"), "", "15 digits")
put("f32_0p1_exact_decimal", "0.100000001490116119384765625", "",
    "13421773 / 2^27, written out (checked below)")
assert Fraction(13421773, 2 ** 27) == Fraction(float(f32(0.1)))
# 0.1 = 1.6 x 2^-4; the 25th significant binary digit of 1.6
sig = Fraction(1, 10) * 16                  # 1.6
digits = []
x = sig
for _ in range(30):
    d = int(x)
    digits.append(d)
    x = (x - d) * 2
put("binary_digits_1p6", "".join(map(str, digits[:1])) + "." + "".join(map(str, digits[1:30])),
    "", "1.6 in base 2, 30 digits")
put("digit25_of_0p1", digits[24], "", "25th significant binary digit (1 means round up)")
trunc = struct.unpack(">f", (int.from_bytes(struct.pack(">f", float(f32(0.1))), "big") - 1)
                      .to_bytes(4, "big"))[0]
put("f32_0p1_cut_off_hex", " ".join(f"{c:02X}" for c in struct.pack(">f", trunc)), "",
    "the float32 just below")
put("f32_0p1_cut_off", format(trunc, ".8g"), "", "its value")
put("f32_0p1_step", f32_step(0.1), "", "next float32 above minus stored")
put("f32_0p1_below", format(trunc, ".15g"), "", "the float32 just below 0.1, 15 digits")
put("f32_0p1_below_exact", "0.0999999940395355224609375", "", "13421772 / 2^27, written out (checked below)")
assert Fraction(13421772, 2 ** 27) == Fraction(float(trunc))
put("mass0_above", f"{float(nxt):.13f}".rstrip("0"), "", "the float32 just above the stored mass, exact decimal")
assert Fraction(float(nxt)) == Fraction("1880.649169921875")
put("f32_0p1_power", -4, "", "0.1 = 1.6 x 2^-4")
# The places right of the point, and the digits found by doubling (slides "Binary Places, Each
# Half of the One Before", "0.1 Has No End in Binary").
put("binary_places", {f"2^-{k}": 2.0 ** -k for k in range(1, 5)}, "", "1/2, 1/4, 1/8, 1/16")
put("binary_0p101", 1 / 2 + 1 / 8, "", "0.101 in binary = 1/2 + 1/8")
put("binary_0p11", 1 / 2 + 1 / 4, "", "0.11 in binary = 1/2 + 1/4")
put("mass0_first5_digits", "1." + frac_bits[:4], "", "the first five binary digits of 1880.649 / 1024")
put("mass0_first5_value", 1 + sum(int(b) / 2 ** (i + 1) for i, b in enumerate(frac_bits[:4])), "",
    "1 + 1/2 + 1/4 + 1/16")


def doubling(num, den, limit):
    """Digits after the binary point of num/den by doubling: rows (kept, doubled, digit,
    kept next) until nothing is left or a kept value comes back; and the index of the row
    that starts with that value (None when the digits end)."""
    x, rows, seen = Fraction(num, den), [], {}
    while x and x not in seen and len(rows) < limit:
        seen[x] = len(rows)
        d = int(2 * x)
        rows.append([float(x), float(2 * x), d, float(2 * x - d)])
        x = 2 * x - d
    return rows, seen.get(x)


ends, ends_back = doubling(5, 8, 30)
tenth, tenth_back = doubling(1, 10, 30)
assert ends_back is None and [t[2] for t in ends] == [1, 0, 1]
assert tenth_back == 1 and [t[2] for t in tenth] == [0, 0, 0, 1, 1]
put("doubling_0p625", ends, "", "rows: kept, doubled, digit, kept next; 0.625 = 0.101 in binary")
put("doubling_0p1", tenth, "", "rows: kept, doubled, digit, kept next; the fifth row keeps 0.2, "
    "which is the second row's: rows 2 to 5 (0011) repeat")
back = "0." + "0" + "0011" * 6
assert abs(sum(int(b) / 2 ** (i + 1) for i, b in enumerate(back[2:])) - 0.1) < 2 ** -24
# A float32 from 1024 to 2048 is a whole number of 8192ths.
put("mass0_whole_binary", f"{1880:b}", "", "1880 in binary")
put("mass0_places_before_point", len(f"{1880:b}"), "digits", "binary digits of 1880")
put("mass0_places_after_point", 24 - len(f"{1880:b}"), "digits", "24 - 11")
put("two_pow_13", 2 ** 13, "", "")
put("mass0_in_8192ths", str(Fraction("1880.649") * 8192), "", "1880.649 x 8192, as a fraction")
put("mass0_in_8192ths_decimal", float(Fraction("1880.649") * 8192), "", "the same")
put("mass0_in_8192ths_rounded", round(Fraction("1880.649") * 8192), "", "to the nearest whole number")
assert N["mass0_in_8192ths_rounded"]["value"] == (u & 0x7FFFFF) | 0x800000
assert Fraction(N["mass0_in_8192ths_rounded"]["value"], 8192) == Fraction(float(m0))
put("mass0_stored_minus_typed", r(float(Fraction(float(m0)) - Fraction("1880.649")), 7), "", "stored - 1880.649")
put("f32_step_above_2048", f32_step(2048.0), "", "1 / 4096: twelve places after the point")
put("tenth_in_2p27ths", float(Fraction(1, 10) * 2 ** 27), "", "0.1 x 2^27; the nearest whole number is 13 421 773")
put("f32_m100_hex", f32_hex(-100.0), "", "struct.pack('>f', -100.0)")
put("f32_m100_exact", float(f32(-100.0)) == -100.0, "", "stored exactly; 100 = 1.5625 x 2^6")
put("f32_16777217_stored", int(f32(16777217)), "", "float32(16777217)")
put("f32_step_at_2p24", f32_step(16777216.0), "", "step above 16 777 216")
put("f32_step_near_1", f32_step(1.0), "", "step above 1")
put("two_pow_24", 2 ** 24, "", "float32 keeps 24 binary digits")
put("f32_decimal_digits", r(24 * math.log10(2), 2), "digits", "24 x log10(2)")
put("f64_decimal_digits", r(53 * math.log10(2), 2), "digits", "53 x log10(2)")
put("sum_0p1_0p2", repr(0.1 + 0.2), "", "repr(0.1 + 0.2), 64-bit floats")

# ---------------------------------------------------------------- the columns

M = col32["M"].astype(np.float64)
put("M_min", float(col32["M"].min()), "MeV/c^2", "smallest float32 of M")
put("M_max", float(col32["M"].max()), "MeV/c^2", "largest float32 of M")
put("M_mean", r(float(M.mean()), 2), "MeV/c^2", "mean of M (float64 sum)")

# ---------------------------------------------------------------- integers, adders

put("bits_for_rows", math.ceil(math.log2(n_rows)), "bits", "smallest k with 2^k >= 91 583")
put("two_pow_16", 2 ** 16, "", ""); put("two_pow_17", 2 ** 17, "", "")
put("fixed_width_patterns", {k: 2 ** k for k in (8, 16, 32, 64)}, "", "2^k")
put("two_pow_64_sci", f"{2 ** 64:.2e}", "", "")
t2038 = datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(seconds=2 ** 31 - 1)
put("y2038", t2038.strftime("%Y-%m-%d %H:%M:%S UTC"), "", "1970 + (2^31 - 1) s")


def add_bits(a, b, width):
    s = a + b
    carries = sum(1 for i in range(width) if ((a ^ b ^ s) >> (i + 1)) & 1)
    return f"{s % 2 ** width:0{width}b}", s >= 2 ** width, carries


for a, b, w in ((7, 1, 4), (7, 7, 4), (15, 1, 4), (6, 3, 4), (9, 9, 4),
                (7, 1, 8), (127, 1, 8), (255, 1, 8)):
    bits, carry_out, carries = add_bits(a, b, w)
    put(f"add_{a}_{b}_in_{w}bits", {"bits": bits, "carry_out": carry_out, "carries": carries},
        "", "binary addition of fixed width")
put("signed_127_plus_1", 128 - 256, "", "10000000 read as signed")
put("xor_table", [a ^ b for a in (0, 1) for b in (0, 1)], "", "00, 01, 10, 11")
put("full_adder_1_1_1", f"{1 + 1 + 1:02b}", "", "carry, sum")
put("ask_8bit_overflow_at_297", 297 - 256, "", "297 - 256")
run_8bit = [v % 256 for v in run]
put("toy_cpu_8bit_running_sums", run_8bit, "", "the running sums modulo 256: an 8-bit register")
put("toy_cpu_8bit_final", 340 - 256, "", "340 - 256")
assert run_8bit[-1] == 84 and run_8bit[6] == 41

# ---------------------------------------------------------------- toy CPU

put("toy_cpu_instructions", 8, "", "one ADD per cell")
put("toy_cpu_ticks", 8 * 3, "ticks", "8 x (fetch, decode, execute)")
for hz, label in ((1, "1 per s"), (1000, "1000 per s"), (1e6, "1 million per s"),
                  (3e9, "3 billion per s")):
    put(f"toy_cpu_time_{int(hz)}", 24 / hz, "s", f"24 ticks at {label}")
put("all_masses_ticks", 3 * n_rows, "ticks", "91 583 x 3")
put("all_masses_ms", r(3 * n_rows / 3e9 * 1e3, 4), "ms", "ticks / 3e9")
C = 299792458
put("tick_ns", r(1 / 3e9 * 1e9, 3), "ns", "1 / 3 GHz")
put("light_per_tick_cm", r(C / 3e9 * 100, 2), "cm", "c / 3 GHz; c from CODATA (below)")
put("cells_first_masses", [str(col32["M"][i]) for i in range(4)], "MeV/c^2", "M of rows 1-4")
put("cell_of_mass_1000", 999 * 4, "byte", "(1000 - 1) x 4")
put("toy_cpu_cells", 8 + 8 + 1, "cells", "8 values, 8 ADD, 1 STOP")

# ---------------------------------------------------------------- finding row n

SEEK_ROWS = (1, 8, 1000, n_rows)
starts = np.concatenate(([0], np.cumsum(row_bytes))) + len(header) + 1   # byte where row n starts
seek = []
for n in SEEK_ROWS:
    before = int(starts[n - 1])
    assert csv[before - 1:before] == b"\n" and csv.count(b"\n", 0, before) == n
    assert csv[before:before + row_bytes[n - 1]] == rows[n - 1] + b"\n"
    seek.append({"n": n, "bytes_before": before, "line_ends": csv.count(b"\n", 0, before),
                 "row_bytes": row_bytes[n - 1], "mass": M_text[n - 1],
                 "address": (n - 1) * 4})
put("seek_bytes_before", {str(t["n"]): t["bytes_before"] for t in seek}, "bytes",
    "bytes of D0_KPi.csv before data row n (header and its line end included)")
put("seek_line_ends", {str(t["n"]): t["line_ends"] for t in seek}, "LF",
    "line ends before data row n")
put("seek_addresses", {str(t["n"]): t["address"] for t in seek}, "byte", "(n - 1) x 4")
put("seek_bytes_after_last_start", len(csv) - seek[-1]["bytes_before"], "bytes",
    "the file's size minus the start of its last row = the last row")
assert seek[-1]["bytes_before"] + seek[-1]["row_bytes"] == len(csv)
assert [t["bytes_before"] for t in seek] == [16, 313, 42858, 3926099]

# ---------------------------------------------------------------- Python memory

assert sys.implementation.name == "cpython" and sys.maxsize == 2 ** 63 - 1
assert sys.version_info[:2] == (3, 14)
PYVER = sys.version.split()[0]
masses = [float(v) for v in M_text]
put("python_version", PYVER, "", "the interpreter that measured the sizes below")
put("py_list_bytes", sys.getsizeof(masses), "bytes", "sys.getsizeof of the list built by "
    "[float(v) for v in column M]")
put("py_float_bytes", sys.getsizeof(masses[0]), "bytes", "sys.getsizeof of one float")
total = sys.getsizeof(masses) + n_rows * sys.getsizeof(masses[0])
put("py_list_total", total, "bytes", "sys.getsizeof(masses) + 91583 * sys.getsizeof(masses[0])")
put("py_list_beyond_addresses", sys.getsizeof(masses) - n_rows * 8, "bytes",
    "the list measured minus 91 583 x 8: spare room for growth and the list's own header")
put("py_list_header", sys.getsizeof([]), "bytes", "sys.getsizeof([])")
put("py_addresses_plus_items", n_rows * 8 + n_rows * sys.getsizeof(masses[0]), "bytes", "732 664 + 2 197 992")
put("py_items_bytes", n_rows * sys.getsizeof(masses[0]), "bytes", "91 583 x 24")
put("py_bytes_per_mass", r(total / n_rows, 2), "bytes", "total / rows")
put("py_list_copy_bytes", sys.getsizeof(list(masses)), "bytes", "list(masses)")
put("py_array_d_bytes", sys.getsizeof(array.array("d", masses)), "bytes", "array('d')")
put("py_array_f_bytes", sys.getsizeof(array.array("f", masses)), "bytes", "array('f')")
put("by_hand_8", n_rows * 8, "bytes", "91 583 x 8"); put("by_hand_4", n_rows * 4, "bytes", "x 4")
put("list_vs_hand", r(total / (n_rows * 8), 2), "", "measured / by hand")
put("list_vs_float32", r(total / (n_rows * 4), 2), "", "list / 366 332")
put("list_vs_root", r(total / len(root), 2), "", "list / ROOT file")
mil = [float(i) + 0.5 for i in range(10 ** 6)]
put("py_million_floats_list", sys.getsizeof(mil) + 10 ** 6 * 24, "bytes",
    "list of 10^6 floats by a comprehension + 10^6 x 24 (MCQ 6)")
put("mcq4_bytes", 2_000_000 * 5 * 4, "bytes", "2 000 000 rows x 5 x 4")

# ListArrayMemory: the first n masses as a list (built as the slides build it)
# and as array('d'), measured at each stop of the slider. A list's own size is
# its header (56 bytes) plus 8 bytes for each place it has room for; a float
# object is CPython's reference count, type and value, 8 bytes each.
LA_STOPS = [1, 2, 3, 4, 5, 6, 7, 8, 10, 100, 1000, 10_000, n_rows]
assert sys.getsizeof(1.0) == 24 and sys.getsizeof([]) == 56
LIST_ARRAY = []
for n in LA_STOPS:
    part = [float(v) for v in M_text[:n]]
    lb, ab = sys.getsizeof(part), sys.getsizeof(array.array("d", part))
    LIST_ARRAY.append({"n": n, "list_bytes": lb, "places": (lb - 56) // 8,
                       "objects_bytes": n * 24, "list_total": lb + n * 24,
                       "array_bytes": ab, "list_per_mass": r((lb + n * 24) / n, 2),
                       "array_per_mass": r(ab / n, 2)})
assert LIST_ARRAY[-1]["list_total"] == total
assert LIST_ARRAY[-1]["array_bytes"] == N["py_array_d_bytes"]["value"]
put("list_array_ratio", r(total / LIST_ARRAY[-1]["array_bytes"], 2), "", "2 998 976 / 732 744")

# ---------------------------------------------------------------- transistors

CHIPS = [  # name, year, count, source, quoted line (read 17 Dec 2026)
    ("Intel 4004", 1971, 2300, "https://www.computerhistory.org/revolution/digital-logic/12/285",
     "squeeze the 4004 microprocessor's 2,300 transistors onto a single chip"),
    ("Intel 8086", 1978, 29_000, "https://en.wikipedia.org/wiki/Transistor_count",
     "Intel 8086 (16-bit, 40-pin) 29,000 1978 Intel"),
    ("Intel 80386", 1985, 275_000, "https://en.wikipedia.org/wiki/Transistor_count",
     "Intel 80386 (32-bit, 132-pin; no cache) 275,000 1985 Intel"),
    ("Intel Pentium", 1993, 3_100_000, "https://en.wikipedia.org/wiki/Transistor_count",
     "Pentium (32-bit, 16 KB of caches) 3,100,000 1993 Intel"),
    ("Intel Pentium 4", 2000, 42_000_000, "https://en.wikipedia.org/wiki/Transistor_count",
     "Pentium 4 Willamette (32-bit, large cache) 42,000,000 2000 Intel"),
    ("Intel Core 2 Duo", 2006, 291_000_000, "https://en.wikipedia.org/wiki/Transistor_count",
     "Core 2 Duo Conroe (dual-core 64-bit, large caches) 291,000,000 2006 Intel"),
    ("Nvidia H100", 2022, 80_000_000_000,
     "https://nvidianews.nvidia.com/news/nvidia-announces-hopper-architecture-the-next-generation-of-accelerated-computing",
     "the NVIDIA H100, packed with 80 billion transistors"),
    ("Apple M2 Pro", 2023, 40_000_000_000,
     "https://www.apple.com/newsroom/2023/01/apple-unveils-m2-pro-and-m2-max-next-generation-chips-for-next-level-workflows/",
     "M2 Pro consists of 40 billion transistors"),
    ("Nvidia B200 (two dies)", 2024, 208_000_000_000,
     "https://www.nvidia.com/en-us/data-center/technologies/blackwell-architecture/",
     "NVIDIA Blackwell-architecture GPUs pack 208 billion transistors ... All NVIDIA Blackwell "
     "products feature two reticle-limited dies"),
]
a, b_ = CHIPS[0], CHIPS[-1]
ratio = b_[2] / a[2]
put("tr_ratio", r(ratio, 0), "", "208e9 / 2300")
put("tr_tenfold_steps", r(math.log10(ratio), 2), "", "log10 of the ratio")
put("tr_doublings", r(math.log2(ratio), 2), "", "log2 of the ratio")
put("two_pow_26", 2 ** 26, "", ""); put("two_pow_27", 2 ** 27, "", "")
put("tr_2300_x_2p26", 2300 * 2 ** 26, "", ""); put("tr_2300_x_2p27", 2300 * 2 ** 27, "", "")
put("tr_years", b_[1] - a[1], "years", "2024 - 1971")
put("tr_years_per_doubling", r((b_[1] - a[1]) / math.log2(ratio), 2), "years",
    "53 / log2(ratio)")
put("tr_years_per_26", r((b_[1] - a[1]) / 26, 2), "years", "53 / 26 (slide 43)")
put("tr_pentium_over_4004", r(3_100_000 / 2300, 1), "", "3.1e6 / 2300")
put("tr_pentium_tenfold", r(math.log10(3_100_000 / 2300), 2), "", "log10")
put("tr_core2_share_of_axis_pct", r(100 * 291e6 / 220e9, 3), "%", "291e6 / 220e9")
put("tr_points_below_1pct_of_axis", sum(c[2] < 0.01 * 220e9 for c in CHIPS), "points",
    "counts under 2.2 billion on an axis to 220 billion")
put("tr_b200_per_die", b_[2] // 2, "", "208e9 / 2")

# "2.0 to 2.2 years, whichever of the last three chips ends the line": whole doublings k
# with 2300 x 2^k at or under the count and 2300 x 2^(k + 1) over it.
ends_ = {}
for name, year, count in (("Apple M2 Pro", 2023, 40e9), ("Nvidia H100", 2022, 80e9),
                          ("one Nvidia B200 die", 2024, b_[2] / 2), ("Nvidia B200 (two dies)", 2024, b_[2])):
    f = count / a[2]
    k = math.floor(math.log2(f))
    ends_[name] = {"factor": r(f, 0), "doublings_from": k, "doublings": r(math.log2(f), 1), "years": year - 1971,
                   "years_per_doubling": [r((year - 1971) / (k + 1), 2), r((year - 1971) / k, 2)],
                   "years_per_doubling_exact": r((year - 1971) / math.log2(f), 2)}
put("tr_doublings_by_last_chip", ends_, "", "from the 4004, 2300 transistors in 1971")
put("tr_factor_in_millions", r(ratio / 1e6, 1), "million", "between 2^6 = 64 and 2^7 = 128")
put("two_pow_20", 2 ** 20, "", "10^3 x 10^3 is about 2^10 x 2^10")


def between(v):
    """Where v lies between two marks a factor of ten apart, in % of the distance."""
    lo = 10 ** math.floor(math.log10(v))
    return {"log": r(100 * math.log10(v / lo), 0), "linear": r(100 * (v - lo) / (9 * lo), 0)}


put("tr_2300_between_marks_pct", between(2300), "%", "from 10^3 to 10^4")
put("tr_pentium_between_marks_pct", between(3_100_000), "%", "from 10^6 to 10^7")
put("half_a_tenfold_step", r(math.sqrt(10), 2), "", "3.16 x 3.16 = 9.99, about 10")
put("tr_steps_4004_to_pentium", {"factor": r(3.1e6 / 2300, 0), "tenfold": r(math.log10(3.1e6 / 2300), 1),
                                 "doublings": r(math.log2(3.1e6 / 2300), 1)}, "", "LogAxes, two points")
put("tr_steps_8086_to_pentium4", {"factor": r(42e6 / 29000, 0), "tenfold": r(math.log10(42e6 / 29000), 1),
                                  "doublings": r(math.log2(42e6 / 29000), 1)}, "", "LogAxes, two points")
put("tr_steps_80386_to_core2", {"factor": r(291e6 / 275000, 0), "tenfold": r(math.log10(291e6 / 275000), 1),
                                "doublings": r(math.log2(291e6 / 275000), 1)}, "", "LogAxes, two points")

# The adder of the slides in transistors: XOR = (A OR B) AND NOT (A AND B), a half adder =
# XOR + AND, a full adder = two half adders + OR. The counts of the three gates are published.
T_NOT, T_AND, T_OR = 2, 6, 6
t_xor = T_OR + T_AND + T_NOT + T_AND
t_half = t_xor + T_AND
t_full = 2 * t_half + T_OR
t_chain = 8 * t_full
put("adder_transistors", {"XOR": t_xor, "half_adder": t_half, "full_adder": t_full, "chain_of_8": t_chain}, "transistors",
    "6 + 6 + 2 + 6; 20 + 6; 2 x 26 + 6; 8 x 58")
put("adders_in_the_4004", r(2300 / t_chain, 2), "", "2300 / 464: about 5")
put("adders_in_the_m2_pro", r(40e9 / t_chain / 1e6, 1), "million", "40e9 / 464")

# ---------------------------------------------------------------- memory levels, tape

LEVELS = [  # name, seconds, size in bytes, the size's text
    ("Registers", 0.3e-9, 500, "500 B"), ("Cache", 3e-9, 30e6, "30 MB"),
    ("RAM", 100e-9, 16e9, "16 GB"), ("SSD", 100e-6, 1e12, "1 TB"),
    ("Hard disk", 10e-3, 10e12, "10 TB"),
]
K = 1 / 0.3e-9
YEAR = 365.25 * 86400
human = {name: t * K for name, t, *_ in LEVELS}
put("human_seconds", {k: r(v, 1) for k, v in human.items()}, "s", "time x (1 s / 0.3 ns)")
put("human_ram_min", r(human["RAM"] / 60, 2), "min", "")
put("human_ssd_days", r(human["SSD"] / 86400, 2), "days", "")
put("human_disk_years", r(human["Hard disk"] / YEAR, 2), "years", "Julian years")
# Another computer: a round trip Vilnius-CERN. Not a level of memory, a link.
# 42 ms is a measurement: `ping cern.ch` from the course workstation in Vilnius,
# 22 December 2026, four answers from 41.9 to 42.1 ms, the run Lecture 13 prints
# as terminal lines (its data script, key `ping_cern_ms`; one value for both
# decks, ~/.cache/r27/shared-numbers.md). An earlier, undated run gave 46 ms at
# best (lectures/workbook/parked/lectures/lecture_15.md). Two checks of its size:
# a public series of pings Vilnius-Geneva (below), and the least time light
# in glass needs for the distance.
NET_S = 42e-3
NET_SOURCE = ("`ping cern.ch` from Vilnius, 22 December 2026, four answers 41.9 to 42.1 ms, "
              "as printed in Lecture 13")
# WonderNetwork: 30 pings from Vilnius to Geneva every hour. The page of
# 22 Dec 2026 lists 336 runs, 8 Dec 02:20 to 22 Dec 02:20: the run averages
# have a median of 41.122 ms, the least 41.050 ms, the greatest 49.209 ms,
# 329 of the 336 under 42 ms.
NET_PUBLIC_URL = "https://wondernetwork.com/pings/Vilnius/Geneva"
NET_PUBLIC_MS = 41.122
VILNIUS, CERN = (54.69, 25.28), (46.23, 6.06)   # degrees north, east
GLASS_KM_S = 200_000                            # light in a glass fibre, about 2/3 of c


def great_circle_km(a, b, radius=6371.0):
    (la1, lo1), (la2, lo2) = (tuple(math.radians(v) for v in p) for p in (a, b))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * radius * math.asin(math.sqrt(h))


NET_KM = great_circle_km(VILNIUS, CERN)
NET_FLOOR_MS = 2 * NET_KM / GLASS_KM_S * 1e3
assert NET_FLOOR_MS < NET_PUBLIC_MS < NET_S * 1e3 < 2 * NET_PUBLIC_MS
put("network_ping_ms", r(NET_S * 1e3, 0), "ms", "measured: " + NET_SOURCE)
put("network_ping_public_ms", r(NET_PUBLIC_MS, 1), "ms", "published", source=NET_PUBLIC_URL,
    quote="Table generated with the unix command line tool ping, executing 30 pings from "
          "Vilnius to Geneva (336 hourly runs, 8 to 22 Dec 2026: the median of the run "
          "averages 41.122 ms, least 41.050, greatest 49.209)", read="2026-12-22")
put("network_great_circle_km", r(NET_KM, 0), "km",
    "Vilnius 54.69 N 25.28 E to CERN 46.23 N 6.06 E, a sphere of radius 6371 km")
put("network_floor_ms", r(NET_FLOOR_MS, 1), "ms",
    "there and back along the great circle at 200 000 km/s (light in glass)")
put("human_network_years", r(NET_S * K / YEAR, 2), "years", "42 ms x K")
put("human_network_floor_years", r(NET_FLOOR_MS / 1e3 * K / YEAR, 2), "years", "at least: the floor x K")
put("human_tape_120s_years", r(120 * K / YEAR, 0), "years", "120 s x K (the brief's 2 min)")
put("human_tape_120s_seconds", f"{120 * K:.2e}", "s", "")
put("tape_avg_tb", r(1e18 / 60_000 / 1e12, 2), "TB", "1 EB / 60 000 tapes")
put("root_copies_in_1EB", f"{1e18 / len(root):.3e}", "copies", "1e18 / 1 289 541")

# ---------------------------------------------------------------- sizes, prefixes

put("mb_csv", r(len(csv) / 1e6, 2), "MB", ""); put("mb_gzip", r(len(gz) / 1e6, 2), "MB", "")
put("mb_root", r(len(root) / 1e6, 2), "MB", ""); put("mb_list", r(total / 1e6, 2), "MB", "")
put("mib", 2 ** 20, "bytes", "1 MiB")
put("estimate_9e4_x_4e1", 9 * 4 * 10 ** 5, "bytes", "9 x 10^4 x 4 x 10^1")
put("billion_rows_text_gb", 1e9 * 43 / 1e9, "GB", "10^9 x 43")
put("billion_rows_float32_gb", 1e9 * 16 / 1e9, "GB", "10^9 x 16")

# ---------------------------------------------------------------- seminar: five typed rows

five = header + b"\n" + b"".join(x + b"\n" for x in rows[:5])
put("sem_first5_bytes", len(five), "bytes", "header + 5 rows, LF")
put("sem_first5_bytes_crlf", len(five) + 6, "bytes", "CRLF: one byte more per line")


def zip_size(data, name):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        zi = zipfile.ZipInfo(name, date_time=(2026, 12, 17, 0, 0, 0))
        zi.compress_type = zipfile.ZIP_DEFLATED
        zf.writestr(zi, data)
    return len(buf.getvalue())


put("sem_first5_zip", zip_size(five, "d0_first5.csv"), "bytes", "Python zipfile")
mean5 = sum(row_bytes[:5]) / 5
put("sem_first5_mean_row", mean5, "bytes", "")
put("sem_scaled_all_rows", round(n_rows * mean5), "bytes", "91 583 x 42.4")
breakeven = None
for n in range(1, 2000):
    part = header + b"\n" + b"".join(x + b"\n" for x in rows[:n])
    if zip_size(part, "d0_first5.csv") < len(part):
        breakeven = n
        break
put("sem_zip_wins_from_rows", breakeven, "rows", "smallest n whose zip (Python zipfile, name "
    "d0_first5.csv) is smaller than the text")

# ---------------------------------------------------------------- seminar: Vilnius

g_lines = ghcn.split(b"\n")
assert g_lines[-1] == b""
g_head, g_rows = g_lines[0], g_lines[1:-1]
assert b"\r" not in ghcn
put("ghcn_bytes", len(ghcn), "bytes", "length of LH000026730.csv (copy of 17 Dec 2026)")
put("ghcn_rows", len(g_rows), "rows", "data lines")
put("ghcn_columns", len(g_head.split(b",")), "columns", "header fields")
put("ghcn_header_bytes", len(g_head) + 1, "bytes", "header + line end")
put("ghcn_first3_row_bytes", [len(x) + 1 for x in g_rows[:3]], "bytes", "")
put("ghcn_first_date", g_rows[0].split(b",")[1].strip(b'"').decode(), "", "")
put("ghcn_last_date", g_rows[-1].split(b",")[1].strip(b'"').decode(), "", "")
put("ghcn_mean_row", r((len(ghcn) - len(g_head) - 1) / len(g_rows), 2), "bytes", "")
put("ghcn_predicted_100", len(g_rows) * 100, "bytes", "rows x 100")
put("ghcn_pred_vs_measured_pct", r(100 * (len(ghcn) - len(g_rows) * 100) / (len(g_rows) * 100), 1),
    "%", "")
last_year = g_rows[-1].split(b",")[1][1:5]
ly = [len(x) + 1 for x in g_rows if x.split(b",")[1][1:5] == last_year]
put("ghcn_last_year_row_range", [min(ly), max(ly)], "bytes", f"rows of {last_year.decode()}")
put("ghcn_last_365_row_range", [min(len(x) + 1 for x in g_rows[-365:]),
                                max(len(x) + 1 for x in g_rows[-365:])], "bytes", "")
gz_ = zip_size(ghcn, "LH000026730.csv")
put("ghcn_zip", gz_, "bytes", "Python zipfile")
put("ghcn_zip_ratio", r(len(ghcn) / gz_, 2), "", "")
# station, latitude, longitude, elevation, name: the same bytes in every row
STA = b'"LH000026730",'
FIX = b'"54.6331","25.1","156.0","VILNIUS, LH",'
for x in g_rows:
    assert x.startswith(STA) and x[len(STA) + 13:].startswith(FIX), x
put("ghcn_repeated_bytes_per_row", len(STA) + len(FIX), "bytes",
    'the quoted STATION, LATITUDE, LONGITUDE, ELEVATION, NAME, each with its comma, '
    'checked identical in every row')

# ---------------------------------------------------------------- published numbers

READ = "2026-12-17"
PUB = [
    ("feynman_quote", "What I cannot create, I do not understand.", "",
     "https://digital.archives.caltech.edu/ark:77914/66pfxf",
     "Caltech Archives, image 1.10-29, 'Richard Feynman's blackboard at time of his death', "
     "Dates 1988; the photograph reads 'What I cannot create, I do not understand.'"),
    ("record401_licence", "CC0 1.0", "",
     "http://web.archive.org/web/20260211035729/http://opendata.cern.ch/record/401",
     "These open data are released under the Creative Commons Zero v1.0 Universal license. "
     "(Wayback copy of 11 Feb 2026; opendata.cern.ch answered 504 on 17 Dec 2026)"),
    ("record401_events", 53948, "events",
     "http://web.archive.org/web/20260211035729/http://opendata.cern.ch/record/401",
     "Dataset characteristics 53948 events. 1 file. 1.2 MiB in total."),
    ("record401_size", 1289541, "bytes",
     "http://web.archive.org/web/20260211035729/http://opendata.cern.ch/record/401",
     'data-size="1289541"'),
    ("record401_cite_year", 2014, "",
     "http://web.archive.org/web/20260211035729/http://opendata.cern.ch/record/401",
     "Cite as: LHCb collaboration (2014). LHCb event file for real measurement."),
    ("cern_exabyte", 1e18, "bytes",
     "https://home.cern/news/news/computing/cern-hits-one-exabyte-stored-experimental-data-lhc",
     "One exabyte of experimental data has now been gathered from the Large Hadron Collider "
     "(LHC) ... Written by: Rory Harris — 17 December, 2025"),
    ("cern_tapes", 60000, "tapes",
     "https://home.cern/news/news/computing/cern-hits-one-exabyte-stored-experimental-data-lhc",
     "the exabyte of LHC data that currently takes up 60 thousand tapes"),
    ("cern_mostly_tape", "most", "",
     "https://home.cern/news/news/computing/cern-hits-one-exabyte-stored-experimental-data-lhc",
     "Most of the data is stored using magnetic tape"),
    ("cta_holds_eb", 1.4, "EB",
     "https://indico.cern.ch/event/1526482/contributions/7027775/attachments/3267151/5835421/",
     "CERN Tape Archive holds over 1.4 EB of precious physics experiment data. (V. Bahyl, "
     "poster, SC4RC 2026)"),
    ("cta_media_mix", "3592JF 450 PB, 3592JE 150 PB, 3592JD 210 PB, LTO-9 758 PB, "
     "LTO-8 17 PB, LTO-7M 40 PB", "",
     "https://indico.cern.ch/event/1526482/contributions/7027775/attachments/3267151/5835421/",
     "450 PB on 3592JF, 150 PB on 3592JE, 210 PB on 3592JD ... 758 PB on LTO-9, 17 PB on "
     "LTO-8, 40 PB on LTO-7M"),
    ("cartridge_3592JF_native", 50, "TB",
     "https://indico.in2p3.fr/event/39256/contributions/173542/attachments/102338/159134/"
     "TS1170_Performance_Position_Paper_09May2023.pdf",
     "The IBM TS1170 tape drive supports a new generation of data cartridge (JF media) that "
     "offers a native capacity of 50TB"),
    ("cartridge_LTO9_native", 18, "TB", "https://www.ibm.com/products/lto-9-tape-media",
     "LTO-9 18 TB Native 45 TB with 2:5:1 data compression"),
    ("tape_first_byte", "a few minutes", "",
     "https://indico.cern.ch/event/1075584/contributions/4659579/attachments/2378870/4064239/"
     "CTA_ArchivalStorageForScientificComputing_MichaelDavis.pdf",
     "Latency to first byte: A few minutes (tape) / 5–10 milliseconds (disk); Average "
     "positioning time 30 seconds (610 m @ 12 m/s). M. Davis, CERN IT, CS3, 26 January 2022"),
    ("cta_home", "https://cta.web.cern.ch/", "", "https://cta.web.cern.ch/",
     "The CERN Tape Archive (CTA) is the archival storage system for the custodial copy of "
     "all physics data at CERN."),
    ("timepix4_pixels", [448, 512], "pixels", "https://medipix.web.cern.ch/medipix4",
     "The chip consists of a 448 × 512 pixel matrix with a 55 μm pitch, covering an active "
     "area of roughly 7 cm²."),
    ("timepix4_pitch", 55, "µm", "https://medipix.web.cern.ch/medipix4",
     "Pixel size 55μm x 55μm"),
    ("timepix4_area", 6.94, "cm²", "https://medipix.web.cern.ch/medipix4",
     "Sensitive area 6.94 cm 2 (the same page also writes 6.93 cm2 and 'roughly 7 cm²')"),
    ("timepix4_process", 65, "nm", "https://medipix.web.cern.ch/medipix4",
     "CMOS technology 65nm"),
    ("m2pro_cores", {"cpu": 12, "gpu": 19}, "cores",
     "https://www.apple.com/newsroom/2023/01/apple-unveils-m2-pro-and-m2-max-next-generation-chips-for-next-level-workflows/",
     "M2 Pro scales up the architecture of M2 to deliver an up to 12-core CPU and up to "
     "19-core GPU"),
    ("m2pro_clock", "not published by Apple", "",
     "https://en.wikipedia.org/wiki/Apple_M2",
     "Max. CPU clock rate 3.49 GHz [1] [failed verification] (Wikipedia; Apple's newsroom "
     "page gives no clock rate)"),
    ("speed_of_light", C, "m/s", "https://physics.nist.gov/cgi-bin/cuu/Value?c",
     "speed of light in vacuum Numerical value 299 792 458 m s-1 Standard uncertainty (exact)"),
    ("latency_ram", 100e-9, "s", "https://gist.github.com/jboner/2841832",
     "Main memory reference 100 ns"),
    ("latency_l1", 0.5e-9, "s", "https://gist.github.com/jboner/2841832",
     "L1 cache reference 0.5 ns"),
    ("latency_ssd", 150e-6, "s", "https://gist.github.com/jboner/2841832",
     "Read 4K randomly from SSD* 150,000 ns 150 us"),
    ("latency_disk", 10e-3, "s", "https://gist.github.com/jboner/2841832",
     "Disk seek 10,000,000 ns 10,000 us 10 ms"),
    ("and_gate_transistors", 6, "transistors", "videos/manifest.toml (Laptop_CPU_Teardown.mp4)",
     "6 transistors wired into an AND gate, 650 of 16 billion"),
    ("gate_transistors", {"NOT": 2, "NAND": 4, "AND": 6, "OR": 6, "1-bit full adder": 24}, "transistors",
     "https://en.wikipedia.org/wiki/Transistor_count#Logic_functions",
     "Transistor count for generic logic functions is based on static CMOS implementation. NOT 2; "
     "NAND 2-input 4; AND 2-input 6; OR 2-input 6; 1-bit full adder 24 (read 22 December 2026; the "
     "article cites J. M. Rabaey, Digital Integrated Circuits, course notes, chapter 6)"),
    ("circuitverse_licence", "MIT", "", "https://github.com/CircuitVerse/CircuitVerse",
     "This project is licensed under the MIT License."),
    ("falstad_licence", "GPL-2.0", "", "https://github.com/sharpie7/circuitjs1",
     "GPL-2.0 license (CircuitJS1, the JavaScript version of falstad.com/circuit)"),
    ("hexeditor_id", "ms-vscode.hexeditor", "",
     "https://marketplace.visualstudio.com/items?itemName=ms-vscode.hexeditor",
     "Hex Editor Microsoft microsoft.com | 7,638,578 installs | Free"),
    ("libreoffice_version", "26.8.3", "", "https://www.libreoffice.org/download/download-libreoffice/",
     "Download LibreOffice 26.8.3 ... Windows (x86-64) ... Windows (ARM64) ... macOS (Apple "
     "Silicon) ... macOS (Intel)"),
    ("ghcn_citation", "Menne et al. (2012), doi:10.7289/V5D21VHZ", "",
     "https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/html",
     "Cite as: Menne, Matthew J., Imke Durre, ... (2012): Global Historical Climatology "
     "Network - Daily (GHCN-Daily), Version 3. ... doi:10.7289/V5D21VHZ"),
    ("ghcn_fees", "In most cases, electronic downloads of the data are free.", "",
     "https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/html",
     "Fees In most cases, electronic downloads of the data are free."),
]
assert (T_NOT, T_AND, T_OR) == tuple(next(p[1] for p in PUB if p[0] == "gate_transistors")[k] for k in ("NOT", "AND", "OR"))
for name, value, unit, src, quote in PUB:
    put(name, value, unit, "published", source=src, quote=quote, read=READ)
for name, year, count, src, quote in CHIPS:
    put("chip_" + name.split(" (")[0].lower().replace(" ", "_"), count, "transistors",
        "published", year=year, source=src, quote=quote, read=READ)

# ---------------------------------------------------------------- write

OUT.mkdir(parents=True, exist_ok=True)


def dump(name, obj):
    (OUT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n",
                            encoding="utf-8")


dump("p2.json", {"_about": {
    "week": "P2 02-inside-a-computer",
    "script": "figures/src/data2027/p2_02_inside_a_computer.py",
    "files": {"MasterclassData.root": ROOT_SHA, "D0_KPi.csv": CSV_SHA,
              "LH000026730.csv": GHCN_SHA}}, **N})
# The stops of the rows slider: 1, 2, 5 in every power of ten to 10^9, and the table itself.
row_stops = sorted({m * 10 ** k for k in range(9) for m in (1, 2, 5)} | {10 ** 9, n_rows})
assert len(row_stops) == 29
dump("p02_sizes.json", {
    "rows": n_rows, "bytes_per_row_text": row_bytes[0], "bytes_per_row_float32": 16,
    "csv_predicted": pred_text, "csv_measured": len(csv),
    "float32_predicted": pred_f32, "root_measured": len(root),
    "root_columns": cols_disk, "root_description": len(root) - cols_disk,
    "csv_gzip_measured": len(gz), "memory_bytes": 16e9, "storage_bytes": 1e12,
    "row_stops": row_stops, "bytes_per_row_min": 1, "bytes_per_row_max": 64})
dump("p02_row.json", {"values": eight, "running_sums": run, "running_sums_8bit": run_8bit,
                      "register_bits": 16,
                      "source": "byte lengths of rows 1-8 of D0_KPi.csv, line end included"})

# GateAdder: the component adds through its gates; "expect" is what the sums above gave.
ADDER_SUMS = ((7, 1), (127, 1), (255, 1))
dump("p02_adder.json", {
    "width": 8,
    "presets": [{"a": a, "b": b,
                 "expect": dict(zip(("bits", "carry_out", "carries"), add_bits(a, b, 8)))}
                for a, b in ADDER_SUMS],
    "full_adder_1_1_1": N["full_adder_1_1_1"]["value"]})


# FloatBits: the component reads the bits with the browser's own float32; "expect" is
# what struct gives here.
def f32_facts(text):
    x = float(f32(float(text)))
    u = int.from_bytes(struct.pack(">f", x), "big")
    sign, mag = u >> 31, u & 0x7FFFFFFF
    order = -mag if sign else mag                        # the floats in the order of their values
    def at(o):
        v = (0x80000000 | -o) if o < 0 else o
        return struct.unpack(">f", v.to_bytes(4, "big"))[0]
    exact = Fraction(x)
    def dec(fr):                                         # an exact decimal, written out
        fr = Fraction(fr)
        neg, fr = fr < 0, abs(fr)
        k = 0
        while (fr * 10 ** k).denominator != 1:
            k += 1
        digits = str(int(fr * 10 ** k)).rjust(k + 1, "0")
        out = digits[:len(digits) - k] + ("." + digits[len(digits) - k:] if k else "")
        return ("-" if neg else "") + out
    e = ((u >> 23) & 0xFF) - 127
    return {"text": text, "hex": " ".join(f"{c:02X}" for c in struct.pack(">f", x)),
            "bits": f"{u:032b}", "power": e,
            "significand_times_2p23": (u & 0x7FFFFF) | 0x800000,
            "stored": dec(exact), "step": dec(Fraction(2) ** (e - 23)),
            "below": dec(at(order - 1)), "above": dec(at(order + 1))}


FLOATS = [f32_facts(t) for t in ("1880.649", "0.1", "-100.0", "16777217")]
assert FLOATS[0]["hex"] == N["mass0_float32_hex"]["value"]
assert FLOATS[0]["stored"] == N["mass0_stored_decimal"]["value"]
assert FLOATS[0]["above"] == N["mass0_above"]["value"]
assert FLOATS[1]["hex"] == N["f32_0p1_hex"]["value"]
assert FLOATS[1]["stored"] == N["f32_0p1_exact_decimal"]["value"]
assert FLOATS[1]["below"] == N["f32_0p1_below_exact"]["value"]
assert FLOATS[2]["hex"] == N["f32_m100_hex"]["value"] and FLOATS[2]["stored"] == "-100"
assert FLOATS[3]["stored"] == "16777216" and FLOATS[3]["step"] == "2"
dump("p02_floats.json", {
    "presets": [f["text"] for f in FLOATS],
    "note": "-100.0 is the file's mark for a decay time that is not known (49 rows)",
    "expect": FLOATS})

dump("p02_seek.json", {
    "header_bytes": len(header) + 1, "first8_row_bytes": eight, "csv_bytes": len(csv),
    "rows": n_rows, "mass_bytes": 4,
    "first_masses": [str(col32["M"][i]) for i in range(4)],
    "targets": seek,
    "source": "D0_KPi.csv: where data rows 1, 8, 1000 and 91 583 start"})
dump("p02_transistors.json", {
    # columns for LogAxes (x="year", y="transistors", labels="names"), as P10's planets
    "names": [n for n, *_ in CHIPS], "year": [y for _n, y, *_ in CHIPS],
    "transistors": [c for _n, _y, c, *_ in CHIPS],
    "chips": [
    {"name": n, "year": y, "transistors": c, "source": s, **({"dies": 2} if "B200" in n else {})}
    for n, y, c, s, _q in CHIPS]})
dump("p02_memory.json", {"levels": [
    {"name": n, "seconds": t, "bytes": b, "size_text": st} for n, t, b, st in LEVELS] + [
    {"name": "Tape", "seconds": 120, "bytes": 1e18, "size_text": "1 EB (CERN archive)",
     "about": True,
     "note": "time to first byte: 'a few minutes' (CTA talk, 2022); 120 s is the brief's value"}],
    "apart": {"name": "Another computer", "sub": "Vilnius–CERN and back", "seconds": NET_S,
              "size_text": "holds nothing: a link", "about": True,
              # the least time, from the distance: light in glass there and back
              "at_least_seconds": r(NET_FLOOR_MS / 1e3, 5), "at_least_how": f"light in {round(2 * NET_KM, -1):.0f} km of glass",
              "source": NET_SOURCE,
              "note": f"a link, not a level. Checks of the 46 ms: {NET_PUBLIC_URL} (30 pings "
                      f"an hour, 8 to 22 Dec 2026) has a median of {NET_PUBLIC_MS:.1f} ms; "
                      f"light in glass needs {NET_FLOOR_MS:.1f} ms for {NET_KM:.0f} km "
                      "there and back"}})
dump("p02_listarray.json", {
    "python": PYVER, "rows": n_rows, "list_header_bytes": 56, "address_bytes": 8,
    "float_object_bytes": 24, "float_object_parts": ["reference count", "type", "value"],
    "array_value_bytes": 8,
    "first_masses": [M_text[i] for i in range(8)],
    "stops": LIST_ARRAY,
    "source": "sys.getsizeof of [float(v) for v in column M][:n] and of array('d', ...), "
              "64-bit CPython " + PYVER})
G = N["gate_transistors"]["value"]
assert (G["NOT"], G["AND"], G["OR"]) == (T_NOT, T_AND, T_OR)
dump("p02_switches.json", {
    "gates": {"NOT": T_NOT, "AND": T_AND, "OR": T_OR},
    "gates_source": N["gate_transistors"]["source"],
    "build": [
        {"name": "XOR", "of": "OR + AND + NOT + AND", "sum": [T_OR, T_AND, T_NOT, T_AND], "transistors": t_xor},
        {"name": "half adder", "of": "XOR + AND", "sum": [t_xor, T_AND], "transistors": t_half},
        {"name": "full adder", "of": "2 half adders + OR", "sum": [t_half, t_half, T_OR], "transistors": t_full},
        {"name": "8 columns", "of": "8 full adders", "sum": [t_full] * 8, "transistors": t_chain}],
    "chips": [
        {"name": "Intel 4004", "year": 1971, "transistors": 2300,
         "adders": N["adders_in_the_4004"]["value"], "source": CHIPS[0][3]},
        {"name": "Apple M2 Pro", "year": 2023, "transistors": 40_000_000_000,
         "adders_million": N["adders_in_the_m2_pro"]["value"],
         "source": [c for c in CHIPS if c[0] == "Apple M2 Pro"][0][3]}]})

for k, v in N.items():
    if v["how"] != "published":
        print(f"{k:34} {v['value']!s:.110} {v['unit']}")
print(f"\n{len(N)} numbers -> {OUT / 'p2.json'}")
