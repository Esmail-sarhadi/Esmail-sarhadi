"""hero.svg - animated banner in the "warm glass" style.

Dark and light renders come from one scene. Colours, glows and strands are
shared with the React site so the profile README and the website read as one
design. Every number is read from data/profile.json.
"""
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import kit
from kit import esc, linear, radial, text_width
from outline import text_path

W, H = 1280, 400
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = json.load(open(os.path.join(ROOT, "data", "profile.json"), encoding="utf-8"))
U, C = DATA["user"], DATA["contributions"]
TX = 72
PX, PY, PW, PH = 908, 52, 318, 296

ROLE_1 = "Embedded systems engineer"
ROLE_2 = "Industrial IoT  ·  protocol bridges  ·  field telemetry"
ROLE_3 = "Tools that keep AI agents honest about hardware."


def theme(mode):
    if mode == "light":
        return dict(
            sky0="#FBF6EE", sky1="#F1E9DC", sky2="#E6DAC8", text="#1C1612", sub="#5A4A3E",
            faint="#8A7868", line="#D9CBB8", line2="#B9A58C", panel="#FFFCF6", glass="#FFFDF9",
            gold="#A86A22", gold2="#C98A3F", ember="#B9572F", sage="#3D8A66", plum="#7C5A9C",
            coral="#C96A4A", glow_a=0.5, strand_a=0.5, floor="#C98A3F", name0="#A86A22", name1="#1C1612",
            name2="#B9572F", btn="#D9A25E", btn2="#B97A3C", spec="rgba(255,255,255,.9)",
        )
    return dict(
        sky0="#2A1D16", sky1="#0E0B0A", sky2="#0B0908", text="#F4EDE2", sub="rgba(244,237,226,.72)",
        faint="rgba(244,237,226,.50)", line="rgba(255,236,210,.14)", line2="rgba(255,236,210,.30)",
        panel="#2A211D", glass="#34271F", gold="#E9B872", gold2="#F6D7A4", ember="#E08A5A",
        sage="#9FD3B6", plum="#D3B2EA", coral="#F0A988", glow_a=0.75, strand_a=0.9, floor="#E9B872",
        name0="#F6D7A4", name1="#F4EDE2", name2="#E08A5A", btn="#D9A25E", btn2="#B97A3C", spec="rgba(255,255,255,.28)",
    )


