"""assets/cards/<repo>.svg - one animated glass card per featured repository.

Dark and light variants come from the same layout and the shared warm-glass
palette. Star, fork, language, release and "last push" values are read from
data/profile.json; nothing numeric is typed in here.
"""
import datetime
import json
import re
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import content
import kit
from palette import CARD_ACCENT, palette
from kit import esc, fit_text, linear, text_width, wrap_text

W, H = 410, 214
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = json.load(open(os.path.join(ROOT, "data", "profile.json"), encoding="utf-8"))
BY_NAME = {r["name"]: r for r in DATA["repos"]}

CSS = """
@keyframes rise { from { opacity:0; transform: translate3d(0,8px,0) } to { opacity:1; transform:none } }
@keyframes dash { to { stroke-dashoffset: -28 } }
@keyframes glow { 0%,100% { opacity:.5 } 50% { opacity:1 } }
@keyframes sheen { 0% { transform: translateX(-170px) } 42%,100% { transform: translateX(640px) } }
.a { animation: rise .6s cubic-bezier(.2,.8,.2,1) both }
.d1 { animation-delay:.05s } .d2 { animation-delay:.22s } .d3 { animation-delay:.42s }
.wire { stroke-dasharray:6 8; animation: dash 1.6s linear infinite }
.glow { animation: glow 2.4s ease-in-out infinite }
.sheen { animation: sheen 5.5s cubic-bezier(.4,0,.2,1) 1.2s infinite }
@media (prefers-reduced-motion: reduce) { * { animation: none !important } }
"""


def art(name, col):
    s = f'fill="none" stroke="{col}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'
    shapes = {
        "shield": ('<path d="M22 4 L38 10 V22 C38 31 31 37.5 22 40 C13 37.5 6 31 6 22 V10 Z"/>'
                   '<path d="M14.5 22 L20 27.5 L30.5 16.5" stroke-width="2.4"/>'),
        "ota": ('<rect x="12" y="14" width="20" height="16" rx="3"/><path d="M22 30 V38 M16 38 H28 M17 5 V9 M22 3 V9 M27 5 V9"/>'
                '<path d="M17.5 13 L22 8 L26.5 13" stroke-width="2.2"/>'),
        "network": ('<circle cx="22" cy="9" r="4"/><circle cx="8" cy="34" r="4"/><circle cx="36" cy="34" r="4"/>'
                    '<circle cx="22" cy="25" r="3.2"/><path d="M22 13 V21.8 M19.5 27.5 L11 31 M24.5 27.5 L33 31"/>'),
        "drive": ('<circle cx="22" cy="22" r="16"/><circle cx="22" cy="22" r="4"/>'
                  '<path d="M22 6 V14 M22 30 V38 M6 22 H14 M30 22 H38 M11 11 L17 17 M27 27 L33 33"/>'),
        "radio": ('<circle cx="22" cy="30" r="3"/><path d="M22 27 V40"/>'
                  '<path d="M15 23 a10 10 0 0 1 14 0 M10.5 18 a17 17 0 0 1 23 0 M6 13 a24 24 0 0 1 32 0"/>'),
        "nodes": ('<circle cx="8" cy="10" r="3.4"/><circle cx="36" cy="10" r="3.4"/><circle cx="8" cy="34" r="3.4"/>'
                  '<circle cx="22" cy="22" r="5"/><path d="M11 12.5 L18 19 M33 12.5 L26 19 M11 31.5 L18 25 M26 26 L34 35" stroke-dasharray="2 3"/>'),
        "pulse": '<path d="M3 22 H12 L16 10 L21 34 L26 18 L29 22 H41" stroke-width="2"/>',
        "skeleton": ('<path d="M22 4 a9 9 0 0 1 9 9 c0 4 -2 6 -2 9 h-14 c0 -3 -2 -5 -2 -9 a9 9 0 0 1 9-9 Z"/>'
                     '<circle cx="18" cy="13" r="2.2"/><circle cx="26" cy="13" r="2.2"/>'
                     '<path d="M15 30 V40 M29 30 V40 M19 30 V40 M25 30 V40 M22 30 V40"/>'),
        "phone": '<rect x="12" y="3" width="20" height="38" rx="5"/><path d="M18 8 H26 M15 20 H21 M15 25 H29 M15 30 H25"/>',
        "gateway": ('<rect x="4" y="15" width="36" height="14" rx="4"/><circle cx="12" cy="22" r="2"/><circle cx="19" cy="22" r="2"/>'
                    '<path d="M30 22 H34 M22 15 V8 M22 29 V36 M12 8 L22 4 L32 8 M12 36 L22 40 L32 36"/>'),
        "check": '<rect x="5" y="5" width="34" height="34" rx="7"/><path d="M13 22 L19.5 28.5 L32 15" stroke-width="2.6"/>',
        "wave": '<path d="M3 22 H8 L12 10 L17 34 L22 16 L26 26 L29 22 H41" stroke-width="2"/>',
    }
    return f"<g {s}>{shapes.get(name, shapes['wave'])}</g>"


