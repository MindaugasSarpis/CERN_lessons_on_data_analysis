#!/usr/bin/env python3
"""Write the faces of the 2027 decks: Lecture Sans and Lecture Mono.

    python make-lecture-fonts.py <plex-sans>/fonts/complete/woff2 <plex-mono>/fonts/complete/woff2

They are IBM Plex Sans and IBM Plex Mono (SIL Open Font License 1.1,
OFL-IBMPlex.txt beside this file; npm packages @ibm/plex-sans 2.0.0 and
@ibm/plex-mono 2.5.0), cut to the characters a lecture uses and completed:

  - Plex has the raised digits ⁰ to ⁹ but not ⁺ ⁻ ⁿ, so 10⁻³ took its minus
    from another font. The three signs are drawn here from Plex's own + − n
    of the next heavier weight, at the size and height of its ⁰.
  - The cut keeps Latin with the Lithuanian letters, Greek (Sans), the raised
    and lowered digits, arrows and the mathematical signs Plex has.

The licence reserves the name "Plex" for the unchanged fonts, hence the new
family names. Needs fontTools with brotli. The files written here are in the
repository; run this again only to change the cut.
"""
import sys
from io import BytesIO
from pathlib import Path

from fontTools import subset
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parent

# weight on the slide -> (file of that weight, file the raised signs are drawn from)
SANS = {400: ("Regular", "SemiBold"), 500: ("Medium", "Bold"), 600: ("SemiBold", "Bold"), 700: ("Bold", "Bold")}
SANS_ITALIC = {400: ("Italic", "SemiBoldItalic")}
MONO = {400: ("Regular", "SemiBold"), 500: ("Medium", "Bold"), 700: ("Bold", "Bold")}

RANGES = [
    (0x20, 0x7E), (0xA0, 0x17F), (0x18F, 0x192), (0x1FA, 0x21B), (0x237, 0x237), (0x259, 0x259),
    (0x2BB, 0x2BC), (0x2C6, 0x2C7), (0x2D8, 0x2DD), (0x300, 0x30C), (0x326, 0x328),
    (0x370, 0x3FF),                      # Greek
    (0x1E80, 0x1E85), (0x1E9E, 0x1E9E), (0x1EF2, 0x1EF3),
    (0x2000, 0x206F),                    # spaces, dashes, quotes, the ellipsis, primes
    (0x2070, 0x209C),                    # raised and lowered signs
    (0x20AC, 0x20AC), (0x2113, 0x2113), (0x2116, 0x2116), (0x2122, 0x2122), (0x2126, 0x2126),
    (0x2150, 0x215F), (0x2190, 0x21FF), (0x2200, 0x22FF), (0x2300, 0x23FF), (0x2500, 0x25FF),
    (0x2713, 0x2717), (0xFB01, 0xFB02), (0xFEFF, 0xFEFF), (0xFFFD, 0xFFFD),
]
RAISED = {0x207A: "plus", 0x207B: "minus", 0x207F: "n"}


def bounds(font, name):
    pen = BoundsPen(font.getGlyphSet())
    font.getGlyphSet()[name].draw(pen)
    return pen.bounds


def add_raised(font, heavier):
    """⁺ ⁻ ⁿ at the size and height of the font's own ⁰."""
    cmap = font.getBestCmap()
    zero, zero_sup = cmap[0x30], cmap[0x2070]
    b0, bs = bounds(font, zero), bounds(font, zero_sup)
    scale = (bs[3] - bs[1]) / (b0[3] - b0[1])
    dy = bs[1] - b0[1] * scale
    side = bs[0]                                   # the ⁰'s side bearing
    hset, hcmap = heavier.getGlyphSet(), heavier.getBestCmap()
    glyf, hmtx = font["glyf"], font["hmtx"]
    order = font.getGlyphOrder()
    for code, src in RAISED.items():
        if code in cmap:
            continue
        hb = bounds(heavier, hcmap[ord({"plus": "+", "minus": "\u2212", "n": "n"}[src])])
        name = f"uni{code:04X}"
        rec = DecomposingRecordingPen(hset)
        hset[hcmap[ord({"plus": "+", "minus": "\u2212", "n": "n"}[src])]].draw(rec)
        pen = TTGlyphPen(None)
        # the sign starts at the ⁰'s side bearing
        rec.replay(TransformPen(pen, (scale, 0, 0, scale, side - hb[0] * scale, dy)))
        glyf[name] = pen.glyph()
        hmtx[name] = (round((hb[2] - hb[0]) * scale + 2 * side), round(side))
        if name not in order:
            order.append(name)
        for table in font["cmap"].tables:
            if table.isUnicode():
                table.cmap[code] = name
    font.setGlyphOrder(order)
    font["maxp"].numGlyphs = len(order)