def keyframes(T):
    w1 = text_width(ROLE_1, 19, "sans")
    w2 = text_width(ROLE_2, 16, "sans")
    return f"""
    @keyframes rise   {{ from {{ opacity:0; transform: translate3d(0,14px,0) }} to {{ opacity:1; transform:none }} }}
    @keyframes drift  {{ from {{ transform: translate3d(0,0,0) }} to {{ transform: translate3d(-40px,30px,0) }} }}
    @keyframes drift2 {{ from {{ transform: translate3d(0,0,0) }} to {{ transform: translate3d(50px,-24px,0) }} }}
    @keyframes flow   {{ to {{ stroke-dashoffset: -156 }} }}
    @keyframes floor  {{ to {{ background-position: 0 0 }} }}
    @keyframes t1     {{ 0%,2% {{ width:0 }} 20%,100% {{ width:{w1 + 4:.0f}px }} }}
    @keyframes t2     {{ 0%,22% {{ width:0 }} 46%,100% {{ width:{w2 + 4:.0f}px }} }}
    @keyframes swap   {{ 0%,50% {{ opacity:0 }} 54%,76% {{ opacity:1 }} 82%,100% {{ opacity:0 }} }}
    @keyframes swapout{{ 0%,50% {{ opacity:1 }} 54%,76% {{ opacity:0 }} 82%,100% {{ opacity:1 }} }}
    @keyframes caret  {{ 0%,49% {{ opacity:1 }} 50%,100% {{ opacity:0 }} }}
    @keyframes c1     {{ 0%,1.5% {{ transform:translateX(0); opacity:1 }} 20% {{ transform:translateX({w1:.0f}px); opacity:1 }} 21%,100% {{ transform:translateX({w1:.0f}px); opacity:0 }} }}
    @keyframes c2     {{ 0%,21.5% {{ transform:translateX(0); opacity:0 }} 22% {{ opacity:1 }} 46% {{ transform:translateX({w2:.0f}px); opacity:1 }} 47%,100% {{ transform:translateX({w2:.0f}px); opacity:0 }} }}
    @keyframes ping   {{ 0% {{ opacity:.7 }} 100% {{ opacity:0; transform: scale(2.4) }} }}
    @keyframes sheen  {{ 0%,100% {{ stop-color:{T['name0']} }} 50% {{ stop-color:{T['name2']} }} }}
    @keyframes draw   {{ to {{ stroke-dashoffset:0 }} }}
    @keyframes pulse  {{ 0%,100% {{ opacity:.55 }} 50% {{ opacity:1 }} }}

    .a {{ animation: rise .85s cubic-bezier(.2,.8,.2,1) both }}
    .d1 {{ animation-delay:.1s }} .d2 {{ animation-delay:.25s }} .d3 {{ animation-delay:.4s }}
    .d4 {{ animation-delay:.55s }} .d5 {{ animation-delay:.7s }} .d6 {{ animation-delay:.9s }}
    .orb1 {{ animation: drift 14s ease-in-out infinite alternate }}
    .orb2 {{ animation: drift2 19s ease-in-out infinite alternate }}
    .flow {{ stroke-dasharray: 18 8; animation: flow 2.6s linear infinite }}
    .c1 {{ animation: t1 15s steps(30,end) infinite }} .c2 {{ animation: t2 15s steps(64,end) infinite }}
    .swap {{ animation: swap 15s linear infinite }} .swapout {{ animation: swapout 15s linear infinite }}
    .k1 {{ animation: c1 15s linear infinite }} .k2 {{ animation: c2 15s linear infinite }}
    .caret {{ animation: caret 1s steps(1,end) infinite }}
    .ping {{ transform-origin: center; transform-box: fill-box; animation: ping 2.2s cubic-bezier(.2,.6,.4,1) infinite }}
    .n0 {{ animation: sheen 10s ease-in-out infinite }}
    .under {{ stroke-dasharray: 560; stroke-dashoffset: 560; animation: draw 1.4s cubic-bezier(.2,.8,.2,1) .6s forwards }}
    .p {{ animation: pulse 2.6s ease-in-out infinite }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important }}
      rect.c1, rect.c2 {{ width: 900px }} .swap {{ opacity: 0 }} .swapout {{ opacity: 1 }} .k1, .k2 {{ opacity: 0 }}
      .under {{ stroke-dashoffset: 0 }}
    }}
    """


def backdrop(T, light, out):
    rnd = random.Random(9)
    out.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    out.append(f'<rect width="{W}" height="{H}" fill="url(#dots)" opacity="{0.5 if not light else 0.7}"/>')
    # warm orbs
    out.append(f'<g class="orb1"><ellipse cx="1000" cy="60" rx="460" ry="300" fill="url(#gA)"/></g>')
    out.append(f'<g class="orb2"><ellipse cx="160" cy="420" rx="400" ry="280" fill="url(#gB)"/></g>')
    out.append(f'<ellipse cx="600" cy="230" rx="320" ry="200" fill="url(#gC)" opacity="0.6"/>')
    # perspective floor
    hz = 300
    vp = 700
    out.append('<g fill="none" stroke="' + T["floor"] + '" stroke-width="1">')
    for i in range(-12, 16):
        out.append(f'<line x1="{vp + i*10}" y1="{hz}" x2="{vp + i*170}" y2="{H+40}" opacity="{0.22 if not light else 0.3}"/>')
    for k in range(1, 9):
        y = hz + (H - hz + 30) * ((k / 8.0) ** 2.1)
        out.append(f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}" opacity="{0.12 + k*0.035:.2f}"/>')
    out.append("</g>")
    # specks
    out.append("<g>")
    for _ in range(26):
        x, y = rnd.uniform(10, W - 10), rnd.uniform(14, hz - 10)
        col = rnd.choice([T["gold"], T["gold2"], T["sage"], T["text"]])
        out.append(f'<circle class="p" style="animation-delay:{rnd.uniform(0,2.6):.1f}s" cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([1,1.2,1.5,1.9])}" fill="{col}"/>')
    out.append("</g>")


