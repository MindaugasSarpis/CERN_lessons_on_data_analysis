#!/usr/bin/env python3
"""How far apart the series colours --c1 ... --c6 of tokens.css are, from each
other and from the meaning colours (--warn, --ok, --dim, --fg), for normal,
protan and deutan readers. Usage:

    python figures/src/palette_check.py            # the tokens
    python figures/src/palette_check.py '#7dd3fc,#fb9584,...'   # a candidate set

Distance: 100 x the Euclidean distance in OKLab, after the colour-vision
simulation of Machado, Oliveira and Fernandes (2009, severity 1.0) on linear
sRGB. Exit 1 if a pair falls under its floor: series against series 9,
against --warn 11 (a series must never read as a failure), against --ok and
--dim 8, against --fg 9. The tritan column is printed, not judged.
"""
import itertools
import sys

import numpy as np

import style

MACHADO = {
    "protan": np.array([[0.152286, 1.052583, -0.204868],
                        [0.114503, 0.786281, 0.099216],
                        [-0.003882, -0.048116, 1.051998]]),
    "deutan": np.array([[0.367322, 0.860646, -0.227968],
                        [0.280085, 0.672501, 0.047413],
                        [-0.011820, 0.042940, 0.968881]]),
    "tritan": np.array([[1.255528, -0.076749, -0.178779],
                        [-0.078411, 0.930809, 0.147602],
                        [0.004733, 0.691367, 0.303900]]),
}
FLOOR = {"series": 9.0, "warn": 11.0, "ok": 8.0, "dim": 8.0, "fg": 9.0}


def linear(hex_colour: str) -> np.ndarray:
    c = np.array([int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def oklab(lin: np.ndarray) -> np.ndarray:
    l, m, s = np.cbrt([
        0.4122214708 * lin[0] + 0.5363325363 * lin[1] + 0.0514459929 * lin[2],
        0.2119034982 * lin[0] + 0.6806995451 * lin[1] + 0.1073969566 * lin[2],
        0.0883024619 * lin[0] + 0.2817188376 * lin[1] + 0.6299787005 * lin[2]])
    return np.array([0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
                     1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
                     0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s])


def distance(a: str, b: str, vision: str | None = None) -> float:
    la, lb = linear(a), linear(b)
    if vision:
        la, lb = (np.clip(MACHADO[vision] @ v, 0, 1) for v in (la, lb))
    return 100 * float(np.linalg.norm(oklab(la) - oklab(lb)))


def contrast(a: str, b: str) -> float:
    lum = sorted((float(linear(c) @ [0.2126, 0.7152, 0.0722]) for c in (a, b)), reverse=True)
    return (lum[0] + 0.05) / (lum[1] + 0.05)


def main() -> int:
    series = sys.argv[1].split(",") if len(sys.argv) > 1 else style.SERIES
    named = {f"c{k + 1}": c for k, c in enumerate(series)}
    named |= {"warn": style.WARN, "ok": style.OK, "dim": style.DIM, "fg": style.FG}
    print(f"on {style.BG}:   OKLab L   contrast")
    for name, colour in named.items():
        print(f"  {name:5s} {colour}   {oklab(linear(colour))[0]:.2f}   {contrast(colour, style.BG):5.1f}")
    print("\npair          normal protan deutan tritan   floor")
    low = []
    for (n1, c1), (n2, c2) in itertools.combinations(named.items(), 2):
        if n1[0] != "c":
            continue
        floor = FLOOR["series" if n2[0] == "c" else n2]
        d = [distance(c1, c2)] + [distance(c1, c2, v) for v in MACHADO]
        worst = min(d[:3])
        flag = "" if worst >= floor else "   UNDER"
        if flag:
            low.append((n1, n2, worst))
        print(f"  {n1:4s} {n2:5s}  " + " ".join(f"{x:6.1f}" for x in d) + f"   {floor:4.1f}{flag}")
    if low:
        print("\nToo close: " + ", ".join(f"{a} and {b} ({d:.1f})" for a, b, d in low))
    return 1 if low else 0


if __name__ == "__main__":
    sys.exit(main())
