"""Rebuild the data-driven parts of README.md and README_fa.md.

Only text between marker comments is touched, so hand-written prose survives:

    <!-- badges:start -->  ...  <!-- badges:end -->
    <!-- cards:start -->   ...  <!-- cards:end -->
    <!-- more:start -->    ...  <!-- more:end -->

Usage: python scripts/build.py   (fetches nothing; reads data/profile.json)
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import content

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = json.load(open(os.path.join(ROOT, "data", "profile.json"), encoding="utf-8"))
U = DATA["user"]
BY_NAME = {r["name"]: r for r in DATA["repos"]}
OWNER = U["login"]
NL = "\n"


def block(doc, name, body):
    pat = re.compile(r"(<!-- " + name + r":start -->\n).*?(<!-- " + name + r":end -->)", re.S)
    if not pat.search(doc):
        raise SystemExit(f"marker '{name}' not found")
    return pat.sub(lambda m: m.group(1) + body.rstrip("\n") + "\n" + m.group(2), doc, count=1)


def q(s):
    """Escape a shields.io static-badge path segment."""
    return (s.replace("-", "--").replace("_", "__").replace(" ", "_")
            .replace("/", "%2F").replace("#", "%23"))


def badges(lang):
    L = content.LABELS[lang]
    repo_tab = f"https://github.com/{OWNER}?tab=repositories"
    # Warm palette: brass, ember and sage on the dark-brown label ground, so the
    # badges sit with the banner instead of the default neon shields colours.
    return NL.join([
        f"[![{L['projects']}](https://img.shields.io/badge/{q(L['projects'])}-{U['own_repos']}-E9B872"
        f"?style=flat-square&labelColor=1A1310)]({repo_tab})",
        f"[![{L['stars']}](https://img.shields.io/badge/{q(L['stars'])}-{U['stars_received']}-E08A5A"
        f"?style=flat-square&labelColor=1A1310)]({repo_tab})",
        f"[![{L['followers']}](https://img.shields.io/github/followers/{OWNER}?label={q(L['followers'])}"
        f"&style=flat-square&color=9FD3B6&labelColor=1A1310)](https://github.com/{OWNER}?tab=followers)",
    ])


def cards():
    rows = []
    items = content.FEATURED
    for i in range(0, len(items), 3):
        cells = []
        for item in items[i:i + 3]:
            r = BY_NAME[item["name"]]
            slug = item["name"].lower()
            cells.append(NL.join([
                f'<td width="33%"><a href="{r["url"]}">',
                f'<picture><source media="(prefers-color-scheme: light)" srcset="assets/cards/{slug}-light.svg" />'
                f'<img src="assets/cards/{slug}.svg" alt="{item["name"]}" width="100%" /></picture></a></td>',
            ]))
        rows.append("<tr>" + NL + NL.join(cells) + NL + "</tr>")
    return "<table>" + NL + NL.join(rows) + NL + "</table>"


def more(lang):
    L = content.LABELS[lang]
    lines = [L["more_head"], L["more_sep"]]
    for i, (name, blurb) in enumerate(content.ALSO):
        r = BY_NAME[name]
        text = content.ALSO_FA[i] if lang == "fa" else blurb
        lines.append(f"| [{name}]({r['url']}) | {text} | `{r['language'] or 'docs'}` · ★ {r['stars']} |")
    return NL.join(lines)


def main():
    for fname, lang in (("README.md", "en"), ("README_fa.md", "fa")):
        path = os.path.join(ROOT, fname)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            doc = f.read()
        doc = block(doc, "badges", badges(lang))
        doc = block(doc, "cards", cards())
        doc = block(doc, "more", more(lang))
        with open(path, "w", encoding="utf-8", newline=NL) as f:
            f.write(doc)
        print(f"updated {fname} [{lang}]: {U['own_repos']} projects, {U['stars_received']} stars, "
              f"{len(content.FEATURED)} cards, {len(content.ALSO)} more")


if __name__ == "__main__":
    main()
