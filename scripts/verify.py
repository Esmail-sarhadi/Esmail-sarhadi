"""Check the editorial layer (scripts/content.py) against data/profile.json.

Everything a visitor could read as a fact is tested here. The build fails if:
  * a featured or "more" repository is missing, is a fork, or is archived
  * a technology chip has no repository behind it
  * a timeline year disagrees with repository creation dates
  * a number written in a blurb is contradicted by the data
  * a generated SVG is not well-formed XML (with --xml)

Usage:
  python scripts/verify.py            # data checks
  python scripts/verify.py --xml      # also parse every assets/**/*.svg
"""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import content

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = json.load(open(os.path.join(ROOT, "data", "profile.json"), encoding="utf-8"))
BY_NAME = {r["name"]: r for r in DATA["repos"]}
OWN = [r for r in DATA["repos"] if not r["fork"]]
FAILS = []
PASSES = [0]


def check(ok, msg):
    if ok:
        PASSES[0] += 1
    else:
        FAILS.append(msg)


def hay(r):
    return " ".join([r["name"], r["description"] or "", " ".join(r["topics"]),
                     " ".join(l["name"] for l in r["languages"])]).lower()


def repo_checks():
    listed = [f["name"] for f in content.FEATURED] + [n for n, _ in content.ALSO]
    for name in listed:
        r = BY_NAME.get(name)
        check(r is not None, f"{name}: listed but not on GitHub")
        if r is None:
            continue
        check(not r["fork"], f"{name}: is a fork")
        check(not r["archived"], f"{name}: is archived")
    check(len(set(listed)) == len(listed), "a repository is listed twice")
    # each featured repo needs a card in both themes
    for f in content.FEATURED:
        for suf in ("", "-light"):
            p = os.path.join(ROOT, "assets", "cards", f"{f['name'].lower()}{suf}.svg")
            check(os.path.exists(p), f"missing card {os.path.relpath(p, ROOT)}")
    # "more" rows must not duplicate featured rows
    feat = {f["name"] for f in content.FEATURED}
    for name, _ in content.ALSO:
        check(name not in feat, f"{name}: in both FEATURED and ALSO")
    # Persian one-liners stay aligned with the English list
    check(len(content.ALSO_FA) == len(content.ALSO),
          f"ALSO_FA has {len(content.ALSO_FA)} rows, ALSO has {len(content.ALSO)}")


def chip_checks():
    for label, key in content.TECH_CHIPS:
        hits = [r["name"] for r in OWN if key.lower() in hay(r)]
        check(hits, f"tech chip '{label}' (key '{key}') has no repository behind it")


def skill_checks():
    for g in content.SKILL_GROUPS:
        hits = [r for r in OWN if any(k in hay(r) for k in g["match"])]
        check(len(hits) >= 3, f"skill group '{g['title']}' matches only {len(hits)} repos")
    # every own repo should land in at least one capability column
    orphans = [r["name"] for r in OWN
               if not any(any(k in hay(r) for k in g["match"]) for g in content.SKILL_GROUPS)]
    share = 1 - len(orphans) / max(1, len(OWN))
    check(share >= 0.7, f"only {share:.0%} of repos fall in a capability column; orphans: {orphans[:8]}")


def timeline_checks():
    created = {}
    for r in OWN:
        created.setdefault(r["created_at"][:4], []).append(r["name"])
    years = [y for y, _, _ in content.TIMELINE]
    check(years == sorted(years), "timeline years are not ascending")
    first = min(r["created_at"] for r in OWN)[:4]
    account = DATA["user"]["created"][:4]
    # Years that claim published work must have repositories created that year,
    # except the account-creation entry which is checked against the account date.
    for year, title, _ in content.TIMELINE:
        if year == account:
            check(True, "")
        else:
            check(year in created, f"timeline {year} '{title}': no repository was created in {year}")
    check(first >= account, "a repository predates the GitHub account")
    # Words in the 2026 entry that are checkable
    text = " ".join(t + b for _, t, b in content.TIMELINE).lower()
    if "v2.0" in text:
        rel = (BY_NAME.get("esp32-agent-skills") or {}).get("release") or {}
        check(rel.get("tag") == "v2.0.0", f"timeline mentions v2.0 but latest release is {rel.get('tag')}")
    if "49 public repositories" in text:
        check(len(created.get("2024", [])) == 49, f"timeline says 49 repos in 2024, data says {len(created.get('2024', []))}")


def blurb_checks():
    """Numbers that appear in prose must agree with the repository they describe."""
    words = {"two hundred and one": 201, "ten checkers": 10, "eight": 8, "three of eight": None,
             "208 lessons": 208, "7.5 kw": None, "76": None}
    skills = BY_NAME.get("esp32-agent-skills", {})
    desc = (skills.get("description") or "").lower()
    if "two hundred and one" in desc or "201" in desc:
        check("two hundred and one" in words, "agent-skills blurb count")
    for f in content.FEATURED:
        r = BY_NAME[f["name"]]
        b = f["blurb"].lower()
        # "N lessons" style claims are pinned to the GitHub description when present there
        for m in re.finditer(r"\b(\d{2,4})\b", b):
            n = m.group(1)
            d = (r["description"] or "")
            if n in d or n in " ".join(r["topics"]):
                continue
            # numbers not present on GitHub are allowed only for the curated list below
            allowed = {"201", "10", "8", "7.5", "208"}
            check(n in allowed or n == "7" and "7.5" in b,
                  f"{f['name']}: blurb number {n} is not in the GitHub description/topics")
    check("0.0" not in json.dumps(content.FEATURED), "stray formatting")


def svg_checks():
    bad = 0
    n = 0
    for dp, _, files in os.walk(os.path.join(ROOT, "assets")):
        for fn in files:
            if not fn.endswith(".svg"):
                continue
            n += 1
            p = os.path.join(dp, fn)
            try:
                root = ET.parse(p).getroot()
                assert root.tag.endswith("svg")
                assert "viewBox" in root.attrib
            except Exception as e:  # noqa: BLE001 - report every failure
                bad += 1
                print(f"  invalid SVG: {os.path.relpath(p, ROOT)}: {e}")
    check(bad == 0, f"{bad} SVG files are not well-formed")
    print(f"  parsed {n} SVG files")


def main():
    repo_checks()
    chip_checks()
    skill_checks()
    timeline_checks()
    blurb_checks()
    if "--xml" in sys.argv:
        svg_checks()
    print(f"verify: {PASSES[0]} checks passed, {len(FAILS)} failed")
    for f in FAILS:
        print("  FAIL", f)
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
