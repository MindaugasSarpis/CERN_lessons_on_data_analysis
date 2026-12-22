"""The figures' typeface for the interactive components, as web fonts.

The static figures set their text in STIX General (style.py); the
interactive components (lectures/content/components/*.vue) draw their plots
as SVG in the page, so they need the same face as a web font. This module
writes three WOFF2 files beside the components' stylesheet,
lectures/content/components/figure-look/: regular, italic and bold, made
from the faces style.use() registers (Matplotlib's STIX General, completed
with the thin spaces and subscript digits, the italic with its upright
symbols), cut down to the characters a plot label needs (Latin, Greek,
punctuation, sub- and superscripts, arrows, mathematical operators).

Licence: the STIX fonts are under the SIL Open Font License 1.1 with the
Reserved Font Names "STIX Fonts" and "TM Math" (Matplotlib's LICENSE_STIX,
copied to figure-look/OFL.txt). A cut-down copy is a Modified Version, so
the files carry the family name "Figure Serif", keep the copyright notice
and name the licence in their name table.

The slides' own faces lack some superscripts too. Space Grotesk and Space
Mono come from fontsource, whose files stop at Latin-1: ¹ ² ³ are in them,
⁰ and ⁴ ... ⁹ are not, so the 4 of 10⁴ came from a system font, larger than
the 2 of 10². build_superscripts() writes the missing ones as small WOFF2
files beside the theme's stylesheet (lectures/content/theme/styles/fonts/,
declared in fonts.css for the range U+2070-207F): ⁰, ⁴ ... ⁹ and ⁿ as the two
faces draw them (figures/fonts/, the upstream files), and ⁺ and ⁻, which
neither face has, drawn as bars as long as the face's own + and −, scaled
to the superscripts and as heavy as they are. Both faces are under the SIL
Open Font License 1.1, with no reserved font name (OFL-*.txt beside the
files); a file's name table keeps the copyright notice and says what it is.

    python figures/src/web_fonts.py    (fontTools with brotli: pip install brotli)

The output is byte-identical from run to run (the source's timestamps).
"""
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import style  # noqa: E402

OUT = style.ROOT / "lectures" / "content" / "components" / "figure-look"
FAMILY = "Figure Serif"
# Basic Latin, Latin-1, Latin Extended-A, Greek, general punctuation (the
# thin and narrow spaces, dashes, the ellipsis), super- and subscripts,
# letterlike symbols, arrows, mathematical operators.
UNICODES = [*range(0x20, 0x7F), *range(0xA0, 0x180), *range(0x370, 0x400),
            *range(0x2000, 0x2070), *range(0x2070, 0x20A0), *range(0x2100, 0x2150),
            *range(0x2190, 0x2200), *range(0x2200, 0x2300)]
LICENSE = ("This Font Software is licensed under the SIL Open Font License, "
           "Version 1.1. A subset of STIX General as bundled with Matplotlib, "
           "renamed: Reserved Font Names \"STIX Fonts\" and \"TM Math\".")
LICENSE_URL = "https://openfontlicense.org"
# (style name, weight class, source face, its upright face for completion,
#  the heavier face its missing superscripts are drawn from)
FACES = (("Regular", 400, "STIXGeneral.ttf", None, "STIXGeneralBol.ttf"),
         ("Italic", 400, "STIXGeneralItalic.ttf", "STIXGeneral.ttf", "STIXGeneralBolIta.ttf"),
         ("Bold", 700, "STIXGeneralBol.ttf", None, None))

# The slides' faces: the superscripts fontsource's Latin files leave out.
SUP_OUT = style.ROOT / "lectures" / "content" / "theme" / "styles" / "fonts"
SUPERSCRIPTS = [0x2070, *range(0x2074, 0x207C), 0x207F]     # ⁰ ⁴ ... ⁹ ⁺ ⁻ ⁿ
# (file stem, weight class, source file, the wght of a variable source)
SUP_FACES = (("SpaceGrotesk", 400, "SpaceGrotesk-Regular.ttf", 400),
             ("SpaceGrotesk", 500, "SpaceGrotesk-Regular.ttf", 500),
             ("SpaceGrotesk", 600, "SpaceGrotesk-Regular.ttf", 600),
             ("SpaceGrotesk", 700, "SpaceGrotesk-Regular.ttf", 700),
             ("SpaceMono", 400, "git/SpaceMono-Regular.ttf", None),
             ("SpaceMono", 700, "git/SpaceMono-Bold.ttf", None))


def _rename(font: TTFont, sub: str) -> None:
    name = font["name"]
    copyright_ = name.getDebugName(0)
    name.names = []
    full = FAMILY if sub == "Regular" else f"{FAMILY} {sub}"
    ps = f"{FAMILY.replace(' ', '')}-{sub}"
    for nid, value in ((0, copyright_), (1, FAMILY), (2, sub), (3, f"{ps};course"),
                       (4, full), (5, "Version 1.0; STIX General subset"), (6, ps),
                       (13, LICENSE), (14, LICENSE_URL)):
        if value:
            name.setName(value, nid, 3, 1, 0x409)


