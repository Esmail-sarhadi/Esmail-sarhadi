"""Shared "warm glass" palette for every generated README asset.

Two themes, one structure. Generators ask for a role (accent, surface, line…)
and get the right colour for the theme, instead of hard-coding hex values.
"""

# Roles shared by every asset.
def palette(light=False):
    if light:
        return dict(
            bg0="#FBF6EE", bg1="#F1E9DC", bg2="#E6DAC8",
            panel="#FFFCF6", glass="#FFFCF6", glass_hi="rgba(255,255,255,.95)",
            text="#1C1612", sub="#5A4A3E", faint="#8A7868",
            line="#DCCFBD", line2="#B9A58C", track="#E8DCCB",
            gold="#A86A22", gold2="#C98A3F", ember="#B9572F", sage="#3D8A66", plum="#7C5A9C", slate="#4F6F94",
            star="#B07A1E", spec="rgba(255,255,255,.95)", shadow="rgba(90,60,30,.28)",
            btn="#D9A25E", btn2="#B97A3C", ink="#1B120C",
        )
    return dict(
        bg0="#1A1310", bg1="#100C0B", bg2="#0B0908",
        panel="#3A2C24", glass="#2E231D", glass_hi="rgba(255,255,255,.12)",
        text="#F4EDE2", sub="rgba(244,237,226,.72)", faint="rgba(244,237,226,.50)",
        line="rgba(255,236,210,.13)", line2="rgba(255,236,210,.30)", track="rgba(255,255,255,.07)",
        gold="#E9B872", gold2="#F6D7A4", ember="#E08A5A", sage="#9FD3B6", plum="#D3B2EA", slate="#A9C0DC",
        star="#E9B872", spec="rgba(255,255,255,.07)", shadow="rgba(0,0,0,.55)",
        btn="#D9A25E", btn2="#B97A3C", ink="#1B120C",
    )


# Accent per project: one of the five roles above.
ACCENTS = ["gold", "ember", "sage", "plum", "slate"]

# Category -> accent role (kept in sync with the React site).
CATEGORY_ACCENT = {"firmware": "gold", "industrial": "ember", "radio": "sage", "app": "plum", "ai": "slate"}

# Accent per featured card, by repository.
CARD_ACCENT = {
    "esp32-agent-skills": "gold", "esp32-ota-web-server": "gold", "esp32_snmp": "ember",
    "Shihlin-drive": "ember", "LoRa-ESP32-Communication": "sage", "Lora-Esp32-ThingSpeak": "sage",
    "heathguard": "sage", "talking-skeleton": "plum", "espresso-english-android": "plum",
    "zcode-gateway": "slate", "hackerrank-verified": "slate", "binary-encoding-visualization": "plum",
}
