#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera SVGs no formato Cyber / HUD Chanfrado (tema escuro e claro, PT/EN) com as linguagens mais usadas nos repositórios públicos."""
import json, os, sys, urllib.request
from html import escape

USER = os.environ.get("GH_USER", "DiamondDust01")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = os.environ.get("OUT_DIR", "assets")
TOP = 6
EXCLUDE = {"Jupyter Notebook"} if os.environ.get("EXCLUDE_NOTEBOOKS") else set()

FONT_MONO = "Cascadia Code, Fira Code, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"
FONT_SANS = "Segoe UI, -apple-system, BlinkMacSystemFont, Arial, sans-serif"

COLORS = {
    "Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6",
    "HTML": "#e34c26", "CSS": "#9b6bdc", "C": "#8a94a6", "C++": "#f34b7d",
    "C#": "#178600", "Java": "#b07219", "Jupyter Notebook": "#DA5B0B",
    "Shell": "#89e051", "PowerShell": "#2d79c7", "SCSS": "#c6538c",
}
FALLBACK = "#64748b"

THEMES = {
    "dark": dict(
        panel="#090f1d", card="#11192c", stroke="#1e293b", accent="#38bdf8",
        text="#f8fafc", muted="#94a3b8", track="#152036", seg_off="#1e293b",
    ),
    "light": dict(
        panel="#f8fafc", card="#ffffff", stroke="#cbd5e1", accent="#0284c7",
        text="#0f172a", muted="#64748b", track="#e2e8f0", seg_off="#e2e8f0",
    ),
}


def chamfer_path(x: float, y: float, w: float, h: float, cut: float) -> str:
    return f"M{x+cut},{y} H{x+w} V{y+h-cut} L{x+w-cut},{y+h} H{x} V{y+cut} Z"


def api(path):
    req = urllib.request.Request(f"https://api.github.com{path}", headers={"Accept": "application/vnd.github+json", "User-Agent": "top-langs-svg"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect():
    totals, page = {}, 1
    while True:
        repos = api(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        if not repos:
            break
        for repo in repos:
            if repo.get("fork") or repo.get("archived"):
                continue
            for lang, n in api(f"/repos/{USER}/{repo['name']}/languages").items():
                if lang not in EXCLUDE:
                    totals[lang] = totals.get(lang, 0) + n
        page += 1
    return totals


STRINGS = {
    "pt": dict(title="LINGUAGENS MAIS USADAS", tag="TOP STACK", other="Outras", alt="Linguagens mais usadas", desc="Proporção de bytes por linguagem nos repositórios públicos de {u}.", suffix=""),
    "en": dict(title="MOST USED LANGUAGES", tag="TOP STACK", other="Others", alt="Most used languages", desc="Share of bytes per language across the public repositories of {u}.", suffix="-en"),
}


def render(totals, t, L):
    items = sorted(totals.items(), key=lambda kv: -kv[1])
    top, rest = items[:TOP], sum(v for _, v in items[TOP:])
    if rest:
        top.append((L["other"], rest))
    total = sum(v for _, v in top) or 1

    W = 520
    bar_x, bar_w = 22, W - 44
    rows = (len(top) + 1) // 2
    H = 92 + rows * 44 + 14

    segs, x = [], bar_x
    for lang, v in top:
        w = bar_w * v / total
        segs.append((lang, x, w))
        x += w

    outer = chamfer_path(2, 2, W - 4, H - 4, 14)
    bar_poly = chamfer_path(bar_x, 50, bar_w, 13, 4)

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title description">',
        f'  <title id="title">{escape(L["alt"])}</title>',
        f'  <desc id="description">{L["desc"].format(u=escape(USER))}</desc>',
        f'  <defs><clipPath id="bar"><path d="{bar_poly}"/></clipPath></defs>',
        f'  <path d="{outer}" fill="{t["panel"]}" stroke="{t["stroke"]}" stroke-width="1.8"/>',
        f'  <rect x="2" y="16" width="4" height="18" fill="{t["accent"]}"/>',
        f'  <text x="22" y="30" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12.5" font-weight="800" letter-spacing="1.5">{escape(L["title"])}</text>',
        f'  <text x="{W - 22}" y="30" fill="{t["muted"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" text-anchor="end">[{L["tag"]} :: {len(top):02d}]</text>',
        f'  <path d="{bar_poly}" fill="{t["track"]}" stroke="{t["stroke"]}" stroke-width="1"/>',
        '  <g clip-path="url(#bar)">',
    ]
    for lang, sx, w in segs:
        out.append(f'    <rect x="{sx:.2f}" y="50" width="{max(w, 0.5):.2f}" height="13" fill="{COLORS.get(lang, FALLBACK)}"/>')
    out.append("  </g>")

    col_w = (bar_w - 12) / 2  # 232px por coluna
    for i, (lang, v) in enumerate(top):
        col = i % 2
        row = i // 2
        cx = bar_x + col * (col_w + 12)
        cy = 78 + row * 44
        ch = 36
        pct = 100 * v / total
        lcol = COLORS.get(lang, FALLBACK)
        cpoly = chamfer_path(cx, cy, col_w, ch, 7)

        # Quantidade de segmentos acesos (1 a 5) proporcional ao percentual
        lit = 5 if pct >= 45 else (4 if pct >= 25 else (3 if pct >= 8 else (2 if pct >= 1 else 1)))
        mini_segs = "".join(
            f'<rect x="{cx + col_w - 42 + s * 6.5:.1f}" y="{cy + 7}" width="4.8" height="3.5" rx="0.8" fill="{lcol if s < lit else t["seg_off"]}"/>'
            for s in range(5)
        )

        out.append(
            f'  <path d="{cpoly}" fill="{t["card"]}" stroke="{lcol}" stroke-opacity=".55" stroke-width="1.3"/>'
            f'<rect x="{cx}" y="{cy + 8}" width="3.2" height="20" fill="{lcol}"/>'
            f'<text x="{cx + 12}" y="{cy + 22.5}" fill="{t["text"]}" font-family="{FONT_MONO}" font-size="11.8" font-weight="700">'
            f'<tspan fill="{t["muted"]}" font-size="10">[{i+1:02d}]</tspan> {escape(lang)}</text>'
            f'{mini_segs}'
            f'<text x="{cx + col_w - 10:.1f}" y="{cy + 25.5}" fill="{t["accent"] if pct >= 10 else t["muted"]}" font-family="{FONT_MONO}" font-size="11.2" font-weight="800" text-anchor="end">{pct:.1f}%</text>'
        )

    out.append("</svg>\n")
    return "\n".join(out)


def main():
    totals = collect()
    if not totals:
        sys.exit("Nenhuma linguagem encontrada; abortando para não sobrescrever os SVGs.")
    os.makedirs(OUT, exist_ok=True)
    for L in STRINGS.values():
        for name, t in THEMES.items():
            with open(os.path.join(OUT, f"top-langs-{name}{L['suffix']}.svg"), "w", encoding="utf-8") as f:
                f.write(render(totals, t, L))
    print({k: v for k, v in sorted(totals.items(), key=lambda kv: -kv[1])[:TOP]})


if __name__ == "__main__":
    main()
