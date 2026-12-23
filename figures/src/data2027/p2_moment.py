"""Lecture 2's main moment: the first mass of the file written into a float32,
bit by bit, and read back.

Reads the first data row of lectures/workbook/docs/data/D0_KPi.csv (checked
against its SHA-256, the one p2_02_inside_a_computer.py records) and writes
lectures/content/data2027/p02_moment.json: one entry a click of the slide.

    ~/micromamba/envs/figures/bin/python -I figures/src/data2027/p2_moment.py

The arithmetic is exact (Fraction): the whole part by taking each place of
two from the largest that fits, the part after the point by doubling, the
25th digit deciding the rounding, then sign, power + 127 and the 23 stored
digits, the four bytes, and the 24 digits read back as a whole number of
the last place. Every result is compared with Python's own float32
(struct.pack('>f')); the script stops if one differs.
"""
import hashlib
import json
import struct
from fractions import Fraction
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
CSV = REPO / "lectures" / "workbook" / "docs" / "data" / "D0_KPi.csv"
CSV_SHA = None  # read from the main data script below, so the two never disagree
OUT = REPO / "lectures" / "content" / "data2027" / "p02_moment.json"

DIGITS = 24  # a float32 keeps 24 binary digits, the first always 1


def main_sha():
    src = (REPO / "figures" / "src" / "data2027" / "p2_02_inside_a_computer.py").read_text()
    for line in src.splitlines():
        if line.startswith("CSV_SHA"):
            return line.split("=", 1)[1].strip().strip('"')
    raise SystemExit("CSV_SHA not found in p2_02_inside_a_computer.py")


def dec(x: Fraction) -> str:
    """A fraction whose denominator divides a power of ten, written in full."""
    s = "-" if x < 0 else ""
    x = abs(x)
    whole, rest = divmod(x.numerator, x.denominator)
    if rest == 0:
        return f"{s}{whole}"
    out = []
    for _ in range(200):
        rest *= 10
        d, rest = divmod(rest, x.denominator)
        out.append(str(d))
        if rest == 0:
            break
    else:
        raise ValueError("not a terminating decimal")
    return f"{s}{whole}." + "".join(out)


data = CSV.read_bytes()
sha = hashlib.sha256(data).hexdigest()
if sha != main_sha():
    raise SystemExit(f"{CSV}: sha256 {sha} differs from the main data script's")
lines = data.decode("ascii").splitlines()
header, first = lines[0], lines[1]
text = first.split(",")[0]                      # "1880.649", as the file writes it
x = Fraction(text)
assert x > 0

steps = []
whole = x.numerator // x.denominator           # 1880
frac = x - whole                               # 0.649

# ---- the whole part: the largest place of two that fits, then each place below it -----------
top = whole.bit_length() - 1                   # 10: 1024 fits, 2048 does not
rest = whole
digits = []
for k in range(top, -1, -1):
    place = 2 ** k
    if rest == 0:
        # the rest is 0: every place left takes a 0, shown as one click
        if steps and steps[-1]["kind"] == "zeros":
            steps[-1]["places"].append(place)
            steps[-1]["digits"].append(0)
        else:
            steps.append({"kind": "zeros", "places": [place], "digits": [0], "rest": 0})
        digits.append(0)
        continue
    if rest >= place:
        new = rest - place
        steps.append({"kind": "take", "place": place, "rest_before": rest, "rest": new, "digit": 1})
        rest = new
        digits.append(1)
    else:
        steps.append({"kind": "skip", "place": place, "rest_before": rest, "rest": rest, "digit": 0})
        digits.append(0)
n_whole = len(digits)                          # 11
assert int("".join(map(str, digits)), 2) == whole

