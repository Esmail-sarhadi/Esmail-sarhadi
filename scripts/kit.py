"""Shared palette, fonts and text-measurement helpers for the profile SVG assets.

Font metrics are measured with Pillow against the same system fonts the SVG
stack names first (Consolas on Windows, Segoe UI), so type-writer clip widths
and chip sizes are computed instead of guessed.
"""
import os
from functools import lru_cache

from PIL import ImageFont

# ---------------------------------------------------------------------------
# palette — "night lab" : deep navy base, cyan / mint / violet / pink signals
# ---------------------------------------------------------------------------
BG0 = "#02040A"   # page black
BG1 = "#050810"   # panel base (matches GitHub dark-ish + old identity)
BG2 = "#08121F"   # raised panel
BG3 = "#0C1B2E"   # chip fill
LINE = "#14304F"  # hairline
LINE2 = "#1E4A78"  # stronger hairline
LINE3 = "#2A6FA8"  # accent hairline

CYAN = "#00E5FF"
MINT = "#7CFFB2"
VIOLET = "#B388FF"
PINK = "#FF6B9D"
AMBER = "#FFC46B"
BLUE = "#5B8DEF"
WHITE = "#F2F8FF"
TEXT = "#EAF6FF"
MUTED = "#8FB6D9"
DIM = "#5C89B8"
FAINT = "#3E6E9C"

MONO = "Consolas, 'Cascadia Mono', Menlo, 'DejaVu Sans Mono', 'Liberation Mono', monospace"
SANS = "'Segoe UI', Roboto, 'Helvetica Neue', 'DejaVu Sans', 'Liberation Sans', Arial, sans-serif"
DISPLAY = "Bahnschrift, 'Segoe UI', 'Helvetica Neue', 'DejaVu Sans', 'Liberation Sans', Arial, sans-serif"

# Text is measured against a real font file so clip widths and chip sizes are
# computed. The file differs per OS; the first candidate that exists wins.
_FONT_DIRS = [p for p in (
    os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts"),
    "/usr/share/fonts/truetype", "/usr/share/fonts", "/usr/local/share/fonts",
    os.path.expanduser("~/.fonts"), "/System/Library/Fonts", "/Library/Fonts",
) if p and os.path.isdir(p)]

_CANDIDATES = {
    "mono": ["consola.ttf", "consolab.ttf", "DejaVuSansMono.ttf", "LiberationMono-Regular.ttf"],
    "mono_bold": ["consolab.ttf", "consola.ttf", "DejaVuSansMono-Bold.ttf", "LiberationMono-Bold.ttf"],
    "sans": ["segoeui.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf", "Arial.ttf"],
    "sans_bold": ["segoeuib.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf", "Arial Bold.ttf"],
    "display": ["bahnschrift.ttf", "segoeuib.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"],
}


def _find(names):
    for d in _FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return p
    for d in _FONT_DIRS:  # fall back to a recursive search for distro-specific layouts
        for root, _, files in os.walk(d):
            for n in names:
                if n in files:
                    return os.path.join(root, n)
    raise SystemExit(
        f"no font found for {names[0]}; install one of {names} "
        "(e.g. `apt-get install fonts-dejavu-core` on Debian/Ubuntu)"
    )


_MONO_FILE = _find(_CANDIDATES["mono"])
_MONO_BOLD = _find(_CANDIDATES["mono_bold"])
_SANS_FILE = _find(_CANDIDATES["sans"])
_SANS_BOLD = _find(_CANDIDATES["sans_bold"])
_DISPLAY_FILE = _find(_CANDIDATES["display"])
_FONTS = os.path.dirname(_MONO_FILE)


@lru_cache(maxsize=None)
def _font(path, size_px):
    return ImageFont.truetype(path, int(round(size_px * 4)))


def _family(family, bold):
    if family == "mono":
        return _MONO_BOLD if bold else _MONO_FILE
    if family == "display":
        return _DISPLAY_FILE
    return _SANS_BOLD if bold else _SANS_FILE


def text_width(s, size, family="mono", bold=False, letter_spacing=0.0):
    """Advance width in SVG user units for `s` at font-size `size`."""
    f = _font(_family(family, bold), size)
    w = f.getlength(s) / 4.0
    if letter_spacing and len(s) > 1:
        w += letter_spacing * (len(s) - 1)
    return w


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


# ---------------------------------------------------------------------------
# building blocks
# ---------------------------------------------------------------------------

def svg_open(w, h, label):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}">'
    )


GLOW_FILTER = (
    '<filter id="glow" x="-60%" y="-60%" width="220%" height="220%">'
    '<feGaussianBlur stdDeviation="3" result="b"/>'
    '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    '<filter id="glow2" x="-80%" y="-80%" width="260%" height="260%">'
    '<feGaussianBlur stdDeviation="6" result="b"/>'
    '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    '<filter id="blur8" x="-40%" y="-40%" width="180%" height="180%">'
    '<feGaussianBlur stdDeviation="8"/></filter>'
    '<filter id="blur18" x="-40%" y="-40%" width="180%" height="180%">'
    '<feGaussianBlur stdDeviation="18"/></filter>'
)


