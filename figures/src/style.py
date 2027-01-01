"""Course figure style — the ONLY styling entry point for figure code.

v3 (10 Nov 2026), after the lecturer on Lecture 7: "This one looks
cartoonish, need a scientific one". Dark-transparent SVG figures for the dark
slide theme, drawn as a physics paper or a good scientific talk draws them:

- Type: STIX General, the Times-like face of the journals, bundled with
  Matplotlib (regular, italic, bold, bold italic), and maths in STIX too
  (mathtext "stix"), so a label and its formula are one type. STIX has no
  thin space, no subscript digits and of the superscripts only ¹ ² ³: use()
  registers a copy that adds them (U+2009, U+202F, U+2080-2089, U+2070,
  U+2074-2079, ⁺ and ⁻, made from its own space, digits and signs), so
  87 552, d₀ and 10⁴ come out in STIX, the 4 of 10⁴ as large and as heavy as
  the 2 of 10². There is no fallback face: a glyph STIX
  lacks makes Matplotlib warn "Glyph ... missing", a bug to fix in the
  module. Space Mono stays for code-like labels (family=MONO), the slides'
  code face.
- Colours: the background, text, dim and accent are read from the slides'
  tokens (lectures/content/theme/styles/tokens.css), never copied.
- The frame of a paper: all four spines, 0.8 pt, in the text colour; ticks
  pointing in on all four sides, major 5 pt and minor 2.5 pt, minor ticks
  shown; no grid; a frameless legend; titles in regular weight. save()
  drops minor ticks on an axis of categories (bar names, fixed ticks),
  where they mean nothing, and the tick marks of a side whose spine a
  module hides (a deliberate "no box" figure keeps no stray ticks); a grid
  a module draws goes behind the marks, the ticks otherwise over them.
- Marks: lines 1.5 pt, markers 5 pt, error-bar caps 2 pt.
- Sizes for a projector: an inch of figure is 90 px of the 980 px slide
  canvas (scripts/measure-figures.mjs), so an 11 pt tick label reads at the
  size of a slide caption, axis labels 12.5 pt. Automatic ticks are counted
  as for 9.75 pt labels, and save() steps the labels of a crowded axis back
  towards 10 pt, so the type neither drops ticks nor makes them collide.
- The categorical cycle: Okabe-Ito brightened for near-black, the course cyan
  first. Each slot keeps its hue (the slides say "the orange line", "the pink
  line"); the steps are set so that neighbours stay apart for protan and
  deutan readers, and the last is no longer darker than the rest. Dataviz
  validate_palette.js, dark, surface #050507: adjacent CVD dE >= 8.8, normal
  >= 16.1; the first three (three-group scatters) pass all pairs too. Its
  lightness band (0.48-0.67, for dashboards) fails by design: the course
  cyan is L 0.83 and every slot sits in 0.68-0.90, bright on near-black.
- save() refuses a bitmap: an imshow, a rasterized artist or a filter embeds
  a PNG in the SVG, which blurs when the slide scales.

The 2027 edition (design 6.5 of 17 Dec 2026). edition(2027) switches the two
things that differ between the editions' modules, the default colour cycle
and BAD; build.py calls it for a family pNN and edition(2026) for the others,
so a 2026 family regenerates byte for byte as before:

- Series colours C1 ... C6 (SERIES), read from the tokens --c1 ... --c6, so a
  static figure, a demo and a slide name one colour by one token. C1 is the
  course cyan (--accent); then coral, mint, violet, blue, ochre. The set
  was chosen with the meaning colours on the same slide in mind: no series
  colour may read as --warn (amber, a failure) or --ok (teal, a check
  passed), which the 2026 cycle's orange, yellow, green and pink did.
  figures/src/palette_check.py prints the distances (OKLab x 100, Machado
  2009 for protan and deutan, on #050507): every pair of series >= 9.0,
  every series against --warn >= 11.4, against --ok >= 8.0, against --dim
  >= 8.1. CYCLE stays the 2026 cycle for the 2026 modules.
- One colour for a failure, WARN (--warn), in figures, slides and demos
  alike; OK is --ok. In a 2027 module BAD is WARN. The 47 figures of 2026
  that mark a mistake with style.BAD keep their red (#f47069) until their
  family is redrawn for 2027: beside the 2026 cycle's orange and yellow an
  amber mark would not read.
- panel_label(ax, text) is the only text above an axes: a short label at
  the left end of the frame. The slide's title is the figure's title, so
  save() refuses a suptitle and any axes title not made by panel_label
  (LookError), as it refuses a bitmap. The 2026 figures that carry a title
  are listed in legacy_titles.json and pass until they are redrawn; the list
  only shrinks.
- One diagram variant for box-and-arrow figures (Git, chains, hardware
  blocks): diagram() and its helpers dbox, darrow, dtext, dcode, drawn in
  slide pixels. Its face is the slides' sans, Space Grotesk, with Space
  Mono for code: a diagram is read as part of the slide's text, a plot as a
  figure of a paper (STIX).
"""
import hashlib
import json
import math
import os
import re
import tempfile
from collections import Counter
from pathlib import Path