# ---- after the point: double, the digit before the point is the next binary digit ------------
n_after = DIGITS - n_whole                     # 13 places after the point fit in 24 digits
r = frac
after = []
for i in range(n_after + 1):                   # one more: the 25th digit decides the rounding
    d2 = 2 * r
    digit = 1 if d2 >= 1 else 0
    keep = d2 - digit
    steps.append({
        "kind": "double" if i < n_after else "decide",
        "before": dec(r), "doubled": dec(d2), "digit": digit, "keep": dec(keep),
    })
    after.append(digit)
    r = keep
kept = digits + after[:n_after]                # 24 digits, cut
next_digit = after[n_after]
beyond = r                                     # what is left after the 25th digit
# round to nearest: up when the rest is more than half a last place; a tie goes to an even last digit
half_or_more = next_digit == 1
more_than_half = half_or_more and beyond > 0
cut_value = int("".join(map(str, kept)), 2)
if more_than_half or (half_or_more and beyond == 0 and kept[-1] == 1):
    rounded_value = cut_value + 1
    direction = "up"
else:
    rounded_value = cut_value
    direction = "down"
rounded = [int(c) for c in format(rounded_value, f"0{DIGITS}b")]
assert len(rounded) == DIGITS, "rounding carried into a 25th digit"
changed = [i for i in range(DIGITS) if rounded[i] != kept[i]]
steps.append({"kind": "round", "direction": direction, "rest_after_25th": dec(beyond),
              "cut": "".join(map(str, kept)), "rounded": "".join(map(str, rounded)), "changed": changed})

# ---- pack: sign, power + 127, the 23 digits after the leading 1 -------------------------------
power = n_whole - 1                            # 10: the point moves 10 places, 1.1101011000… × 2^10
stored_power = power + 127                     # 137
power_bits = format(stored_power, "08b")
sign_bit = "0"
fraction_bits = "".join(map(str, rounded[1:]))
bits = sign_bit + power_bits + fraction_bits
assert len(bits) == 32
steps.append({"kind": "pack", "sign": sign_bit, "power": power, "stored_power": stored_power,
              "power_bits": power_bits, "lead": rounded[0], "fraction_bits": fraction_bits, "bits": bits})
bytes_hex = [format(int(bits[8 * i:8 * i + 8], 2), "02X") for i in range(4)]
steps.append({"kind": "bytes", "bytes": [bits[8 * i:8 * i + 8] for i in range(4)], "hex": bytes_hex})

# ---- back: the 24 digits as a whole number of the last place ----------------------------------
last_place = Fraction(1, 2 ** n_after)         # 1/8192
stored = rounded_value * last_place
diff = stored - x
steps.append({"kind": "back", "whole_number": rounded_value, "per": 2 ** n_after,
              "stored": dec(stored), "typed": text, "difference": dec(diff),
              "step": dec(last_place), "below": dec(stored - last_place), "above": dec(stored + last_place)})

# ---- the machine's own float32, for comparison -------------------------------------------------
packed = struct.pack(">f", float(text))
assert packed.hex().upper() == "".join(bytes_hex), (packed.hex(), bytes_hex)
assert format(int.from_bytes(packed, "big"), "032b") == bits
assert Fraction(struct.unpack(">f", packed)[0]) == stored

out = {
    "_about": "Lecture 2's main moment (MassIntoBits.vue): the first mass of D0_KPi.csv written into a "
              "float32 bit by bit and read back; one entry of steps a click after the first. Written by "
              "figures/src/data2027/p2_moment.py; checked against struct.pack('>f').",
    "row": first,
    "typed": text,
    "whole": whole,
    "after_point": dec(frac),
    "digits": DIGITS,
    "n_whole": n_whole,
    "n_after": n_after,
    "places_whole": [2 ** k for k in range(top, -1, -1)],
    "steps": steps,
    "result": {"digits": "".join(map(str, rounded)), "bits": bits, "hex": " ".join(bytes_hex),
               "stored": dec(stored), "difference": dec(diff), "power": power},
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(f"{len(steps)} steps -> {OUT}")
for s in steps:
    print(" ", {k: v for k, v in s.items() if k != "kind"} | {"kind": s["kind"]})
