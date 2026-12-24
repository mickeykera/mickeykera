#!/usr/bin/env python3
"""Build the Tokyo Night profile graphics. Edit the data below, then run:

    python3 scripts/build.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
MONO = "ui-monospace,'JetBrains Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

THEMES = {
    "dark": dict(bg="#1a1b26", bar="#16161e", line="#2f3549", fg="#c0caf5", body="#a9b1d6", dim="#7982a9",
                 blue="#7aa2f7", cyan="#7dcfff", purple="#bb9af7", green="#9ece6a", orange="#ff9e64", red="#f7768e"),
    "light": dict(bg="#f5f6fb", bar="#e6e7ee", line="#cfd2e0", fg="#343b58", body="#4a5272", dim="#626a8c",
                  blue="#2959aa", cyan="#006c86", purple="#7b43ba", green="#385f0d", orange="#965027", red="#b3324f"),
}

TAGLINE = "AAU student building web, mobile and desktop apps"

# file name, title, two description lines, tech, accent
CARDS = [
    ("baseline", "Baseline", "Evidence-based fitness app with a coach", "that works offline, on six platforms.", "TypeScript · React · Tauri", "blue"),
    ("relayflow", "RelayFlow", "Multi-tenant workflow automation with", "signed webhooks, retries and audit logs.", "Next.js · Prisma · Redis", "purple"),
    ("fretly", "Fretly", "Instrument coach with real pitch detection", "and a tuner for 16 instruments.", "React Native · Expo", "orange"),
    ("tastechef", "TasteChef", "AI recipe assistant for your pantry and", "diet, with an offline mobile engine.", "Next.js · Hono · pgvector", "green"),
    ("journal", "Journal", "Private journaling with moods, photos and", "voice notes, synced across devices.", "TypeScript · React · Supabase", "cyan"),
    ("ledgerleaf", "LedgerLeaf", "Offline expense tracker that reads", "Ethiopian bank and mobile-money SMS.", "Flutter · Dart", "red"),
]


def header(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 270" role="img" aria-label="Michael. {escape(TAGLINE)}">
<style>
.m{{font-family:{MONO}}}
.cursor{{animation:blink 1.2s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.cursor{{animation:none}}}}
</style>
<defs><clipPath id="w"><rect x="1" y="1" width="838" height="268" rx="12"/></clipPath></defs>
<g clip-path="url(#w)"><rect width="840" height="270" fill="{t['bg']}"/><rect width="840" height="42" fill="{t['bar']}"/><rect y="41" width="840" height="1" fill="{t['line']}"/></g>
<rect x="1" y="1" width="838" height="268" rx="12" fill="none" stroke="{t['line']}"/>
<circle cx="26" cy="21" r="6" fill="{t['red']}"/><circle cx="46" cy="21" r="6" fill="{t['orange']}"/><circle cx="66" cy="21" r="6" fill="{t['green']}"/>
<text class="m" x="420" y="26" font-size="14" text-anchor="middle" fill="{t['dim']}">mickeykera</text>
<g class="m">
<text x="36" y="86" font-size="20" fill="{t['green']}">~ <tspan fill="{t['purple']}">❯</tspan> <tspan fill="{t['fg']}">whoami</tspan></text>
<text x="34" y="146" font-size="52" font-weight="700" fill="{t['blue']}">Michael</text>
<text x="36" y="188" font-size="22" fill="{t['body']}">{escape(TAGLINE)}</text>
<text x="36" y="236" font-size="20" fill="{t['green']}">~ <tspan fill="{t['purple']}">❯</tspan></text>
</g>
<rect class="cursor" x="86" y="219" width="11" height="22" fill="{t['fg']}"/>
</svg>
'''


def card(t, title, a, b, tech, accent):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 410 156" role="img" aria-label="{escape(title)}: {escape(a)} {escape(b)}">
<rect x="1" y="1" width="408" height="154" rx="10" fill="{t['bg']}" stroke="{t['line']}"/>
<text x="24" y="42" font-family="{MONO}" font-size="20" font-weight="700" fill="{t[accent]}">{escape(title)}</text>
<g font-family="{SANS}" font-size="15.5" fill="{t['body']}"><text x="24" y="72">{escape(a)}</text><text x="24" y="94">{escape(b)}</text></g>
<circle cx="29" cy="127" r="5" fill="{t[accent]}"/>
<text x="42" y="132" font-family="{MONO}" font-size="13" fill="{t['dim']}">{escape(tech)}</text>
</svg>
'''


OUT.mkdir(exist_ok=True)
for mode, theme in THEMES.items():
    (OUT / f"header-{mode}.svg").write_text(header(theme), encoding="utf-8")
    for name, *rest in CARDS:
        (OUT / f"{name}-{mode}.svg").write_text(card(theme, *rest), encoding="utf-8")