def strands(T, out):
    P = {
        "s1": "M-80 236 C 200 120, 420 330, 640 250 S 980 120, 1380 236",
        "s2": "M-60 110 C 260 30, 520 170, 760 130 S 1120 40, 1360 100",
        "s3": "M-60 330 C 280 260, 560 380, 860 300 S 1200 230, 1360 300",
    }
    out.append("<defs>")
    out.append(linear("l1", [(0, T["gold2"], 0), (0.35, T["gold"], None), (0.62, T["ember"], None), (1, T["gold"], 0)]))
    out.append(linear("l2", [(0, T["sage"], 0), (0.5, T["sage"], None), (1, T["sage"], 0)]))
    out.append(linear("l3", [(0, T["gold2"], 0), (0.5, T["gold2"], None), (1, T["gold2"], 0)]))
    out.append(kit.GLOW_FILTER)
    out.append("</defs>")
    out.append(f'<g fill="none" stroke-linecap="round" opacity="{T["strand_a"]}">')
    out.append(f'<path d="{P["s1"]}" stroke="{T["line2"]}" stroke-width="1.2"/>')
    out.append(f'<path class="flow" d="{P["s1"]}" stroke="url(#l1)" stroke-width="2.4"/>')
    out.append(f'<path d="{P["s2"]}" stroke="{T["line"]}" stroke-width="1"/>')
    out.append(f'<path class="flow" style="animation-duration:3.6s;animation-direction:reverse" d="{P["s2"]}" stroke="url(#l2)" stroke-width="1.5" opacity="0.8"/>')
    out.append(f'<path d="{P["s3"]}" stroke="{T["line"]}" stroke-width="1"/>')
    out.append(f'<path class="flow" style="animation-duration:4.6s" d="{P["s3"]}" stroke="url(#l3)" stroke-width="1.2" opacity="0.6"/>')
    out.append("</g>")
    # light motes travelling along the strands
    for i, (k, col, dur, begin) in enumerate([("s1", T["gold2"], 14, 0), ("s2", T["sage"], 19, -6), ("s3", T["gold"], 23, -11)]):
        out.append(f'<g filter="url(#glow)"><circle r="3.2" fill="{col}"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{P[k]}"/></circle></g>')


def glass_panel(T, x, y, w, h, r=22):
    """Frosted panel: translucent fill, rim light on the top-left, soft drop shadow."""
    return (
        f'<rect x="{x}" y="{y+10}" width="{w}" height="{h}" rx="{r}" fill="#000" opacity="0.35" filter="url(#blur18)"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{T["glass"]}" fill-opacity="{0.82}"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#glassHi)"/>'
        f'<rect x="{x+0.5}" y="{y+0.5}" width="{w-1}" height="{h-1}" rx="{r-0.5}" fill="none" stroke="{T["line2"]}" stroke-width="1"/>'
        f'<path d="M{x+r-2} {y+1.2} H{x+w-r+2}" stroke="url(#rimTop)" stroke-width="1.4" stroke-linecap="round"/>'
        f'<path d="M{x+1.2} {y+r-2} V{y+h-r+2}" stroke="url(#rimSide)" stroke-width="1.2" stroke-linecap="round"/>'
    )


