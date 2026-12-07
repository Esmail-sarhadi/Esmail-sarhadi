"""assets/activity.svg (+ -light) - the real contribution calendar and track record.

Left: 52-week heatmap of daily contributions with an animated reveal and the
true totals. Right: the track record, each entry backed by repository dates.
No smoothing, no invented streaks: a spike day is shown as a spike day.
"""
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import content
import kit
from kit import esc, linear, wrap_text
from palette import palette

W = 1280
PAD = 22
CELL, STEP = 12.5, 14.3
WEEKS = 53
HM_X, HM_Y = PAD + 40, 104
RX = 852
PITCH = 64
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = json.load(open(os.path.join(ROOT, "data", "profile.json"), encoding="utf-8"))
C = DATA["contributions"]
U = DATA["user"]

CSS = """
@keyframes pop { 0% { opacity:0; transform: scale(.2) } 100% { opacity:1; transform: scale(1) } }
@keyframes rise { from { opacity:0; transform: translateY(10px) } to { opacity:1; transform:none } }
@keyframes pulse { 0%,100% { opacity:.55 } 50% { opacity:1 } }
@keyframes trace { to { stroke-dashoffset: 0 } }
.cell { transform-origin: center; transform-box: fill-box; animation: pop .5s cubic-bezier(.2,.8,.2,1) both }
.a { animation: rise .7s cubic-bezier(.2,.8,.2,1) both }
.pulse { animation: pulse 2.4s ease-in-out infinite }
.line { stroke-dasharray: 900; stroke-dashoffset: 900; animation: trace 2s cubic-bezier(.2,.8,.2,1) .4s forwards }
@media (prefers-reduced-motion: reduce) { * { animation: none !important } .line { stroke-dashoffset: 0 } }
"""


def level(n):
    if n <= 0:
        return 0
    for i, top in enumerate((2, 8, 30, 120)):
        if n <= top:
            return i + 1
    return 4