import matplotlib as mpl
import matplotlib.axis as maxis
import matplotlib.category as mcategory
import matplotlib.font_manager as fm
import matplotlib.image as mimage
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.container import BarContainer
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "lectures" / "content" / "public" / "figures"
FONTS = Path(__file__).resolve().parents[1] / "fonts"
TOKENS_FILE = ROOT / "lectures" / "content" / "theme" / "styles" / "tokens.css"

# The size in inches of each figure that fills the rest of its slide (the
# slide has `class: fill`): its box on the slide, measured by
# scripts/measure-figures.mjs. save() draws a listed figure at that size, so
# it fills its box; constrained layout re-flows it. Unlisted figures keep the
# figsize their module gives them.
SIZES_FILE = Path(__file__).resolve().parent / "sizes.json"
SIZES = json.loads(SIZES_FILE.read_text()) if SIZES_FILE.exists() else {}
# The 2026 figures that carry a suptitle or an axes title (recorded on 21 Dec
# 2026 from every family). save() lets these names through; a name leaves the
# list when its figure is redrawn without the title, and none is added.
LEGACY_TITLES_FILE = Path(__file__).resolve().parent / "legacy_titles.json"
LEGACY_TITLES = (set(json.loads(LEGACY_TITLES_FILE.read_text()))
                 if LEGACY_TITLES_FILE.exists() else set())


def _tokens(path: Path) -> dict:
    """The custom properties of tokens.css, {'bg': '#050507', ...}."""
    css = re.sub(r"/\*.*?\*/", "", path.read_text(), flags=re.S)
    return {m[1]: m[2].strip() for m in re.finditer(r"--([\w-]+)\s*:\s*([^;]+);", css)}


def _over(rgba: str, bg: str) -> str:
    """An rgba() token as the solid hex it shows on the background bg."""
    *rgb, a = (float(v) for v in re.findall(r"[\d.]+", rgba))
    base = (int(bg[i:i + 2], 16) for i in (1, 3, 5))
    return "#" + "".join(f"{round(a * c + (1 - a) * b):02x}" for c, b in zip(rgb, base))


_T = _tokens(TOKENS_FILE)
# FIGURES_MEDIUM=print (build.py --medium print): the same figure functions drawn for
# the PDF of the lecture notes: the light palette of presentation-style
# (tokens.json, "light"), PDF files into lectures/book/figures/, and a canvas
# at most PRINT_WIDTH_IN wide, so that the type reads on paper. Without it
# nothing changes: the slides' SVGs come out byte for byte as before.
PRINT = os.environ.get("FIGURES_MEDIUM") == "print"
PRINT_WIDTH_IN = 7.2   # shown 15 cm wide: a 12 pt label reads as 9.8 pt
PRINT_SIZES = {"viz_p09_intervals": (8.8, 3.57), "viz_p09_propagate": (9.4, 3.8)}  # too full for it
if PRINT:
    _T |= {"bg": "#ffffff", "fg": "#1a1a1a", "fg-2": "#404040", "dim": "#666666",
           "accent": "#0b5c8a", "warn": "#b85e13", "ok": "#005e50",
           "hair": "rgba(102, 102, 102, 0.18)", "hair-strong": "rgba(102, 102, 102, 0.34)",
           "c1": "#0b5c8a", "c2": "#a8442a", "c3": "#2f7048", "c4": "#6963ec",
           "c5": "#4e0060", "c6": "#5a3700"}
    OUT = ROOT / "lectures" / "book" / "figures"
BG = _T["bg"]          # the slide background: the canvas of an opaque figure
FG = _T["fg"]          # text, the frame and its ticks
FG2 = _T["fg-2"]       # secondary text that must still read on a projector
DIM = _T["dim"]        # captions, de-emphasised marks
ACCENT = _T["accent"]  # course cyan, the first series colour
GRID = _over(_T["hair-strong"], BG)  # hairline grid: the slides' strong hairline
WARN = _T["warn"]      # a failure, a mistake, a value that is wrong
OK = _T["ok"]          # a check that passed
BAD_2026 = "#f47069"   # the 'wrong' highlight of the 2026 figures (What's Wrong panels)
BAD = BAD_2026         # edition(2027) makes it WARN
# The 2026 cycle, kept for the 2026 modules (their slides name its hues).
CYCLE = [ACCENT, "#f8b64f", "#6edb98", "#e88bc0", "#8a9cfc", "#f1e075", "#e67502"]
# The 2027 series colours, the tokens --c1 ... --c6 (see the docstring).
C1, C2, C3, C4, C5, C6 = SERIES = [_T[f"c{k}"] for k in range(1, 7)]
assert C1 == ACCENT, "tokens.css: --c1 is the course cyan, the value of --accent"
MARK = C3  # the one item a figure reads out (a marked bin, group or outlier): --mark
assert len({*SERIES, WARN, OK, DIM, FG}) == 10, "tokens.css: a series colour repeats another"