def text_column(T, out):
    out.append('<g class="a d1">')
    out.append(f'<rect x="{TX}" y="58" width="186" height="30" rx="15" fill="{T["gold"]}" fill-opacity="0.10" stroke="{T["gold"]}" stroke-opacity="0.35"/>')
    out.append(f'<circle cx="{TX+17}" cy="73" r="6" fill="none" stroke="{T["gold"]}" class="ping" stroke-width="1.5"/>')
    out.append(f'<circle cx="{TX+17}" cy="73" r="3.5" fill="{T["gold"]}"/>')
    out.append(f'<text class="mono" x="{TX+31}" y="78" fill="{T["gold"]}" font-size="12" letter-spacing="2.4" font-weight="700">OPEN TO WORK</text>')
    out.append("</g>")

    size = 46
    name = "Firmware that"
    d1, _ = text_path(name, TX, 170, size, "display", True, -0.6)
    d2, w2 = text_path("survives the field.", TX, 228, size, "display", True, -0.6)
    out.append(f'<g class="a d2" fill="{T["text"]}"><path d="{d1}"/></g>')
    out.append(f'<g class="a d3"><path d="{d2}" fill="url(#nameGrad)"/></g>')
    out.append(f'<line x1="{TX}" y1="246" x2="{TX+430}" y2="228" stroke="{T["line2"]}" stroke-width="1.6"/>')
    out.append(f'<line class="under" x1="{TX}" y1="246" x2="{TX+430}" y2="228" stroke="url(#nameGrad)" stroke-width="2.6" stroke-linecap="round"/>')

    # role lines (type-writer), clipped by a rect that widens
    out.append(f'<clipPath id="c1"><rect class="c1" x="{TX}" y="258" width="0" height="26"/></clipPath>')
    out.append(f'<clipPath id="c2"><rect class="c2" x="{TX}" y="286" width="0" height="24"/></clipPath>')
    out.append('<g class="a d4">')
    out.append(f'<text class="sans" x="{TX}" y="276" fill="{T["sub"]}" font-size="19" clip-path="url(#c1)">{esc(ROLE_1)}</text>')
    out.append(f'<text class="sans swapout" x="{TX}" y="304" fill="{T["faint"]}" font-size="16" clip-path="url(#c2)">{esc(ROLE_2)}</text>')
    out.append(f'<text class="sans swap" x="{TX}" y="304" fill="{T["gold"]}" font-size="16" font-weight="600">{esc(ROLE_3)}</text>')
    out.append(f'<rect class="k1 caret" x="{TX+2}" y="260" width="2.5" height="20" fill="{T["gold"]}"/>')
    out.append(f'<rect class="k2 caret" x="{TX+2}" y="289" width="2.5" height="18" fill="{T["gold"]}"/>')
    out.append("</g>")

    import kit as K
    x, y = TX, 330
    for label, col in [("ESP32", "gold"), ("STM32", "gold"), ("C / C++", "ember"), ("Modbus · RS-485", "ember"),
                       ("LoRa", "sage"), ("MQTT", "sage"), ("SNMP v2", "plum"), ("IEC 60870", "coral")]:
        c, w = K.chip(x, y, label, T[col], "rgba(255,255,255,0.04)", T["line2"], size=12, pad=12, h=24, ls=0.6)
        out.append(f'<g class="a d6">{c}</g>')
        x += w + 7
        if x > PX - 60:
            break