def ago(iso):
    d = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    days = (datetime.datetime.now(datetime.timezone.utc) - d).days
    if days <= 0:
        return "today"
    if days < 30:
        return f"{days}d ago"
    if days < 365:
        return f"{days // 30} mo ago"
    return f"{days // 365}y ago"


def card(item, mode, first=False):
    r = BY_NAME[item["name"]]
    light = mode == "light"
    P = palette(light)
    acc = P[CARD_ACCENT.get(item["name"], "gold")]
    name = r["name"]
    artname = item.get("art", "wave")
    out = [kit.svg_open(W, H, f"{name}: {item['blurb']}"), "<defs>"]
    if first:  # ids must be unique per file, but the defs are identical: emit once per card
        pass
    out.append(linear("sh", [(0, "#FFFFFF", 0), (50, "#FFFFFF", 0.07), (100, "#FFFFFF", 0)]))
    out.append(linear("glz", [(0, "#FFFFFF", 0.16 if not light else 0.55), (55, "#FFFFFF", 0.0)], 0, 0, 1, 1))
    out.append(f'<clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>')
    out.append('<pattern id="p" width="12" height="12" patternUnits="userSpaceOnUse">'
               f'<circle cx="1" cy="1" r="0.8" fill="{acc}" opacity="0.10"/></pattern>')
    out.append(f'<filter id="sh9" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="{P["shadow"]}"/></filter>')
    out.append("</defs>")
    out.append(f"<style>{kit.BASE_CSS}{CSS}</style>")
    out.append('<g clip-path="url(#c)">')
    # glass surface on a warm base
    out.append(f'<rect width="{W}" height="{H}" fill="{P["bg1"]}"/>')
    out.append(f'<rect width="{W}" height="{H}" fill="url(#p)"/>')
    out.append(f'<ellipse cx="46" cy="46" rx="150" ry="110" fill="{acc}" opacity="{0.22 if not light else 0.20}"/>')
    # frosted surface: a lighter veil than the backdrop, so the card reads as glass
    out.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="20" fill="{P["panel"]}" fill-opacity="{0.86 if not light else 0.80}"/>')
    out.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="20" fill="url(#glz)"/>')
    out.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="19.5" fill="none" stroke="{P["line2"]}"/>')
    out.append(f'<path d="M20 1.2 H{W-20}" stroke="#FFFFFF" stroke-opacity="{0.4 if not light else 0.95}" stroke-width="1.4" stroke-linecap="round"/>')

    # icon tile
    out.append('<g class="a d1">')
    out.append(f'<rect x="20" y="20" width="52" height="52" rx="14" fill="{acc}" opacity="0.15"/>')
    out.append(f'<rect x="20.5" y="20.5" width="51" height="51" rx="13.5" fill="none" stroke="{acc}" stroke-opacity="0.45"/>')
    out.append(f'<g transform="translate(24,24)">{art(artname, acc)}</g>')
    out.append("</g>")

    # tag + title (the repository name is never truncated; the font shrinks instead)
    size = 18
    while size > 12 and text_width(name, size, "mono", True) > W - 86 - 84:
        size -= 0.5
    out.append('<g class="a d1">')
    out.append(f'<text class="mono" x="86" y="32" fill="{acc}" font-size="10.5" letter-spacing="2.2" font-weight="700">{esc(item["tag"].upper())}</text>')
    out.append(f'<text class="mono" x="86" y="56" fill="{P["text"]}" font-size="{size:g}" font-weight="700">{esc(name)}</text>')
    out.append("</g>")

    # live star badge
    star = str(r["stars"])
    bw = text_width(star, 13, "mono", True) + 40
    sx = W - 20 - bw
    out.append('<g class="a d2">')
    out.append(f'<rect x="{sx:.1f}" y="22" width="{bw:.1f}" height="24" rx="12" fill="{P["panel"]}" fill-opacity="0.6" stroke="{P["line2"]}"/>')
    out.append(f'<path transform="translate({sx+9:.1f},27)" d="M7 1.2 l1.9 3.9 4.3 .6 -3.1 3 .7 4.3 -3.8 -2 -3.8 2 .7 -4.3 -3.1 -3 4.3 -.6 Z" fill="{P["star"]}"/>')
    out.append(f'<text class="mono" x="{sx+bw-11:.1f}" y="39" text-anchor="end" fill="{P["text"]}" font-size="13" font-weight="700">{star}</text>')
    out.append("</g>")

    # blurb, up to three lines
    lines = wrap_text(item["blurb"], 12.5, "sans", W - 42)[:3]
    out.append('<g class="a d2">')
    for i, ln in enumerate(lines):
        out.append(f'<text class="sans" x="21" y="{96 + i*17}" fill="{P["sub"]}" font-size="12.5">{esc(ln)}</text>')
    out.append("</g>")

    # divider with a travelling wire
    y = 96 + len(lines) * 17 + 9
    out.append(f'<line x1="21" y1="{y}" x2="{W-21}" y2="{y}" stroke="{P["line2"]}" opacity="0.8"/>')
    out.append(f'<line class="wire" x1="21" y1="{y}" x2="{W-21}" y2="{y}" stroke="{acc}" stroke-width="1.4"/>')

    # meta: language, forks, commits, release, last push
    my = y + 22
    out.append('<g class="a d3">')
    lang = r["language"] or "Docs"
    lc = r["language_color"] or acc
    out.append(f'<circle class="glow" cx="27" cy="{my-4}" r="4.5" fill="{lc}"/>')
    out.append(f'<text class="mono" x="37" y="{my}" fill="{P["sub"]}" font-size="11.5">{esc(lang)}</text>')
    x = 37 + text_width(lang, 11.5, "mono") + 18
    out.append(f'<g transform="translate({x},{my-11})" fill="none" stroke="{P["faint"]}" stroke-width="1.5" stroke-linecap="round">'
               '<circle cx="3" cy="3" r="2.3"/><circle cx="3" cy="11" r="2.3"/><circle cx="12" cy="3" r="2.3"/>'
               '<path d="M3 5.3 V8.7 M12 5.3 C12 10 3 8 3 8.7"/></g>')
    out.append(f'<text class="mono" x="{x+20}" y="{my}" fill="{P["sub"]}" font-size="11.5">{r["forks"]} forks</text>')
    # Only version-like tags (v2.0.0, 1.4) are shown; ad-hoc tag names such as a
    # project codename would read as noise next to "stars" and "forks".
    tag = (r["release"] or {}).get("tag", "")
    if re.match(r"v?\d", tag):
        out.append(f'<text class="mono" x="{W-21}" y="{my}" text-anchor="end" fill="{acc}" font-size="11.5" font-weight="700">'
                   f'{esc(fit_text(tag, 11.5, "mono", 120, bold=True))}</text>')
    out.append(f'<text class="mono" x="21" y="{my+17}" fill="{P["faint"]}" font-size="10.5" letter-spacing="0.6">'
               f'last push {ago(r["pushed_at"])}' + (f'  ·  {r["commits"]} commits' if r["commits"] else "") + "</text>")
    out.append("</g>")

    out.append(f'<g class="sheen" opacity="{0.5 if not light else 0.9}"><rect x="0" y="0" width="70" height="{H}" fill="url(#sh)" transform="skewX(-16)"/></g>')
    out.append("</g></svg>")
    return "\n".join(out)


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets", "cards"), exist_ok=True)
    n = 0
    for item in content.FEATURED:
        for mode in ("dark", "light"):
            path = os.path.join(ROOT, "assets", "cards",
                                f"{item['name'].lower()}{'' if mode == 'dark' else '-light'}.svg")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(card(item, mode))
            n += 1
    print(f"wrote {n} cards")
