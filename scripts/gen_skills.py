"""assets/skills.svg (+ -light) - capability columns and the stack strip.

Each column shows how many of the user's own public repositories match that
capability (keyword match over name, description, topics and languages), so the
bar lengths are computed. A chip is only listed if at least one repository
evidences it.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import content
import kit
from kit import esc, linear, text_width, wrap_text
from palette import palette

W = 1280
COL_W, GAP, PAD = 236, 11, 22
COL_TOP, COL_H = 92, 236
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = json.load(open(os.path.join(ROOT, "data", "profile.json"), encoding="utf-8"))
OWN = [r for r in DATA["repos"] if not r["fork"]]
ROLE = {"CYAN": "gold", "MINT": "ember", "VIOLET": "sage", "PINK": "plum", "BLUE": "slate"}

CSS = """
@keyframes grow { from { transform: scaleX(0) } to { transform: scaleX(1) } }
@keyframes rise { from { opacity:0; transform: translateY(10px) } to { opacity:1; transform:none } }
@keyframes dash { to { stroke-dashoffset: -32 } }
@keyframes glow { 0%,100% { opacity:.5 } 50% { opacity:1 } }
.bar { transform-origin: 0 0; animation: grow 1.3s cubic-bezier(.2,.8,.2,1) both }
.a { animation: rise .7s cubic-bezier(.2,.8,.2,1) both }
.wire { stroke-dasharray:6 10; animation: dash 1.8s linear infinite }
.glow { animation: glow 2.6s ease-in-out infinite }
@media (prefers-reduced-motion: reduce) { * { animation: none !important } .bar { transform: none } }
"""


def hay(r):
    return " ".join([r["name"], r["description"] or "", " ".join(r["topics"]),
                     " ".join(l["name"] for l in r["languages"])]).lower()


def matches(words):
    return [r for r in OWN if any(k in hay(r) for k in words)]


def chip_rows(chips):
    """Split the stack chips into two balanced rows when one row would overflow."""
    widths = [text_width(lab, 12, "mono", letter_spacing=1.2) + 26 for lab, _ in chips]
    avail = W - 2 * PAD
    if sum(widths) + 7 * (len(chips) - 1) <= avail:
        return [chips]
    # Split at the point that leaves the two rows closest in width, so the
    # second row is a deliberate continuation rather than two leftovers.
    total = sum(widths) + 7 * (len(chips) - 1)
    cut, best = 1, None
    for i in range(1, len(chips)):
        a = sum(widths[:i]) + 7 * (i - 1)
        b = total - a - 7
        if a <= avail and b <= avail and (best is None or abs(a - b) < best):
            cut, best = i, abs(a - b)
    return [chips[:cut], chips[cut:]]


def build(mode):
    light = mode == "light"
    P = palette(light)
    chips = [(lab, key) for lab, key in content.TECH_CHIPS if any(key.lower() in hay(r) for r in OWN)]
    rows = chip_rows(chips)
    sy = COL_TOP + COL_H + 30
    H = sy + 14 + len(rows) * 34 + 16
    defs = [linear("bg", [(0, P["bg0"], None), (100, P["bg2"], None)], 0, 0, 1, 1),
            kit.radial("gl", P["gold"], 0.22 if not light else 0.30, 0),
            kit.GLOW_FILTER,
            linear("glassHi", [(0, P["spec"], None), (40, "#FFFFFF", 0.0)], 0, 0, 1, 1),
            '<pattern id="p" width="12" height="12" patternUnits="userSpaceOnUse">'
            f'<circle cx="1" cy="1" r="0.8" fill="{P["line2"]}" opacity="0.45"/></pattern>',
            f'<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>']
    for i, g in enumerate(content.SKILL_GROUPS):
        defs.append(linear(f"b{i}", [(0, P[ROLE[g["color"]]], None), (100, P[ROLE[g["color"]]], 0.2)]))

    out = [kit.svg_open(W, H, "Capabilities by repository count, and the technology stack."),
           "<defs>", *defs, "</defs>",
           f"<style>{kit.BASE_CSS}{CSS}</style>", '<g clip-path="url(#c)">',
           f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
           f'<rect width="{W}" height="{H}" fill="url(#p)"/>',
           f'<ellipse cx="120" cy="40" rx="420" ry="130" fill="url(#gl)"/>']

    out.append('<g class="a">'
               f'<text class="mono" x="{PAD}" y="36" fill="{P["gold"]}" font-size="11.5" letter-spacing="3">CAPABILITY MAP</text>'
               f'<text class="mono" x="{PAD}" y="66" fill="{P["text"]}" font-size="22" font-weight="700">What the {len(OWN)} public repositories are about</text>'
               f'<text class="mono" x="{W-PAD}" y="36" text-anchor="end" fill="{P["faint"]}" font-size="11" letter-spacing="2">COUNTED FROM GITHUB · {DATA["generated_at"][:10]}</text></g>')

    counts = [len(matches(g["match"])) for g in content.SKILL_GROUPS]
    top = max(counts) or 1
    for i, (g, n) in enumerate(zip(content.SKILL_GROUPS, counts)):
        x = PAD + i * (COL_W + GAP)
        col = P[ROLE[g["color"]]]
        members = matches(g["match"])
        newest = max((m["pushed_at"] for m in members), default="")[:4]
        o = [f'<g class="a" style="animation-delay:{0.1 + i*0.08:.2f}s">',
             f'<rect x="{x}" y="{COL_TOP+8}" width="{COL_W}" height="{COL_H}" rx="18" fill="#000" opacity="{0.38 if not light else 0.14}" filter="url(#blur8)"/>',
             f'<rect x="{x}" y="{COL_TOP}" width="{COL_W}" height="{COL_H}" rx="18" fill="{P["glass"]}" fill-opacity="{0.92 if not light else 0.88}"/>',
             f'<rect x="{x}" y="{COL_TOP}" width="{COL_W}" height="{COL_H}" rx="18" fill="url(#glassHi)"/>',
             f'<rect x="{x+0.5}" y="{COL_TOP+0.5}" width="{COL_W-1}" height="{COL_H-1}" rx="17.5" fill="none" stroke="{P["line2"]}"/>',
             f'<path d="M{x+18} {COL_TOP+1.2} H{x+COL_W-18}" stroke="#FFFFFF" stroke-opacity="{0.35 if not light else 0.9}" stroke-width="1.3" stroke-linecap="round"/>',
             f'<text class="mono" x="{x+16}" y="{COL_TOP+32}" fill="{col}" font-size="12" letter-spacing="2" font-weight="700">{esc(g["title"])}</text>',
             f'<text class="mono" x="{x+16}" y="{COL_TOP+78}" fill="{P["text"]}" font-size="42" font-weight="700">{n}</text>',
             f'<text class="mono" x="{x+16+text_width(str(n),42,"mono",True)+9}" y="{COL_TOP+78}" fill="{P["faint"]}" font-size="12">repos</text>']
        if newest:
            o.append(f'<text class="mono" x="{x+COL_W-16}" y="{COL_TOP+78}" text-anchor="end" fill="{P["faint"]}" font-size="11">latest {newest}</text>')
        bw = COL_W - 32
        o.append(f'<rect x="{x+16}" y="{COL_TOP+92}" width="{bw}" height="7" rx="3.5" fill="{P["track"]}"/>')
        o.append(f'<g transform="translate({x+16},{COL_TOP+92})"><rect class="bar" style="animation-delay:{0.5 + i*0.1:.2f}s" width="{max(6, bw*n/top):.1f}" height="7" rx="3.5" fill="url(#b{i})"/></g>')
        for j, ln in enumerate(wrap_text(g["blurb"], 11.5, "sans", COL_W - 32)[:4]):
            o.append(f'<text class="sans" x="{x+16}" y="{COL_TOP+124 + j*16}" fill="{P["sub"]}" font-size="11.5">{esc(ln)}</text>')
        ey = COL_TOP + 192
        o.append(f'<line x1="{x+16}" y1="{ey-13}" x2="{x+COL_W-16}" y2="{ey-13}" stroke="{P["line"]}"/>')
        for j, m in enumerate(sorted(members, key=lambda r: (-r["stars"], r["name"]))[:3]):
            nm = m["name"] if len(m["name"]) <= 30 else m["name"][:29] + "…"
            o.append(f'<text class="mono" x="{x+16}" y="{ey + j*14}" fill="{P["faint"]}" font-size="10.5">· {esc(nm)}</text>')
        o.append("</g>")
        out += o

    # stack strip, wrapped into balanced rows
    sy = COL_TOP + COL_H + 30
    out.append(f'<g class="a" style="animation-delay:.6s">'
               f'<text class="mono" x="{PAD}" y="{sy}" fill="{P["gold"]}" font-size="11.5" letter-spacing="3">STACK IN USE</text>'
               f'<line x1="{PAD+140}" y1="{sy-4}" x2="{W-PAD}" y2="{sy-4}" stroke="{P["line"]}"/>'
               f'<line class="wire" x1="{PAD+140}" y1="{sy-4}" x2="{W-PAD}" y2="{sy-4}" stroke="{P["gold"]}" stroke-width="1.4"/>')
    for ri, row in enumerate(rows):
        x, y = PAD, sy + 14 + ri * 34
        for lab, _ in row:
            w = text_width(lab, 12, "mono", letter_spacing=1.2) + 26
            out.append(f'<rect x="{x}" y="{y}" width="{w:.1f}" height="26" rx="13" fill="{P["panel"]}" fill-opacity="0.7" stroke="{P["line2"]}"/>'
                       f'<circle class="glow" cx="{x+13}" cy="{y+13}" r="2.8" fill="{P["gold"]}"/>'
                       f'<text class="mono" x="{x+24}" y="{y+17}" fill="{P["sub"]}" font-size="12" letter-spacing="1.2">{esc(lab)}</text>')
            x += w + 7
    out.append("</g>")
    out.append(f'<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="21.5" fill="none" stroke="{P["line2"]}" stroke-width="1.5"/>')
    out.append("</g></svg>")
    return "\n".join(out)


if __name__ == "__main__":
    for mode in ("dark", "light"):
        path = os.path.join(ROOT, "assets", "skills.svg" if mode == "dark" else "skills-light.svg")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(build(mode))
    print("skills: groups", [len(matches(g["match"])) for g in content.SKILL_GROUPS])