def build(mode):
    light = mode == "light"
    P = palette(light)
    ramp = (["rgba(60,40,24,.07)", "#E9D3A8", "#D2A75C", "#A86A22", "#7A4A12"] if light
            else ["rgba(255,255,255,.055)", "#4A3216", "#8A5A22", "#C98A3F", "#F3C98B"])
    days = C["calendar"]
    first = datetime.date.fromisoformat(days[0]["date"])
    lead = (first.weekday() + 1) % 7
    grid = [None] * lead + days
    weeks = [grid[i:i + 7] for i in range(0, len(grid), 7)][:WEEKS]
    total = sum(d["contributionCount"] for d in days)
    active = sum(1 for d in days if d["contributionCount"] > 0)
    best = max(days, key=lambda d: d["contributionCount"])
    commits = C["last_year_commits"]

    facts = [("Active days", f"{active}"), ("Commits", f"{commits:,}"),
             ("Pull requests", f'{C["last_year_prs"]}'), ("Public projects", f'{U["own_repos"]}'),
             ("Stars earned", f'{U["stars_received"]}'), ("Peak day", f'{best["date"][5:]} · {best["contributionCount"]}')]
    facts_bottom = HM_Y - 10 + 2 * 62 + 50
    ty = facts_bottom + 26
    y0 = ty + 44
    # Height follows the content: heatmap vs. the right column, whichever is taller.
    H = max(HM_Y + 7 * STEP + 60, y0 + (len(content.TIMELINE) - 1) * PITCH + 24 + 15) + 24

    out = [kit.svg_open(W, H, "GitHub contribution calendar for the last year and a dated track record."), "<defs>",
           linear("bg", [(0, P["bg0"], None), (100, P["bg2"], None)], 0, 0, 1, 1),
           linear("glassHi", [(0, P["spec"], None), (45, "#FFFFFF", 0.0)], 0, 0, 1, 1),
           kit.GLOW_FILTER,
           '<pattern id="p" width="12" height="12" patternUnits="userSpaceOnUse">'
           f'<circle cx="1" cy="1" r="0.8" fill="{P["line2"]}" opacity="0.4"/></pattern>',
           f'<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>', "</defs>",
           f"<style>{kit.BASE_CSS}{CSS}</style>", '<g clip-path="url(#c)">',
           f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
           f'<rect width="{W}" height="{H}" fill="url(#p)"/>']

    out.append('<g class="a">'
               f'<text class="mono" x="{PAD}" y="36" fill="{P["gold"]}" font-size="11.5" letter-spacing="3">CONTRIBUTIONS · LAST 12 MONTHS</text>'
               f'<text class="mono" x="{PAD}" y="64" fill="{P["text"]}" font-size="22" font-weight="700">{total:,} contributions in the last year</text>'
               f'<text class="mono" x="{W-PAD}" y="36" text-anchor="end" fill="{P["faint"]}" font-size="11" letter-spacing="2">{days[0]["date"]} → {days[-1]["date"]}</text></g>')

    for i, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(f'<text class="mono" x="{HM_X-8}" y="{HM_Y + i*STEP + 11}" text-anchor="end" fill="{P["faint"]}" font-size="9.5">{lab}</text>')
    seen, last_x = set(), -99
    for wi, wk in enumerate(weeks):
        for d in wk:
            if d and d["date"][8:10] == "01":
                mon = d["date"][:7]
                x = HM_X + wi * STEP
                if mon not in seen and x - last_x > 24:
                    seen.add(mon)
                    last_x = x
                    name = datetime.date.fromisoformat(d["date"]).strftime("%b")
                    out.append(f'<text class="mono" x="{x}" y="{HM_Y-8}" fill="{P["faint"]}" font-size="10">{name}</text>')
    k = 0
    for wi, wk in enumerate(weeks):
        for di, d in enumerate(wk):
            x, y = HM_X + wi * STEP, HM_Y + di * STEP
            if d is None:
                continue
            n = d["contributionCount"]
            delay = 0.15 + k * 0.004
            k += 1
            out.append(f'<rect class="cell" style="animation-delay:{delay:.2f}s" x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{ramp[level(n)]}">'
                       f'<title>{d["date"]}: {n} contribution{"s" if n != 1 else ""}</title></rect>')
    ly = HM_Y + 7 * STEP + 24
    out.append(f'<text class="mono" x="{HM_X}" y="{ly+10}" fill="{P["faint"]}" font-size="10">Less</text>')
    for i, col in enumerate(ramp):
        out.append(f'<rect x="{HM_X+34 + i*15}" y="{ly+2}" width="10" height="10" rx="2.5" fill="{col}"/>')
    out.append(f'<text class="mono" x="{HM_X+34 + 5*15+2}" y="{ly+10}" fill="{P["faint"]}" font-size="10">More</text>')

    # ---- right column: facts in glass tiles + the timeline ------------------
    out.append('<g class="a" style="animation-delay:.5s">')
    for i, (k, v) in enumerate(facts):
        x = RX + (i % 2) * 200
        y = HM_Y - 10 + (i // 2) * 62
        out.append(f'<rect x="{x}" y="{y+4}" width="186" height="50" rx="14" fill="#000" opacity="{0.3 if not light else 0.1}" filter="url(#blur8)"/>'
                   f'<rect x="{x}" y="{y}" width="186" height="50" rx="14" fill="{P["glass"]}" fill-opacity="0.92"/>'
                   f'<rect x="{x}" y="{y}" width="186" height="50" rx="14" fill="url(#glassHi)"/>'
                   f'<rect x="{x+0.5}" y="{y+0.5}" width="185" height="49" rx="13.5" fill="none" stroke="{P["line2"]}"/>'
                   f'<text class="mono" x="{x+14}" y="{y+19}" fill="{P["faint"]}" font-size="10" letter-spacing="1.4">{esc(k).upper()}</text>'
                   f'<text class="mono" x="{x+14}" y="{y+40}" fill="{P["text"]}" font-size="{13 if len(v) > 9 else 18}" font-weight="700">{esc(v)}</text>')
    out.append(f'<line x1="{RX}" y1="{ty}" x2="{W-PAD}" y2="{ty}" stroke="{P["line2"]}"/>'
               f'<text class="mono" x="{RX}" y="{ty+26}" fill="{P["gold"]}" font-size="11.5" letter-spacing="3">TRACK RECORD</text>')
    x0 = RX + 7
    out.append(f'<line class="line" x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + (len(content.TIMELINE)-1)*PITCH}" stroke="{P["gold"]}" stroke-width="2"/>')
    tw = W - PAD - (x0 + 62)
    for i, (year, title, blurb) in enumerate(content.TIMELINE):
        y = y0 + i * PITCH
        out.append(f'<circle class="pulse" style="animation-delay:{0.6 + i*0.12:.2f}s" cx="{x0}" cy="{y+4}" r="5" fill="{P["gold"]}"/>'
                   f'<circle cx="{x0}" cy="{y+4}" r="9" fill="none" stroke="{P["gold"]}" stroke-opacity="0.35"/>'
                   f'<text class="mono" x="{x0+22}" y="{y+8}" fill="{P["gold"]}" font-size="13" font-weight="700">{esc(year)}</text>'
                   f'<text class="mono" x="{x0+62}" y="{y+8}" fill="{P["text"]}" font-size="13" font-weight="700">{esc(title)}</text>')
        for j, ln in enumerate(wrap_text(blurb, 11, "sans", tw)[:2]):
            out.append(f'<text class="sans" x="{x0+62}" y="{y+24 + j*15}" fill="{P["sub"]}" font-size="11">{esc(ln)}</text>')
    out.append("</g>")
    out.append(f'<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="21.5" fill="none" stroke="{P["line2"]}" stroke-width="1.5"/>')
    out.append("</g></svg>")
    return "\n".join(out)


if __name__ == "__main__":
    for mode in ("dark", "light"):
        path = os.path.join(ROOT, "assets", "activity.svg" if mode == "dark" else "activity-light.svg")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(build(mode))
    print("activity ok")