TICK_PT = 11           # tick labels; save() steps a crowded axis down to TICK_MIN_PT
TICK_MIN_PT = 10       # the old size: no figure gets smaller ticks than before
TICK_COUNT_PT = 9.75   # automatic ticks are counted as for labels this size
SERIF = "STIXGeneral"  # the figures' text face, Times-like as in a journal
SANS = SERIF           # v2's name for the text face, kept for the modules that use it
MONO = "Space Mono"    # code-like labels: family=style.MONO, or family="monospace"
THIN = " "        # thin space (the STIX copy of use() adds it)
MINUS = "−"       # the true minus sign

STIX = Path(mpl.get_data_path()) / "fonts" / "ttf"
STIX_FILES = ("STIXGeneral.ttf", "STIXGeneralItalic.ttf",
              "STIXGeneralBol.ttf", "STIXGeneralBolIta.ttf")
SPACES = {0x2009: 1 / 6, 0x202F: 1 / 6, 0x2006: 1 / 6, 0x200A: 1 / 10}  # em


def _save_font(font, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(f"{out.name}.{os.getpid()}.tmp")
    font.save(tmp)
    tmp.replace(out)
    return out


def _bounds(glyphs, name: str):
    """(xMin, yMin, xMax, yMax) of a glyph's outline."""
    from fontTools.pens.boundsPen import BoundsPen
    pen = BoundsPen(glyphs)
    glyphs[name].draw(pen)
    return pen.bounds


def _stix_completed(src: Path, upright: Path | None = None, heavy: Path | None = None) -> Path:
    """A copy of the STIX face src with the thin spaces of SPACES, the
    subscript digits U+2080-2089 (its own digits at 0.6, dropped 0.14 em)
    and the superscripts it lacks (⁰, ⁴ ... ⁹, ⁺, ⁻, at the size of its ²:
    see below), cached in the temp dir. An italic face also takes every
    symbol it lacks (the italics have no arrows, no ≈ ≤ ≥ √) from its
    upright face, upright as a typesetter sets them. Same family and
    PostScript names: the glyphs it shares with the bundled file are the
    same outlines."""
    data = src.read_bytes() + b"".join(p.read_bytes() for p in (upright, heavy) if p)
    key = hashlib.sha1(data).hexdigest()[:10]
    out = Path(tempfile.gettempdir()) / "cern-course-fonts" / f"{src.stem}-{key}-v3.ttf"
    if out.exists():
        return out
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    from fontTools.ttLib import TTFont
    from fontTools.ttLib.tables._g_l_y_f import Glyph
    font = TTFont(src)
    upm = font["head"].unitsPerEm
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    glyf, hmtx = font["glyf"], font["hmtx"]
    order = list(font.getGlyphOrder())
    added = {}

    def copied(name: str, source: str, k: float = 1, dx: float = 0, dy: float = 0,
               width: float | None = None, of=None) -> None:
        """A new glyph `name`: the outline of `source` (of this face, or of
        the glyph set `of`) at the scale k, moved by (dx, dy)."""
        of = of or glyphs
        rec = DecomposingRecordingPen(of)
        of[source].draw(rec)
        pen = TTGlyphPen(None)
        rec.replay(TransformPen(pen, (k, 0, 0, k, dx, dy)))
        glyf[name] = glyph = pen.glyph()
        glyph.recalcBounds(glyf)
        hmtx[name] = (round(of[source].width * k if width is None else width), getattr(glyph, "xMin", 0))

    if upright:
        donor = TTFont(upright)
        dglyphs = donor.getGlyphSet()
        for cp, dname in donor.getBestCmap().items():
            if cp in cmap or not 0x2000 <= cp <= 0xFFFF:
                continue
            copied(f"up{cp:04X}", dname, of=dglyphs)
            added[cp] = f"up{cp:04X}"
        cmap = {**cmap, **added}
    for cp, em in SPACES.items():
        if cp not in cmap:
            name = f"space{cp:04X}"
            glyf[name] = Glyph()
            hmtx[name] = (round(em * upm), 0)
            added[cp] = name
    for i in range(10):
        cp = 0x2080 + i
        if cp in cmap or ord(str(i)) not in cmap:
            continue
        copied(f"sub{i}", cmap[ord(str(i))], 0.6, dy=-0.14 * upm)
        added[cp] = f"sub{i}"
    # The superscripts STIX lacks. It has ¹ ² ³ and no ⁰, ⁴ ... ⁹, ⁺ or ⁻: a
    # 10⁴ beside a 10² took its 4 from another face, in another size. The
    # missing ones are digits and signs at the height, width and place of
    # the face's own ². STIX draws its ¹ ² ³ as heavy as its bold digits
    # scaled down, so a regular face takes them from its bold face (heavy);
    # a bold face from itself.
    if {0xB2, ord("2"), 0x2212} <= cmap.keys():
        hfont = TTFont(heavy) if heavy else font
        hglyphs, hcmap = hfont.getGlyphSet(), hfont.getBestCmap()
        _, lo, _, hi = _bounds(glyphs, cmap[0xB2])
        _, lo2, _, hi2 = _bounds(hglyphs, hcmap[ord("2")])
        k = (hi - lo) / (hi2 - lo2)
        width = glyphs[cmap[0xB2]].width
        _, mlo, _, mhi = _bounds(hglyphs, hcmap[0x2212])
        mid = (lo + hi) / 2 - k * (mlo + mhi) / 2           # a sign at mid-height of the raised digits
        for cp, ch in [(0x2070, "0"), *((0x2070 + i, str(i)) for i in range(4, 10)), (0x207A, "+"), (0x207B, chr(0x2212))]:
            if cp in cmap or ord(ch) not in hcmap:
                continue
            source = hcmap[ord(ch)]
            if ch.isdigit():                                 # in the room of the ², centred
                copied(f"sup{cp:04X}", source, k, dx=(width - k * hglyphs[source].width) / 2, dy=lo - k * lo2, width=width, of=hglyphs)
            else:
                copied(f"sup{cp:04X}", source, k, dy=mid, of=hglyphs)
            added[cp] = f"sup{cp:04X}"
    order.extend(added.values())
    font.setGlyphOrder(order)
    for table in font["cmap"].tables:
        if table.isUnicode():
            table.cmap.update(added)
    return _save_font(font, out)


if not hasattr(maxis.Axis, "_mpl_tick_label_size"):  # once, even if style is reloaded
    maxis.Axis._mpl_tick_label_size = maxis.Axis._get_tick_label_size


def _density_size(axis, axis_name):
    """Matplotlib counts automatic ticks by the label size, so 11 pt labels
    alone dropped ticks (a log colour bar lost two of its four decades).
    Counted as at TICK_COUNT_PT, 283 of the 284 figures (10 Nov 2026) keep
    exactly the ticks they had with 10 pt labels on their slightly longer
    axes; one gains intermediate ticks, none loses one."""
    return min(axis._mpl_tick_label_size(axis_name), TICK_COUNT_PT)


_registered = False


def _register_fonts() -> None:
    """The completed STIX faces, put first so that "STIXGeneral" (text and
    mathtext alike) finds them before the bundled files, and Space Mono."""
    global _registered
    if _registered:
        return
    regular, italic, bold, bolditalic = (STIX / name for name in STIX_FILES)
    for src, upright, heavy in ((regular, None, bold), (italic, regular, bolditalic),
                                (bold, None, None), (bolditalic, bold, None)):
        path = str(_stix_completed(src, upright, heavy))
        fm.fontManager.addfont(path)
        entry = next(e for e in fm.fontManager.ttflist if e.fname == path)
        fm.fontManager.ttflist.remove(entry)
        fm.fontManager.ttflist.insert(0, entry)
    for path in (FONTS / "git" / "SpaceMono-Regular.ttf", FONTS / "git" / "SpaceMono-Bold.ttf"):
        fm.fontManager.addfont(str(path))
    fm.fontManager._findfont_cached.cache_clear()
    _registered = True


def edition(year: int) -> None:
    """What differs between the editions' modules: from 2027 the default
    cycle is SERIES and BAD is WARN; before, CYCLE and the red of 2026."""
    global BAD
    new = year >= 2027
    BAD = WARN if new else BAD_2026
    mpl.rcParams["axes.prop_cycle"] = mpl.cycler(color=SERIES if new else CYCLE)


def use(year: int = 2026) -> None:
    """Set the course style; year is the edition of the module that draws
    (see edition())."""
    _register_fonts()
    maxis.Axis._get_tick_label_size = _density_size
    mpl.rcParams.update({
        "figure.facecolor": "none", "axes.facecolor": "none",
        "savefig.facecolor": "none", "savefig.transparent": True,
        # Type: STIX for text and maths, no fallback face (see the docstring).
        "font.family": [SERIF],
        "font.monospace": [MONO, "DejaVu Sans Mono"],
        "font.size": 11,
        "mathtext.fontset": "stix",
        "axes.unicode_minus": True,
        "text.color": FG, "axes.labelcolor": FG, "axes.titlecolor": FG,
        "axes.edgecolor": FG, "xtick.color": FG, "ytick.color": FG,
        # Sizes for a projector; titles in regular weight, as in a paper.
        "axes.titlesize": 14, "axes.titleweight": "normal", "axes.titlepad": 7,
        "figure.titlesize": 14, "figure.titleweight": "normal",
        "axes.labelsize": 12.5, "axes.labelpad": 4,
        "xtick.labelsize": TICK_PT, "ytick.labelsize": TICK_PT,
        "legend.fontsize": 11, "legend.title_fontsize": 11,
        # The frame of a paper: four spines, ticks in on every side, minor
        # ticks shown, no grid.
        "axes.linewidth": 0.8,
        "axes.spines.top": True, "axes.spines.right": True,
        "xtick.direction": "in", "ytick.direction": "in",
        "xtick.top": True, "ytick.right": True,
        "xtick.minor.visible": True, "ytick.minor.visible": True,
        "xtick.major.size": 5, "ytick.major.size": 5,
        "xtick.minor.size": 2.5, "ytick.minor.size": 2.5,
        "xtick.major.width": 0.8, "ytick.major.width": 0.8,
        "xtick.minor.width": 0.7, "ytick.minor.width": 0.7,
        "xtick.major.pad": 5, "ytick.major.pad": 5,
        "xtick.minor.pad": 5, "ytick.minor.pad": 5,
        "axes.grid": False, "grid.color": GRID, "grid.linewidth": 0.6,
        "axes.axisbelow": "line",   # ticks over a filled bar, as the frame is
        # Marks: thin lines, small markers, short caps.
        "axes.prop_cycle": mpl.cycler(color=CYCLE),
        "lines.linewidth": 1.5, "lines.markersize": 5,
        "lines.markeredgewidth": 0.8,
        "lines.solid_capstyle": "butt",
        "errorbar.capsize": 2,
        "patch.linewidth": 0.8,
        "hatch.linewidth": 0.6,
        "boxplot.flierprops.markersize": 4,
        "legend.frameon": False, "legend.handlelength": 1.8,
        "legend.borderaxespad": 0.6,
        # "path": embed text as vector outlines. SVGs load via <img>, which
        # cannot see the page's webfonts, and the outlines carry true STIX.
        "svg.fonttype": "path",
        "pdf.fonttype": 42,
        "svg.hashsalt": "cern-course",  # deterministic element ids across runs
        "figure.constrained_layout.use": True,
    })
    edition(year)


def new_fig(w: float = 7, h: float = 4.2):
    fig, ax = plt.subplots(figsize=(w, h))
    return fig, ax


def thousands(x: float, decimals: int = 0, *, group4: bool = False) -> str:
    """A number as the slides write it: 87 552 with a thin space, a true
    minus, four digits whole (3646) unless group4. thousands(-0.5, 1) is
    '−0.5'."""
    s = f"{abs(x):.{decimals}f}"
    whole, _, frac = s.partition(".")
    if len(whole) > (3 if group4 else 4):
        whole = f"{int(whole):,}".replace(",", THIN)
    sign = MINUS if x < 0 and float(s) != 0 else ""
    return sign + whole + ("." + frac if frac else "")


def signed(x: float, decimals: int = 2) -> str:
    """A number with its sign always written, as a miss or a slope is:
    signed(1.32) is '+1.32', signed(-0.954) is '−0.95', and a value that
    rounds to zero is '0.00', without a sign."""
    s = thousands(x, decimals)
    return s if s.startswith(MINUS) or float(f"{abs(x):.{decimals}f}") == 0 else "+" + s


def pm(value: float, sigma: float, *, sign: bool = False, sig: int = 2) -> str:
    """A result with its uncertainty, the ± given to sig significant digits
    (two, by the course's registry) and the value to the same decimal place,
    a space on each side of ±: pm(0.3934, 0.0571, sign=True) is
    '+0.393 ± 0.057', pm(8.0326, 0.2381) is '8.03 ± 0.24'."""
    if not sigma > 0:
        raise ValueError("pm: the uncertainty must be positive")
    decimals = sig - 1 - math.floor(math.log10(sigma))
    if float(f"{sigma:.{max(decimals, 0)}f}") >= 10 ** (sig - decimals):   # 0.0996 -> 0.10
        decimals -= 1
    decimals = max(decimals, 0)
    left = signed(value, decimals) if sign else thousands(value, decimals)
    return f"{left} ± {thousands(sigma, decimals)}"


class ThousandsFormatter(mticker.Formatter):
    """Tick labels written with thousands(); an axis that reaches 10 000
    groups its four-digit ticks too, so one axis has one style.
        ax.yaxis.set_major_formatter(style.ThousandsFormatter())"""

    def __init__(self, decimals: int = 0):
        self.decimals = decimals

    def __call__(self, x, pos=None):
        group4 = any(abs(v) >= 1e4 for v in self.locs)
        return thousands(x, self.decimals, group4=group4)


class StyleError(RuntimeError):
    """save() refused a figure and wrote nothing."""


class FidelityError(StyleError):
    """A figure would put a bitmap on a slide."""


class LookError(StyleError):
    """A figure carries a title of its own: a suptitle, or an axes title
    that panel_label did not make."""


PANEL_PT = 12.5        # a panel label: the size of an axis label


def panel_label(ax, text: str, *, color=None, size: float = PANEL_PT):
    """The only text above an axes: a short label at the left end of its
    frame ("A: a = 0, b = 8", "pull"), regular weight, in the text colour or
    the colour of the series it names. The slide's title is the figure's
    title, so there is no centred title and no suptitle; save() refuses
    both. Returns the Text."""
    label = ax.set_title(text, loc="left", fontsize=size, fontweight="normal",
                         color=color or FG, pad=6)
    label._course_panel_label = True
    return label


def _titles(fig) -> list:
    """The titles in fig that save() refuses: a suptitle, and each axes title
    (centre, left or right) that panel_label did not make."""
    found = []
    sup = getattr(fig, "_suptitle", None)
    if sup is not None and sup.get_visible() and sup.get_text().strip():
        found.append(f"a suptitle ({sup.get_text().strip()[:40]!r})")
    for ax in fig.axes:
        if not ax.get_visible():
            continue
        for where, t in (("centred", ax.title), ("left", getattr(ax, "_left_title", None)),
                         ("right", getattr(ax, "_right_title", None))):
            if t is None or not t.get_visible() or not t.get_text().strip():
                continue
            if getattr(t, "_course_panel_label", False):
                continue
            found.append(f"a {where} axes title ({t.get_text().strip()[:40]!r})")
    return found


def _bitmaps(fig) -> list:
    """What in fig the SVG backend would embed as a PNG. An artist that is
    not drawn (hidden, or in a hidden Axes) does not count: beyond.as_cells
    keeps an image hidden as the scale of its colour bar."""
    found = Counter()
    for a in fig.findobj():
        ax = getattr(a, "axes", None)  # a figure's .axes is a list
        if not a.get_visible() or (hasattr(ax, "get_visible") and not ax.get_visible()):
            continue
        kind = type(a).__name__
        if isinstance(a, (mimage.AxesImage, mimage.FigureImage, mimage.BboxImage)):
            found[f"an image ({kind}: imshow, figimage or OffsetImage)"] += 1
        elif a.get_rasterized():
            found[f"rasterized=True on {kind}"] += 1
        elif a.get_agg_filter() is not None:
            found[f"an agg_filter on {kind}"] += 1
    for ax in fig.axes:
        if ax.get_rasterization_zorder() is not None:
            found["Axes.set_rasterization_zorder"] += 1
    return [f"{n} x {what}" for what, n in found.items()]


def _bar_axes(ax) -> set:
    """The category axes of ax's bar charts: 'x' under vertical bars that
    stand apart (a histogram's bars touch, and its axis is a scale)."""
    found = set()
    for c in ax.containers:
        if not isinstance(c, BarContainer) or len(c.patches) < 2:
            continue
        horiz = c.orientation == "horizontal"
        boxes = [p.get_bbox() for p in c.patches]
        mids = sorted({round((b.y0 + b.y1 if horiz else b.x0 + b.x1) / 2, 9) for b in boxes})
        width = max(abs(b.height if horiz else b.width) for b in boxes)
        steps = [b - a for a, b in zip(mids, mids[1:]) if b > a]
        if steps and width < 0.95 * min(steps):
            found.add("y" if horiz else "x")
    return found


def _ticks_on_frame(fig) -> None:
    """Minor ticks belong to a numeric scale: none on an axis of categories
    (bar names, fixed tick positions) or on a polar axes, where the default
    minor locator would only cut the space between two names. And no tick
    mark where a module took the spine away: a tick stands on its frame."""
    for ax in fig.axes:
        if ax.name == "3d":
            continue
        bars = _bar_axes(ax) if ax.name == "rectilinear" else set()
        for axis in (ax.xaxis, ax.yaxis):
            if not isinstance(axis.get_minor_locator(), mticker.AutoMinorLocator):
                continue
            major = axis.get_major_locator()
            if ax.name != "rectilinear" or axis.axis_name in bars or isinstance(
                    major, (mticker.FixedLocator, mticker.IndexLocator, mcategory.StrCategoryLocator)):
                axis.set_minor_locator(mticker.NullLocator())
        if ax.name != "rectilinear" or "outline" in ax.spines:
            continue  # a colour bar hides its four spines behind its outline
        # The ticks stand over a filled bar (axes.axisbelow "line"), but a
        # grid a module asks for goes behind every mark.
        if any(line.get_visible() for axis in (ax.xaxis, ax.yaxis)
               for line in axis.get_gridlines()):
            ax.set_axisbelow(True)
        for side, axis in (("top", "x"), ("bottom", "x"), ("left", "y"), ("right", "y")):
            spine = ax.spines.get(side)
            if spine is not None and not spine.get_visible():
                ax.tick_params(axis=axis, which="both", **{side: False})


def _crowded(axis, renderer) -> bool:
    """Do neighbouring drawn tick labels of axis overlap, or (along x) stand
    closer than 0.15 of their size? Rotated labels are not judged."""
    lo, hi = sorted(axis.get_view_interval())
    tol = (hi - lo) * 1e-9
    ticks = [t for t in axis.get_major_ticks() if lo - tol <= t.get_loc() <= hi + tol]
    horiz = axis.axis_name == "x"
    for row in ([t.label1 for t in ticks], [t.label2 for t in ticks]):
        row = [t for t in row if t.get_visible() and t.get_text().strip()]
        if len(row) < 2 or any(t.get_rotation() % 180 for t in row):
            continue
        boxes = sorted((t.get_window_extent(renderer) for t in row),
                       key=lambda b: b.x0 if horiz else b.y0)
        gap = 0.15 * row[0].get_size() * axis.get_figure(root=True).dpi / 72
        for a, b in zip(boxes, boxes[1:]):
            if (b.x0 - a.x1 < gap) if horiz else (b.y0 < a.y1):
                return True
    return False


def _fit_ticks(fig, name: str) -> None:
    """Step the tick labels of a crowded axis down by half a point, to
    TICK_MIN_PT, so the bigger type never makes neighbours collide."""
    start = {}
    for _ in range(int((TICK_PT - TICK_MIN_PT) * 2)):
        fig.draw_without_rendering()
        renderer = fig._get_renderer()
        shrunk = False
        for ax in fig.axes:
            if ax.name == "3d":
                continue
            for axis in (ax.xaxis, ax.yaxis):
                size = axis.get_majorticklabels()[0].get_size() if axis.get_majorticklabels() else 0
                if size - 0.5 >= TICK_MIN_PT and _crowded(axis, renderer):
                    start.setdefault(axis, size)
                    axis.set_tick_params(labelsize=size - 0.5)
                    shrunk = True
        if not shrunk:
            break
    for axis, size in start.items():
        print(f"  ~ {name}: crowded {axis.axis_name} tick labels "
              f"{size:g} -> {axis.get_majorticklabels()[0].get_size():g} pt")


def save(fig, name: str, *, opaque: bool = False, tight: bool = True) -> None:
    """opaque: solid slide-background canvas (for v-click layer stacks that
    must cover the layer below). tight=False: keep the full fixed canvas (for
    stage sets that must align pixel-perfectly when stacked).

    Raises FidelityError, and writes nothing, if the figure holds a bitmap:
    every figure reaches its slide as vector. Draw a grid with pcolormesh,
    hexbin or contourf, drop rasterized=True, and give a colour bar
    cb.solids.set_rasterized(False) (Matplotlib rasterizes one of 50+ colours).

    Raises LookError, and writes nothing, if the figure has a suptitle or an
    axes title that panel_label() did not make: the slide's title is the
    figure's title. (The 2026 names of legacy_titles.json pass.)"""
    bitmaps = _bitmaps(fig)
    if bitmaps:
        plt.close(fig)
        raise FidelityError(f"{name}: would embed a bitmap in its SVG: " + "; ".join(bitmaps))
    titles = _titles(fig) if name not in LEGACY_TITLES else []
    if titles:
        plt.close(fig)
        raise LookError(f"{name}: no title inside a figure (the slide has it); use "
                        "style.panel_label(ax, text) for a panel's label: " + "; ".join(titles))
    if getattr(fig, "_course_diagram", False):
        tight = False      # a diagram keeps the canvas it was laid out on
    OUT.mkdir(parents=True, exist_ok=True)
    if name in SIZES:
        fig.set_size_inches(*SIZES[name])
    if PRINT:
        w, h = fig.get_size_inches()
        fig.set_size_inches(PRINT_SIZES.get(name, (min(w, PRINT_WIDTH_IN), h)))
    _ticks_on_frame(fig)
    _fit_ticks(fig, name)
    kw = {"format": "svg", "metadata": {"Date": None}}
    if tight:
        kw["bbox_inches"] = "tight"
        # The tight box counts an axis label by its middle only, so a label
        # wider than its axes (a narrow panel at the edge) was cut off. The
        # list replaces Matplotlib's default one, so it starts from it.
        # A 3D Axes (axison False, _axis3don True) counts its labels
        # too, z included: its z label was cut to a sliver.
        kw["bbox_extra_artists"] = fig.get_default_bbox_extra_artists() + [
            axis.label for ax in fig.axes
            if ax.get_visible() and (ax.axison or getattr(ax, "_axis3don", False))
            for axis in (ax.xaxis, ax.yaxis, getattr(ax, "zaxis", None))
            if axis is not None and axis.get_visible() and axis.label.get_visible()
            and axis.label.get_text().strip()]
    if opaque:
        kw["transparent"] = False
        kw["facecolor"] = BG
        fig.patch.set_facecolor(BG)
    # metadata Date=None: drop the embedded timestamp so repeated builds are
    # byte-identical (otherwise every run dirties all 80+ committed SVGs).
    if PRINT:
        kw |= {"format": "pdf", "metadata": {"CreationDate": None}}
    out = OUT / f"{name}.{kw['format']}"
    fig.savefig(out, **kw)
    plt.close(fig)
    print(f"  + {out.name}")


# ---- the diagram variant ---------------------------------------------------------
# Box-and-arrow figures (Git, chains, hardware blocks). One unit is one pixel
# of the 980 x 551 slide canvas, y downwards, so a size below reads as on the
# slide: text 16 px is the slide's card text, 14 px its code. Face: the
# slides' sans, Space Grotesk (regular and bold, cut from the variable font
# of figures/fonts), and Space Mono for code; both embedded as outlines.
DIAGRAM_SANS = "Space Grotesk"
PX = 1 / 90            # one slide pixel in inches
PX_PT = 72 * PX        # ... and in points: 16 px text is 12.8 pt
HAIR = _over(_T["hair-strong"], BG)   # the edge of a plain box: the slides' strong hairline
_diagram_fonts = {}


def _grotesk(weight: int) -> Path:
    """Space Grotesk at one weight, a static cut of the variable font, cached
    in the temp dir under a PostScript name of its own (two cuts with one
    name would share their outlines in an SVG)."""
    src = FONTS / "SpaceGrotesk-Regular.ttf"
    key = hashlib.sha1(src.read_bytes()).hexdigest()[:10]
    out = Path(tempfile.gettempdir()) / "cern-course-fonts" / f"SpaceGrotesk-{weight}-{key}-d1.ttf"
    if out.exists():
        return out
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    font = instantiateVariableFont(TTFont(src), {"wght": weight})
    font["OS/2"].usWeightClass = weight
    for record in font["name"].names:
        if record.nameID == 6:
            record.string = f"SpaceGroteskDiagram-{weight}"
        elif record.nameID in (1, 4, 16):
            record.string = f"Space Grotesk Diagram {weight}"
    return _save_font(font, out)


def diagram_font(kind: str = "sans") -> FontProperties:
    """The faces of a diagram: "sans", "bold" (Space Grotesk 400 and 700),
    "mono", "monobold" (Space Mono)."""
    if kind not in _diagram_fonts:
        path = {"sans": lambda: _grotesk(400), "bold": lambda: _grotesk(700),
                "mono": lambda: FONTS / "git" / "SpaceMono-Regular.ttf",
                "monobold": lambda: FONTS / "git" / "SpaceMono-Bold.ttf"}[kind]()
        _diagram_fonts[kind] = FontProperties(fname=str(path))
    return _diagram_fonts[kind]


def diagram(w: float = 846, h: float = 386):
    """A canvas of w x h slide pixels for a box-and-arrow figure, no axes,
    y downwards. 846 x 386 is the box under a slide's title; 554 x 383 the
    figure column of a grid-side. save() keeps the whole canvas."""
    fig = plt.figure(figsize=(w * PX, h * PX), layout="none")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, w), ylim=(h, 0))
    ax.axis("off")
    fig._course_diagram = True
    return fig, ax