def radial(gid, color, a0=0.35, a1=0.0, mid=None):
    mid_s = f'<stop offset="{mid[0]}%" stop-color="{color}" stop-opacity="{mid[1]}"/>' if mid else ""
    return (
        f'<radialGradient id="{gid}" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" stop-color="{color}" stop-opacity="{a0}"/>{mid_s}'
        f'<stop offset="100%" stop-color="{color}" stop-opacity="{a1}"/></radialGradient>'
    )


def linear(gid, stops, x1=0, y1=0, x2=1, y2=0):
    s = "".join(
        f'<stop offset="{o}%" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else "") + "/>"
        for o, c, a in stops
    )
    return f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'


GRID_DEFS = (
    '<pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse">'
    f'<circle cx="1" cy="1" r="0.9" fill="{LINE2}" opacity="0.42"/></pattern>'
    '<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">'
    f'<path d="M40 0H0V40" fill="none" stroke="{LINE}" stroke-width="1" opacity="0.7"/></pattern>'
)


def chip(x, y, label, color=DIM, fill=BG3, stroke=LINE2, size=12.5, pad=13, h=26, ls=1.5, weight=False):
    w = text_width(label, size, "mono", bold=weight, letter_spacing=ls) + pad * 2
    fw = ' font-weight="700"' if weight else ""
    return (
        f'<g><rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="{h/2:.1f}" fill="{fill}" stroke="{stroke}"/>'
        f'<text class="mono" x="{x+pad:.1f}" y="{y+h/2+size*0.36:.1f}" fill="{color}" font-size="{size}" '
        f'letter-spacing="{ls}"{fw}>{esc(label)}</text></g>'
    ), w


def fit_text(s, size, family, max_w, bold=False, letter_spacing=0.0):
    """Clip the tail of `s` with an ellipsis so it fits in max_w.

    Works for single long words too: every step removes one character.
    """
    if text_width(s, size, family, bold, letter_spacing) <= max_w:
        return s
    ell = "…"
    while len(s) > 1 and text_width(s + ell, size, family, bold, letter_spacing) > max_w:
        s = s[:-1]
    return s.rstrip() + ell


def wrap_text(s, size, family, max_w, bold=False):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        cand = (cur + " " + wd).strip()
        if text_width(cand, size, family, bold) <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def corner_hud(w, h, inset=12, arm=24, color=LINE3, sw=1.8, opacity=0.85):
    l, r, t, b = inset, w - inset, inset, h - inset
    return (
        f'<g stroke="{color}" stroke-width="{sw}" fill="none" opacity="{opacity}" stroke-linecap="square">'
        f'<path d="M{l} {t+arm}V{t}H{l+arm}"/><path d="M{r-arm} {t}H{r}V{t+arm}"/>'
        f'<path d="M{r} {b-arm}V{b}H{r-arm}"/><path d="M{l+arm} {b}H{l}V{b-arm}"/></g>'
    )


def section_header(x, y, index, title, sub="", color=CYAN, w=None):
    """Engineering-drawing style header: index tag, title, hairline, right note."""
    out = [
        f'<rect x="{x}" y="{y-15}" width="4" height="30" rx="2" fill="{color}"/>',
        f'<text class="mono" x="{x+16}" y="{y-1}" fill="{color}" font-size="13" letter-spacing="3" font-weight="700">{esc(index)}</text>',
        f'<text class="{ "mono" }" x="{x+16+text_width(index,13,"mono",True,3)+18:.1f}" y="{y}" fill="{WHITE}" font-size="19" font-weight="700" letter-spacing="2.2">{esc(title)}</text>',
    ]
    line_x = x + 16 + text_width(index, 13, "mono", True, 3) + 18 + text_width(title, 19, "mono", True, 2.2) + 20
    if w:
        out.append(f'<line x1="{line_x:.1f}" y1="{y-6}" x2="{w-x-14}" y2="{y-6}" stroke="{LINE}" stroke-width="1"/>')
        out.append(f'<line x1="{line_x:.1f}" y1="{y-6}" x2="{min(line_x+120, w-x-14):.1f}" y2="{y-6}" stroke="{color}" stroke-width="1.6" opacity="0.9"/>')
    if sub:
        out.append(f'<text class="mono" x="{w-x-14}" y="{y-1}" text-anchor="end" fill="{FAINT}" font-size="12" letter-spacing="2">{esc(sub)}</text>')
    return "".join(out)


BASE_CSS = (
    f'.mono{{font-family:{MONO}}}.sans{{font-family:{SANS}}}.disp{{font-family:{DISPLAY}}}'
)