def hud(T, out):
    out.append('<g class="a d4">')
    out.append(glass_panel(T, PX, PY, PW, PH))
    out.append(f'<text class="mono" x="{PX+20}" y="{PY+30}" fill="{T["faint"]}" font-size="11.5" letter-spacing="2.6">LIVE · GITHUB</text>')
    out.append(f'<circle cx="{PX+PW-22}" cy="{PY+25}" r="4" fill="{T["sage"]}"/>')
    out.append(f'<circle class="ping" cx="{PX+PW-22}" cy="{PY+25}" r="4" fill="none" stroke="{T["sage"]}" stroke-width="1.5"/>')
    rows = [("PROJECTS", U["own_repos"], T["gold"]), ("STARS EARNED", U["stars_received"], T["ember"]),
            ("FOLLOWERS", U["followers"], T["sage"]), ("CONTRIBUTIONS / YR", C["last_year_total"], T["plum"]),
            ("ON GITHUB SINCE", U["created"][:4], T["coral"])]
    ry = PY + 56
    for i, (k, v, col) in enumerate(rows):
        out.append(f'<rect x="{PX+20}" y="{ry-12}" width="3" height="17" rx="1.5" fill="{col}"/>')
        out.append(f'<text class="mono" x="{PX+32}" y="{ry+1}" fill="{T["sub"]}" font-size="11.5" letter-spacing="1.6">{esc(k)}</text>')
        out.append(f'<text class="mono" x="{PX+PW-20}" y="{ry+2}" text-anchor="end" fill="{T["text"]}" font-size="20" font-weight="700">{esc(v)}</text>')
        ry += 37
        if i < len(rows) - 1:
            out.append(f'<line x1="{PX+20}" y1="{ry-14}" x2="{PX+PW-20}" y2="{ry-14}" stroke="{T["line"]}"/>')
    days = C["calendar"]
    wk = [sum(d["contributionCount"] for d in days[i:i + 7]) for i in range(0, len(days) - 6, 7)][-40:]
    m = max(wk) or 1
    sx, sy, sw, sh = PX + 20, PY + PH - 70, PW - 40, 44
    pts = " ".join(f"{sx + j*(sw/(len(wk)-1)):.1f},{sy + sh - (v/m)*sh:.1f}" for j, v in enumerate(wk))
    out.append(f'<line x1="{PX+20}" y1="{sy-14}" x2="{PX+PW-20}" y2="{sy-14}" stroke="{T["line"]}"/>')
    out.append(f'<text class="mono" x="{PX+20}" y="{sy+2}" fill="{T["faint"]}" font-size="10.5" letter-spacing="2.2">ACTIVITY · LAST 40 WEEKS</text>')
    out.append(f'<polygon points="{pts} {sx+sw:.1f},{sy+sh:.1f} {sx:.1f},{sy+sh:.1f}" fill="{T["gold"]}" opacity="0.14"/>')
    out.append(f'<polyline points="{pts}" fill="none" stroke="url(#spark)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    lx, ly = pts.split(" ")[-1].split(",")
    out.append(f'<circle cx="{lx}" cy="{ly}" r="3.2" fill="{T["gold"]}"><animate attributeName="r" values="3.2;4.8;3.2" dur="2s" repeatCount="indefinite"/></circle>')
    out.append("</g>")


def build(mode):
    T, light = theme(mode), mode == "light"
    label = (f"Firmware that survives the field. Esmail Sarhadi, embedded systems and industrial IoT engineer. "
             f"{U['own_repos']} public projects, {U['stars_received']} GitHub stars.")
    out = [kit.svg_open(W, H, label), "<defs>", kit.GRID_DEFS]
    out.append(linear("sky", [(0, T["sky0"], None), (45, T["sky1"], None), (100, T["sky2"], None)], 0, 0, 0, 1))
    out.append(radial("gA", "#D98A4A" if not light else "#E6B77A", T["glow_a"], 0, (45, T["glow_a"] * 0.3)))
    out.append(radial("gB", "#7A4A3A" if not light else "#C9A48E", T["glow_a"] * 0.8, 0))
    out.append(radial("gC", T["gold"], T["glow_a"] * 0.35, 0))
    out.append(linear("glassHi", [(0, T["spec"], None), (55, "#FFFFFF", 0.0)], 0, 0, 1, 1))
    out.append(linear("rimTop", [(0, "#FFFFFF", 0.55 if not light else 0.95), (1, "#FFFFFF", 0.0)]))
    out.append(linear("rimSide", [(0, "#FFFFFF", 0.3 if not light else 0.7), (1, "#FFFFFF", 0.0)], 0, 0, 0, 1))
    out.append(linear("spark", [(0, T["gold2"], None), (1, T["ember"], None)]))
    out.append(f'<linearGradient id="nameGrad" x1="0" y1="0" x2="1" y2="0">'
               f'<stop class="n0" offset="0" stop-color="{T["name0"]}"/><stop offset="0.52" stop-color="{T["name1"]}"/>'
               f'<stop offset="1" stop-color="{T["name2"]}"/></linearGradient>')
    out.append('<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse">'
               f'<circle cx="1" cy="1" r="0.9" fill="{T["line2"]}" opacity="0.55"/></pattern>')
    out.append(f'<clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>')
    out.append("</defs>")
    out.append(f"<style>{kit.BASE_CSS}{keyframes(T)}</style>")
    out.append('<g clip-path="url(#frame)">')
    backdrop(T, light, out)
    strands(T, out)
    text_column(T, out)
    hud(T, out)
    out.append(f'<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="21.5" fill="none" stroke="{T["line2"]}" stroke-width="1.5"/>')
    out.append("</g></svg>")
    return "\n".join(out)



if __name__ == "__main__":
    for mode, name in (("dark", "hero.svg"), ("light", "hero-light.svg")):
        path = os.path.join(ROOT, "assets", name)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(build(mode))
        print("wrote", os.path.relpath(path, ROOT), os.path.getsize(path), "bytes")