def _tint(color: str, alpha: float) -> str:
    rgb = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return _over("rgba({}, {}, {}, {})".format(*rgb, alpha), BG)


def dtext(ax, x, y, s, *, size: float = 16, color=None, kind: str = "sans",
          ha: str = "left", va: str = "baseline", **kw):
    """Text of size px (16 = the slide's card text) at (x, y)."""
    return ax.text(x, y, s, fontsize=size * PX_PT, color=color or FG,
                   fontproperties=diagram_font(kind), ha=ha, va=va, **kw)


def dcode(ax, x, y, s, *, size: float = 14, color=None, bold: bool = False, **kw):
    """A command, a file name or an id in Space Mono (14 px = the slide's code)."""
    return dtext(ax, x, y, s, size=size, color=color, kind="monobold" if bold else "mono", **kw)


def dbox(ax, x, y, w, h, text: str | None = None, *, tone=None, sub: str | None = None,
         dashed: bool = False, r: float = 6, size: float = 16, mono: bool = False):
    """A box with its top-left corner at (x, y). Plain: a hairline edge on the
    slide's panel. tone (ACCENT for what the step adds or moves, WARN, OK or
    a series colour): a 1.6 px edge in that colour over a faint tint of it.
    text is centred, bold; sub goes under it in the secondary text colour.
    dashed: a place that is still empty."""
    edge = tone or HAIR
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
        fc=_tint(tone, 0.10) if tone else _over("rgba(255, 255, 255, 0.03)", BG),
        ec=edge, lw=(1.6 if tone else 1.0) * PX_PT, ls=(0, (4, 3)) if dashed else "-"))
    if text:
        cy = y + h / 2 - (size * 0.55 if sub else 0)
        dtext(ax, x + w / 2, cy, text, size=size, kind="monobold" if mono else "bold",
              ha="center", va="center")
        if sub:
            dtext(ax, x + w / 2, cy + size * 1.25, sub, size=size - 2, color=FG2,
                  ha="center", va="center")


def darrow(ax, a, b, *, tone=None, dashed: bool = False, rad: float = 0.0,
           both: bool = False, lw: float = 1.6, head: float = 9):
    """An arrow from a to b (slide pixels). Solid in ACCENT for what moves
    forward; tone=DIM with dashed for looking or undoing; rad bends it."""
    color = tone or ACCENT
    arrow = (f"{'<|' if both else ''}-|>,head_length={head * PX_PT:.2f},"
             f"head_width={head * PX_PT * 0.42:.2f}")
    ax.add_patch(FancyArrowPatch(
        a, b, arrowstyle=arrow, color=color, lw=lw * PX_PT, ls=(0, (4, 3)) if dashed else "-",
        connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0, mutation_scale=1,
        capstyle="round", joinstyle="round"))