def rename(font, family, style):
    full = f"{family} {style}".replace(" Regular", "")
    for rec in list(font["name"].names):
        if rec.nameID in (1, 16):
            rec.string = family
        elif rec.nameID in (2, 17):
            rec.string = style
        elif rec.nameID == 3:
            rec.string = f"{full}; cut from IBM Plex"
        elif rec.nameID == 4:
            rec.string = full
        elif rec.nameID == 6:
            rec.string = full.replace(" ", "")


def cut(src_dir, stem, family, table, italic=False):
    written = []
    for weight, (own, heavy) in table.items():
        font = TTFont(Path(src_dir) / f"{stem}-{own}.woff2")
        heavier = TTFont(Path(src_dir) / f"{stem}-{heavy}.woff2")
        add_raised(font, heavier)
        rename(font, family, own)
        # through a file in memory, so the cut starts from a font that holds the new signs
        buf = BytesIO()
        font.flavor = None
        font.save(buf)
        buf.seek(0)
        font = TTFont(buf)
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["kern", "mark", "mkmk", "ccmp", "locl", "zero", "ss01", "ss02", "frac", "sups", "subs"]
        opts.name_IDs = [1, 2, 3, 4, 6, 13, 14]
        opts.notdef_outline = True
        opts.hinting = False
        opts.desubroutinize = True
        sub = subset.Subsetter(opts)
        have = font.getBestCmap()
        codes = [c for lo, hi in RANGES for c in range(lo, hi + 1) if c in have]
        sub.populate(unicodes=codes)
        sub.subset(font)
        font.flavor = "woff2"
        out = OUT / f"{family.replace(' ', '')}-{weight}{'-italic' if italic else ''}.woff2"
        font.save(out)
        written.append((out, weight, sorted(font.getBestCmap())))
    return written


def unicode_range(codes):
    runs, start, prev = [], None, None
    for c in codes:
        if start is None:
            start = prev = c
        elif c == prev + 1:
            prev = c
        else:
            runs.append((start, prev))
            start = prev = c
    runs.append((start, prev))
    return ", ".join(f"U+{a:X}" if a == b else f"U+{a:X}-{b:X}" for a, b in runs)


def main():
    sans_dir, mono_dir = sys.argv[1], sys.argv[2]
    faces = []
    for path, weight, codes in cut(sans_dir, "IBMPlexSans", "Lecture Sans", SANS):
        faces.append(("Lecture Sans", "normal", weight, path.name, codes))
    for path, weight, codes in cut(sans_dir, "IBMPlexSans", "Lecture Sans", SANS_ITALIC, italic=True):
        faces.append(("Lecture Sans", "italic", weight, path.name, codes))
    for path, weight, codes in cut(mono_dir, "IBMPlexMono", "Lecture Mono", MONO):
        faces.append(("Lecture Mono", "normal", weight, path.name, codes))
    css = ["/* Written by fonts/make-lecture-fonts.py: do not edit. */"]
    for family, style, weight, name, codes in faces:
        css.append(
            f"@font-face {{ font-family: '{family}'; font-style: {style}; font-weight: {weight}; font-display: swap;\n"
            f"  src: url('./fonts/{name}') format('woff2');\n"
            f"  unicode-range: {unicode_range(codes)}; }}"
        )
    (OUT.parent / "fonts-2027-faces.css").write_text("\n".join(css) + "\n", encoding="utf8")
    for family, style, weight, name, codes in faces:
        print(f"{name}: {len(codes)} characters, {(OUT / name).stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