def build() -> list[Path]:
    OUT.mkdir(parents=True, exist_ok=True)
    written = []
    for sub, weight, src, upright, heavy in FACES:
        completed = style._stix_completed(style.STIX / src, style.STIX / upright if upright else None,
                                          style.STIX / heavy if heavy else None)
        font = TTFont(completed, recalcTimestamp=False)
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["*"]
        opts.name_IDs = ["*"]
        opts.notdef_outline = True
        opts.hinting = False
        opts.recalc_timestamp = False
        sub_ = subset.Subsetter(options=opts)
        sub_.populate(unicodes=UNICODES)
        sub_.subset(font)
        _rename(font, sub)
        font["head"].modified = font["head"].created  # the source's date: runs agree
        font["OS/2"].usWeightClass = weight
        font.flavor = "woff2"
        out = OUT / f"FigureSerif-{sub}.woff2"
        font.save(out)
        written.append(out)
        print(f"  + {out.relative_to(style.ROOT)} ({out.stat().st_size // 1024} kB)")
    return written


def _bounds(glyphs, name):
    from fontTools.pens.boundsPen import BoundsPen
    pen = BoundsPen(glyphs)
    glyphs[name].draw(pen)
    return pen.bounds


def _area(glyphs, name) -> float:
    from fontTools.pens.areaPen import AreaPen
    pen = AreaPen(glyphs)
    glyphs[name].draw(pen)
    return abs(pen.value)


def _add_superscript_signs(font: TTFont) -> None:
    """⁺ and ⁻ for a face that has superscript digits and no superscript
    signs. Bars as long as the face's + and −, at the scale of its ⁴ to its
    4 and at the mid-height of the ⁴; as heavy as the superscripts, which a
    designer draws heavier than a digit scaled down (the ink of the ⁴ against
    the ink of the scaled 4 says by how much). The advance is the scaled
    advance of the sign; in a monospaced face, the face's one advance."""
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    glyf, hmtx = font["glyf"], font["hmtx"]
    four, sup4, plus, minus = (cmap[cp] for cp in (ord("4"), 0x2074, ord("+"), 0x2212))
    _, lo4, _, hi4 = _bounds(glyphs, four)
    _, lo, _, hi = _bounds(glyphs, sup4)
    k = (hi - lo) / (hi4 - lo4)
    weight = _area(glyphs, sup4) / (k * k * _area(glyphs, four))
    x0, y0, x1, y1 = _bounds(glyphs, minus)
    thick = round(k * (y1 - y0) * weight)
    mono = glyphs[plus].width == glyphs[four].width == glyphs[sup4].width
    advance = glyphs[minus].width if mono else round(k * glyphs[minus].width)
    half = k * (x1 - x0) / 2
    cx, cy = advance / 2, (lo + hi) / 2
    a, b, c, d = round(cx - half), round(cx + half), round(cy - thick / 2), round(cy - thick / 2) + thick
    u, v = round(cx - thick / 2), round(cx - thick / 2) + thick
    e, f = round(cy - half), round(cy + half)
    shapes = {0x207B: [(a, c), (a, d), (b, d), (b, c)],
              0x207A: [(a, c), (a, d), (u, d), (u, f), (v, f), (v, d), (b, d), (b, c), (v, c), (v, e), (u, e), (u, c)]}
    order = list(font.getGlyphOrder())
    for cp, points in shapes.items():
        if cp in cmap:
            continue
        name = f"uni{cp:04X}"
        pen = TTGlyphPen(None)
        pen.moveTo(points[0])
        for point in points[1:]:
            pen.lineTo(point)
        pen.closePath()
        glyf[name] = glyph = pen.glyph()
        glyph.recalcBounds(glyf)
        hmtx[name] = (advance, glyph.xMin)
        order.append(name)
        for table in font["cmap"].tables:
            if table.isUnicode():
                table.cmap[cp] = name
    font.setGlyphOrder(order)


def build_superscripts() -> list[Path]:
    """The superscripts of SUPERSCRIPTS for the slides' two faces, one small
    WOFF2 per weight the theme loads (fonts.css)."""
    from fontTools.varLib.instancer import instantiateVariableFont
    SUP_OUT.mkdir(parents=True, exist_ok=True)
    written = []
    for stem, weight, src, wght in SUP_FACES:
        font = TTFont(style.FONTS / src, recalcTimestamp=False)
        if wght is not None:
            font = instantiateVariableFont(font, {"wght": wght})
        _add_superscript_signs(font)
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = []
        opts.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14]
        opts.notdef_outline = True
        opts.hinting = False
        opts.recalc_timestamp = False
        sub_ = subset.Subsetter(options=opts)
        sub_.populate(unicodes=SUPERSCRIPTS)
        sub_.subset(font)
        name = font["name"]
        version = name.getDebugName(5) or ""
        name.setName(f"{version}; the superscripts U+2070-207F only, with ⁺ and ⁻ added for the course's slides",
                     5, 3, 1, 0x409)
        font["head"].modified = font["head"].created
        font["OS/2"].usWeightClass = weight
        font.flavor = "woff2"
        out = SUP_OUT / f"{stem}-Superscripts-{weight}.woff2"
        font.save(out)
        written.append(out)
        print(f"  + {out.relative_to(style.ROOT)} ({out.stat().st_size} bytes)")
    return written


if __name__ == "__main__":
    build()
    build_superscripts()
