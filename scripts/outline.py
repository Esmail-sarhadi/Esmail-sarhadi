"""Convert text to SVG path outlines (font-independent rendering).

Why: SVGs on a GitHub profile are loaded through <img>, so they cannot load
web fonts. Headline text is therefore outlined here once, with real glyph
outlines + kerning (GPOS), so the wordmark looks identical on every OS and
we know its exact advance width for animations.
"""
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from kit import _DISPLAY_FILE, _MONO_BOLD, _MONO_FILE, _SANS_BOLD, _SANS_FILE

_FILES = {
    ("display", False): _DISPLAY_FILE,
    ("display", True): _DISPLAY_FILE,
    ("sans", False): _SANS_FILE,
    ("sans", True): _SANS_BOLD,
    ("mono", False): _MONO_FILE,
    ("mono", True): _MONO_BOLD,
}
_cache = {}


def _load(family, bold):
    key = (family, bold)
    if key not in _cache:
        f = TTFont(_FILES[key], lazy=True)
        f.var = None
        _cache[key] = (f, f.getGlyphSet(), f.getBestCmap(), 1000)
    return _cache[key]


def glyph_name(ch, family="display", bold=True):
    _, _, cmap, _ = _load(family, bold)
    return cmap.get(ord(ch))


def _advance(gs, gname):
    return gs[gname].width


def _kern(font, left, right):
    """Horizontal kerning from GPOS pair adjustments (0 if none)."""
    try:
        gpos = font["GPOS"].table
    except KeyError:
        return 0
    if not gpos.LookupList:
        return 0
    total = 0
    for lookup in gpos.LookupList.Lookup:
        if lookup.LookupType != 2:
            continue
        for st in lookup.SubTable:
            if st.Format == 1:
                try:
                    if st.Coverage.glyphs and left in st.Coverage.glyphs:
                        i = st.Coverage.glyphs.index(left)
                        for rec in st.PairSet[i].PairValueRecord:
                            if rec.SecondGlyph == right and rec.Value1 and hasattr(rec.Value1, "XAdvance"):
                                total += rec.Value1.XAdvance
                except Exception:
                    pass
            elif st.Format == 2:
                try:
                    c1 = st.ClassDef1.classDefs
                    c2 = st.ClassDef2.classDefs
                    rec = st.Class1Record[c1.get(left, 0)].Class2Record[c2.get(right, 0)]
                    if rec.Value1 and hasattr(rec.Value1, "XAdvance"):
                        total += rec.Value1.XAdvance
                except Exception:
                    pass
    return total


def text_path(s, x, y, size, family="display", bold=True, letter_spacing=0.0,
              anchor="start", upm=1000):
    """Return (d, width). `y` is the baseline in SVG coordinates."""
    font, gs, cmap, units = _load(family, bold)
    scale = size / units
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))

    total = 0.0
    prev = None
    for i, ch in enumerate(s):
        gname = cmap.get(ord(ch))
        if gname is None:
            gname = cmap.get(ord("?")) or ".notdef"
        if prev is not None and not letter_spacing:
            total += _kern(font, prev, gname) * scale
        tpen = TransformPen(pen, (scale, 0, 0, -scale, x + total, y))
        gs[gname].draw(tpen)
        total += gs[gname].width * scale + letter_spacing
        prev = gname
    if letter_spacing and len(s) > 1:
        total -= letter_spacing
    return pen.getCommands(), total


def text_bounds(s, size, family="display", bold=True):
    font, gs, cmap, units = _load(family, bold)
    scale = size / units
    bp = BoundsPen(gs)
    adv = 0.0
    x0 = y0 = x1 = y1 = None
    for ch in s:
        gname = cmap.get(ord(ch))
        if gname:
            bp.bounds = None
            bp._start = None
            bp._end = None
            gs[gname].draw(bp)
            if bp.bounds is not None:
                gx0, gy0, gx1, gy1 = bp.bounds
                gx0 = gx0 * scale + adv
                gx1 = gx1 * scale + adv
                gy0, gy1 = -gy1 * scale, -gy0 * scale
                x0 = gx0 if x0 is None else min(x0, gx0)
                x1 = gx1 if x1 is None else max(x1, gx1)
                y0 = gy0 if y0 is None else min(y0, gy0)
                y1 = gy1 if y1 is None else max(y1, gy1)
            adv += gs[gname].width * scale
    if x0 is None:
        return (0, 0, 0, 0)
    return (x0, y0, x1, y1)
