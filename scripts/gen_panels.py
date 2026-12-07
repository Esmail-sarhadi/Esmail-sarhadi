"""assets/sections.svg and assets/contact.svg (+ -light variants).

sections: three "how I work" panels drawn as glass tiles joined by a light
strand. contact: a call-to-action banner with the real links.
Neither contains a number that could go stale.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import kit
from kit import esc, linear, radial, wrap_text
from palette import palette

W = 1280
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

METHOD = [
    ("01", "FIELD FIRST", "gold",
     "Design for the layer where things break: watchdogs, brown-out recovery and an OTA path, "
     "because a device you have to drive to is a device that stays broken."),
    ("02", "MEASURED, NOT ASSUMED", "ember",
     "Every claim on this page is generated from the GitHub API. In firmware the same rule holds: "
     "a pin, a partition table or a timing budget is checked by a tool, not by memory."),
    ("03", "BUILT FOR THE OPERATOR", "plum",
     "Dashboards and web UIs made for the person standing in front of the machine: live state, "
     "plain language, no login maze."),
]

CSS = """
@keyframes rise { from { opacity:0; transform: translateY(12px) } to { opacity:1; transform:none } }
@keyframes dash { to { stroke-dashoffset: -36 } }
@keyframes glow { 0%,100% { opacity:.5 } 50% { opacity:1 } }
@keyframes ring { 0% { opacity:.7; transform: scale(.6) } 100% { opacity:0; transform: scale(1.9) } }
.a { animation: rise .7s cubic-bezier(.2,.8,.2,1) both }
.wire { stroke-dasharray:6 12; animation: dash 1.8s linear infinite }
.glow { animation: glow 2.4s ease-in-out infinite }
.ring { transform-origin: center; transform-box: fill-box; animation: ring 2.6s cubic-bezier(.2,.6,.4,1) infinite }
@media (prefers-reduced-motion: reduce) { * { animation: none !important } .ring { opacity:0 } }
"""

LINKS = [
    ("EMAIL", "sarhadiesmail@gmail.com", "mailto:sarhadiesmail@gmail.com", "gold"),
    ("LINKEDIN", "in/esmail-sarhadi", "https://linkedin.com/in/esmail-sarhadi", "ember"),
    ("WEBSITE", "esmailsarhadi.mycvresume.ir", "https://esmailsarhadi.mycvresume.ir/", "sage"),
    ("X", "@esmail62535258", "https://twitter.com/esmail62535258", "plum"),
]


def defs_for(P, light, w, h):
    return [linear("bg", [(0, P["bg0"], None), (100, P["bg2"], None)], 0, 0, 1, 1),
            radial("gl", P["gold"], 0.26 if not light else 0.34, 0),
            kit.GLOW_FILTER,
            linear("glassHi", [(0, P["spec"], None), (42, "#FFFFFF", 0.0)], 0, 0, 1, 1),
            linear("rimTop", [(0, "#FFFFFF", 0.5 if not light else 0.95), (1, "#FFFFFF", 0.0)]),
            linear("strand", [(0, P["gold"], 0), (0.5, P["gold2"], None), (1, P["ember"], 0)]),
            '<pattern id="p" width="12" height="12" patternUnits="userSpaceOnUse">'
            f'<circle cx="1" cy="1" r="0.8" fill="{P["line2"]}" opacity="0.42"/></pattern>',
            f'<clipPath id="c"><rect width="{w}" height="{h}" rx="22"/></clipPath>']


def tile(P, light, x, y, w, h, r=18):
    return (f'<rect x="{x}" y="{y+8}" width="{w}" height="{h}" rx="{r}" fill="#000" opacity="{0.36 if not light else 0.13}" filter="url(#blur8)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{P["glass"]}" fill-opacity="{0.92 if not light else 0.88}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#glassHi)"/>'
            f'<rect x="{x+0.5}" y="{y+0.5}" width="{w-1}" height="{h-1}" rx="{r-0.5}" fill="none" stroke="{P["line2"]}"/>'
            f'<path d="M{x+r-2} {y+1.2} H{x+w-r+2}" stroke="url(#rimTop)" stroke-width="1.3" stroke-linecap="round"/>')


def sections(mode):
    light = mode == "light"
    P = palette(light)
    H = 250
    cw, gap, top, ch = 396, 24, 70, 152
    out = [kit.svg_open(W, H, "How the work is approached: field first, measured not assumed, built for the operator."),
           "<defs>", *defs_for(P, light, W, H), "</defs>",
           f"<style>{kit.BASE_CSS}{CSS}</style>", '<g clip-path="url(#c)">',
           f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
           f'<rect width="{W}" height="{H}" fill="url(#p)"/>',
           f'<ellipse cx="1100" cy="20" rx="420" ry="170" fill="url(#gl)"/>',
           f'<text class="mono" x="22" y="36" fill="{P["gold"]}" font-size="11.5" letter-spacing="3">HOW THE WORK IS DONE</text>',
           f'<text class="mono" x="{W-22}" y="36" text-anchor="end" fill="{P["faint"]}" font-size="11" letter-spacing="2">THREE RULES THAT SURVIVE CONTACT WITH HARDWARE</text>']
    for i, (num, title, role, body) in enumerate(METHOD):
        x = 22 + i * (cw + gap)
        c = P[role]
        out.append(f'<g class="a" style="animation-delay:{0.1 + i*0.15:.2f}s">')
        out.append(tile(P, light, x, top, cw, ch))
        out.append(f'<circle cx="{x+42}" cy="{top+42}" r="21" fill="{c}" fill-opacity="0.16"/>'
                   f'<circle cx="{x+42}" cy="{top+42}" r="21" fill="none" stroke="{c}" stroke-width="1.4" stroke-opacity="0.85"/>'
                   f'<circle class="ring" cx="{x+42}" cy="{top+42}" r="21" fill="none" stroke="{c}" stroke-width="1.2" style="animation-delay:{i*0.5:.1f}s"/>'
                   f'<text class="mono" x="{x+42}" y="{top+47}" text-anchor="middle" fill="{c}" font-size="15" font-weight="700">{num}</text>'
                   f'<text class="mono" x="{x+76}" y="{top+47}" fill="{P["text"]}" font-size="15" letter-spacing="1.6" font-weight="700">{esc(title)}</text>')
        for j, ln in enumerate(wrap_text(body, 12.5, "sans", cw - 40)[:3]):
            out.append(f'<text class="sans" x="{x+20}" y="{top+92 + j*19}" fill="{P["sub"]}" font-size="12.5">{esc(ln)}</text>')
        out.append("</g>")
        if i < len(METHOD) - 1:
            y = top + 42
            x1, x2 = x + cw + 3, x + cw + gap - 3
            out.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{P["line2"]}" stroke-width="1.6"/>'
                       f'<line class="wire" x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{c}" stroke-width="1.6"/>'
                       f'<g filter="url(#glow)"><circle r="3" fill="{P["gold2"]}"><animateMotion dur="1.6s" begin="{i*0.5:.1f}s" repeatCount="indefinite" path="M{x1} {y} L{x2} {y}"/></circle></g>')
    out.append(f'<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="21.5" fill="none" stroke="{P["line2"]}" stroke-width="1.5"/>')
    out.append("</g></svg>")
    return "\n".join(out)


def contact(mode):
    light = mode == "light"
    P = palette(light)
    H = 250
    out = [kit.svg_open(W, H, "Contact: email, LinkedIn, website and X."),
           "<defs>", *defs_for(P, light, W, H), "</defs>",
           f"<style>{kit.BASE_CSS}{CSS}</style>", '<g clip-path="url(#c)">',
           f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
           f'<rect width="{W}" height="{H}" fill="url(#p)"/>',
           f'<ellipse cx="1140" cy="10" rx="420" ry="220" fill="url(#gl)"/>',
           # light strands behind the text
           f'<g fill="none" stroke-linecap="round" opacity="{0.85 if not light else 0.6}">'
           f'<path class="wire" d="M-40 212 C 260 120, 520 268, 760 196 S 1180 110, 1340 190" stroke="url(#strand)" stroke-width="2"/></g>',
           '<g class="a">',
           f'<text class="mono" x="34" y="54" fill="{P["gold"]}" font-size="11.5" letter-spacing="3">ESTABLISH UPLINK</text>',
           f'<text class="mono" x="34" y="106" fill="{P["text"]}" font-size="36" font-weight="700">Let\'s build something that</text>',
           f'<text class="mono" x="34" y="150" fill="{P["gold"]}" font-size="36" font-weight="700">survives the field.</text>',
           f'<text class="sans" x="34" y="186" fill="{P["sub"]}" font-size="13.5">Embedded firmware · Industrial automation · Modbus / SCADA integration · LoRa networks · IoT products</text>',
           f'<g class="a" style="animation-delay:.2s"><circle class="glow" cx="40" cy="216" r="5" fill="{P["sage"]}"/>'
           f'<text class="mono" x="56" y="221" fill="{P["sub"]}" font-size="12" letter-spacing="1.6">OPEN TO REMOTE AND ON-SITE WORK  ·  IRAN (UTC+3:30)</text></g>',
           "</g>"]
    lx, ly = 700, 50
    for i, (label, value, href, role) in enumerate(LINKS):
        c = P[role]
        x = lx + (i % 2) * 286
        y = ly + (i // 2) * 76
        out.append(f'<g class="a" style="animation-delay:{0.3 + i*0.1:.1f}s">')
        out.append(tile(P, light, x, y, 270, 60, r=16))
        out.append(f'<circle class="glow" style="animation-delay:{i*0.3:.1f}s" cx="{x+24}" cy="{y+30}" r="5" fill="{c}"/>'
                   f'<text class="mono" x="{x+42}" y="{y+25}" fill="{c}" font-size="10.5" letter-spacing="2.2" font-weight="700">{label}</text>'
                   f'<text class="mono" x="{x+42}" y="{y+43}" fill="{P["text"]}" font-size="12.5">{esc(value)}</text>'
                   "</g>")
    out.append(f'<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="21.5" fill="none" stroke="{P["line2"]}" stroke-width="1.5"/>')
    out.append("</g></svg>")
    return "\n".join(out)


if __name__ == "__main__":
    for mode in ("dark", "light"):
        suf = "" if mode == "dark" else "-light"
        for name, fn in (("sections", sections), ("contact", contact)):
            path = os.path.join(ROOT, "assets", f"{name}{suf}.svg")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(fn(mode))
    print("sections + contact ok")
