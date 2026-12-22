#!/usr/bin/env python3
"""Regenerate the course's scripted figures. Usage:
    python3 figures/src/build.py [--only family[,family...]]
Families are modules in figures/src that define FIGURES: {name: callable}.
A 2027 family (pNN, or pNNb for a week's second module: pNN_figures.py,
pNNb_figures.py) makes viz_pNN_<name>.svg from
lectures/content/data2027/ and draws in the 2027 edition of the style
(style.edition: the series colours C1 ... C6, BAD = --warn); the others keep
the 2026 cycle and red, so they regenerate as before.
"""
import argparse
import importlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import style

FAMILIES = ["anatomy", "amounts", "distributions", "associations",
            "coordinates", "emphasis", "color", "proportions", "story", "ml",
            "fitting",
            "handson", "beyond", "goodbad", "advanced",
            "arrays", "probability", "perceptron", "cleaning",
            "concepts", "computing", "git", "language", "lasting", "gallery",
            "lifecycle", "reading", "hardware", "workflows",
            "p01", "p02", "p03", "p04", "p05", "p06", "p07", "p07b", "p08", "p09", "p10", "p11", "p12", "p13", "p14"]


def is_2027(family: str) -> bool:
    """pNN, or pNN with one lowercase letter (p07b: a week drawn in two modules)."""
    return re.fullmatch(r"p\d+[a-z]?", family) is not None


def module_of(family: str) -> str:
    """A 2027 family pNN lives in pNN_figures.py (kit contract, section 5)."""
    return f"{family}_figures" if is_2027(family) else family


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="comma-separated family list")
    args = ap.parse_args()
    wanted = args.only.split(",") if args.only else FAMILIES
    unknown = [w for w in wanted if w not in FAMILIES]
    if unknown:
        print(f"error: unknown families {unknown}; known: {FAMILIES}", file=sys.stderr)
        return 2
    style.use()
    total = 0
    failed = []
    refused = []
    for fam in wanted:
        style.edition(2027 if is_2027(fam) else 2026)   # before the import: modules bind colours
        try:
            mod = importlib.import_module(module_of(fam))
        except ImportError as e:
            print(f"[{fam}] SKIPPED — import failed: {e}", file=sys.stderr)
            failed.append(fam)
            continue
        print(f"[{fam}] {len(mod.FIGURES)} figure(s)")
        for name, fn in mod.FIGURES.items():
            try:
                fn()
            except style.StyleError as e:  # nothing written: the old SVG stays
                print(f"  ! {e}", file=sys.stderr)
                refused.append(name)
                continue
            total += 1
    print(f"Done: {total} figure(s) → {style.OUT}")
    shown = []
    if refused:
        slides = "\n".join(p.read_text(encoding="utf-8") for p in
                           (style.ROOT / "lectures" / "content" / "slides").glob("*.md"))
        shown = [n for n in refused
                 if f"/figures/{n}.svg" in slides or not (style.OUT / f"{n}.svg").exists()]
        print(f"REFUSED (a bitmap or a title, see above); their old SVGs stay: "
              f"{', '.join(refused)}", file=sys.stderr)
        if shown:
            print(f"... and a deck shows, or no SVG exists of, {', '.join(shown)}: redraw them",
                  file=sys.stderr)
    if failed:
        print(f"FAILED families: {', '.join(failed)}", file=sys.stderr)
    return 1 if failed or shown else 0

if __name__ == "__main__":
    sys.exit(main())
