#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera os títulos dos tópicos (seções) em SVG com fonte Cyber (Orbitron WOFF2 embutida em base64, sem emojis) em Dark/Light e PT/EN."""

import base64
import os
import re
import urllib.parse
import urllib.request
from html import escape

OUT = os.environ.get("OUT_DIR", "assets")
FONT_FAMILY = os.environ.get("CYBER_FONT", "Orbitron")
FONT_MONO = "Cascadia Code, Fira Code, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"

CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789ÁÉÍÓÚÂÊÔÃÕÇáéíóúâêôãõç /·:[]-_"


def fetch_woff2_b64(family: str, weight: int = 700) -> str:
    q_fam = family.replace(" ", "+")
    q_txt = urllib.parse.quote(CHARS)
    url = f"https://fonts.googleapis.com/css2?family={q_fam}:wght@{weight}&text={q_txt}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
        },
    )
    css = urllib.request.urlopen(req, timeout=15).read().decode("utf-8")
    m = re.search(r"url\((https://[^)]+)\)", css)
    if not m:
        raise RuntimeError(f"Não foi possível obter WOFF2 para {family}")
    raw = urllib.request.urlopen(m.group(1), timeout=15).read()
    return base64.b64encode(raw).decode("ascii")


def render_section_header(title: str, sec_num: str, neon: str, theme: str, font_name: str, font_b64: str) -> str:
    is_dark = theme == "dark"
    txt_col = "#f8fafc" if is_dark else "#0f172a"
    line_col = "#1e293b" if is_dark else "#cbd5e1"
    muted = "#64748b" if is_dark else "#64748b"
    chip_bg = "#0b1120" if is_dark else "#f1f5f9"

    W, H = 920, 46
    title_u = title.upper()

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}">
  <title>{escape(title)}</title>
  <defs>
    <style>
      @font-face {{
        font-family: 'CyberHeading';
        font-style: normal;
        font-weight: 700;
        src: url("data:font/woff2;base64,{font_b64}") format("woff2");
      }}
      .cyber-title {{
        font-family: 'CyberHeading', {FONT_MONO};
        font-weight: 700;
        font-size: 20px;
        letter-spacing: 2.4px;
      }}
    </style>
  </defs>

  <!-- Marcador Cyber chanfrado esquerdo (sem emoji) -->
  <polygon points="2,10 10,4 14,4 14,32 6,38 2,38" fill="{neon}"/>
  <polygon points="18,14 23,10 23,30 18,34" fill="{neon}" opacity=".45"/>

  <!-- Título com fonte Cyber -->
  <text x="34" y="29" fill="{txt_col}" class="cyber-title">{escape(title_u)}</text>

  <!-- Tag técnica à direita -->
  <path d="M838,10 H918 V28 L912,34 H832 V16 Z" fill="{chip_bg}" stroke="{neon}" stroke-opacity=".45" stroke-width="1.2"/>
  <text x="875" y="26" fill="{neon}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1" text-anchor="middle">SEC // {sec_num}</text>

  <!-- Linha divisória HUD chanfrada inferior -->
  <path d="M2,43 H918" stroke="{line_col}" stroke-width="1.4"/>
  <path d="M2,43 H130" stroke="{neon}" stroke-width="2.4"/>
  <polygon points="130,41.8 138,41.8 135,44.2 130,44.2" fill="{neon}"/>
  <circle cx="916" cy="43" r="2" fill="{muted}"/>
</svg>
'''


SECTIONS = [
    ("tech", "01", "Tecnologias", "Technologies", "#38bdf8", "#0284c7"),
    ("projects", "02", "Projetos em destaque", "Featured projects", "#a78bfa", "#7c3aed"),
    ("github", "03", "Meu GitHub", "My GitHub", "#2dd4bf", "#0d9488"),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    font_b64 = fetch_woff2_b64(FONT_FAMILY, 700)
    for slug, num, pt_title, en_title, neon_dark, neon_light in SECTIONS:
        for theme in ("dark", "light"):
            neon = neon_dark if theme == "dark" else neon_light
            with open(os.path.join(OUT, f"section-{slug}-{theme}.svg"), "w", encoding="utf-8") as f:
                f.write(render_section_header(pt_title, num, neon, theme, FONT_FAMILY, font_b64))
            with open(os.path.join(OUT, f"section-{slug}-{theme}-en.svg"), "w", encoding="utf-8") as f:
                f.write(render_section_header(en_title, num, neon, theme, FONT_FAMILY, font_b64))
    print(f"12 cabeçalhos Cyber ({FONT_FAMILY}) gerados em:", OUT)


if __name__ == "__main__":
    main()
