#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera o banner principal animado (Diego de Carvalho + Lua + Maré) no formato Cyber / HUD Chanfrado
preservando 100% da paleta de cores e opacidades originais de profile-moon.svg."""

import base64
import os
import re
import urllib.parse
import urllib.request
from html import escape

OUT = os.environ.get("OUT_DIR", "assets")
FONT_MONO = "Cascadia Code, Fira Code, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"
CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789ÁÉÍÓÚÂÊÔÃÕÇáéíóúâêôãõç /·:[]-_"


def fetch_orbitron_b64() -> str:
    q_txt = urllib.parse.quote(CHARS)
    url = f"https://fonts.googleapis.com/css2?family=Orbitron:wght@800&text={q_txt}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
        },
    )
    css = urllib.request.urlopen(req, timeout=15).read().decode("utf-8")
    m = re.search(r"url\((https://[^)]+)\)", css)
    if not m:
        raise RuntimeError("Não foi possível baixar Orbitron WOFF2")
    raw = urllib.request.urlopen(m.group(1), timeout=15).read()
    return base64.b64encode(raw).decode("ascii")


def chamfer_path(x: float, y: float, w: float, h: float, cut: float) -> str:
    return f"M{x+cut},{y} H{x+w} V{y+h-cut} L{x+w-cut},{y+h} H{x} V{y+cut} Z"


def render_cyber_moon(theme: str, lang: str, font_b64: str) -> str:
    # Paleta 100% idêntica ao profile-moon.svg original:
    # background: #0b1020 -> #17133b
    # blueWave:   #2563eb -> #38bdf8 (opacity .72)
    # purpleWave: #7c3aed -> #c084fc (opacity .55)
    # moon:       #ffffff -> #f8fafc (75%) -> #cbd5e1 (100%)
    # halo:       #e0e7ff (opacity .12, .08;.18;.08)
    # craters:    #cbd5e1 (opacity .38)
    # texts:      #f8fafc / #cbd5e1
    frame_stroke = "#243049" if theme == "dark" else "#475569"

    if lang == "pt":
        desc_txt = "Ondas azuis e roxas com uma lua cheia branca animada em moldura Cyber."
        areas = ["CIÊNCIA DE DADOS", "MACHINE LEARNING", "ANALYTICS"]
    else:
        desc_txt = "Blue and purple waves with an animated white full moon in a Cyber frame."
        areas = ["DATA SCIENCE", "MACHINE LEARNING", "ANALYTICS"]

    outer = chamfer_path(3, 3, 1194, 274, 22)
    inner_clip = chamfer_path(4, 4, 1192, 272, 21)

    dot = '<tspan fill="#38bdf8">  ·  </tspan>'
    sub_rich = f"{escape(areas[0])}{dot}{escape(areas[1])}{dot}{escape(areas[2])}"

    # Mesmas curvas exatas do profile-moon.svg original (estendidas 8px nas laterais/base dentro do clip chanfrado)
    pw_d1 = "M-8 176 C150 116 300 228 450 176 S750 118 900 176 S1050 230 1208 168 V288 H-8 Z"
    pw_d2 = "M-8 160 C150 220 300 106 450 160 S750 230 900 160 S1050 110 1208 178 V288 H-8 Z"
    bw_d1 = "M-8 208 C150 152 300 250 450 208 S750 156 900 208 S1050 244 1208 198 V288 H-8 Z"
    bw_d2 = "M-8 194 C150 254 300 150 450 194 S750 250 900 194 S1050 152 1208 214 V288 H-8 Z"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 280" role="img" aria-labelledby="title description">
  <title id="title">Diego de Carvalho</title>
  <desc id="description">{escape(desc_txt)}</desc>
  <defs>
    <style>
      @font-face {{
        font-family: 'CyberHero';
        font-style: normal;
        font-weight: 800;
        src: url("data:font/woff2;base64,{font_b64}") format("woff2");
      }}
      .hero-name {{
        font-family: 'CyberHero', {FONT_MONO};
        font-weight: 800;
        font-size: 40px;
        letter-spacing: 4px;
      }}
    </style>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b1020"/>
      <stop offset="100%" stop-color="#17133b"/>
    </linearGradient>
    <linearGradient id="blueWave" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#2563eb"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <linearGradient id="purpleWave" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#7c3aed"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
    <linearGradient id="perimeter" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#7c3aed"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
    <radialGradient id="moon" cx="35%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="75%" stop-color="#f8fafc"/>
      <stop offset="100%" stop-color="#cbd5e1"/>
    </radialGradient>
    <clipPath id="boxClip">
      <path d="{inner_clip}"/>
    </clipPath>
  </defs>

  <!-- Fundo chanfrado com o gradiente exato original (#0b1020 -> #17133b) -->
  <path d="{outer}" fill="url(#background)" stroke="{frame_stroke}" stroke-width="2"/>

  <g clip-path="url(#boxClip)">
    <!-- Halo original (#e0e7ff) + Anel Orbital Cyber Sutil + Lua original -->
    <circle cx="1050" cy="64" r="44" fill="#e0e7ff" opacity=".12">
      <animate attributeName="r" values="44;49;44" dur="6s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values=".08;.18;.08" dur="6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="1050" cy="64" r="48" fill="none" stroke="#7dd3fc" stroke-opacity=".42" stroke-width="1.3" stroke-dasharray="18 8 5 8">
      <animateTransform attributeName="transform" type="rotate" from="0 1050 64" to="360 1050 64" dur="26s" repeatCount="indefinite"/>
    </circle>
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="7s" repeatCount="indefinite"/>
      <circle cx="1050" cy="64" r="37" fill="url(#moon)"/>
      <g fill="#cbd5e1" opacity=".38">
        <circle cx="1038" cy="54" r="5"/>
        <circle cx="1059" cy="48" r="3.5"/>
        <circle cx="1061" cy="72" r="6"/>
        <circle cx="1043" cy="78" r="3"/>
      </g>
    </g>

    <!-- Ondas com as cores e opacidades exatas do original (.55 e .72) + crista neon sutil -->
    <path fill="url(#purpleWave)" fill-opacity=".55" stroke="#c084fc" stroke-opacity=".55" stroke-width="1.6" d="{pw_d1}">
      <animate attributeName="d" dur="11s" repeatCount="indefinite" values="{pw_d1};{pw_d2};{pw_d1}"/>
    </path>
    <path fill="url(#blueWave)" fill-opacity=".72" stroke="#7dd3fc" stroke-opacity=".7" stroke-width="1.8" d="{bw_d1}">
      <animate attributeName="d" dur="8s" repeatCount="indefinite" values="{bw_d1};{bw_d2};{bw_d1}"/>
    </path>
  </g>

  <!-- Cantoneiras HUD & Feixe Laser na Borda Chanfrada -->
  <rect x="3" y="42" width="4.5" height="44" fill="#38bdf8"/>
  <path d="M3,44 V25 L25,3 H56" fill="none" stroke="#38bdf8" stroke-width="2.6"/>
  <path d="M1197,236 V255 L1175,277 H1144" fill="none" stroke="#c084fc" stroke-width="2.6"/>
  <path d="{outer}" fill="none" stroke="url(#perimeter)" stroke-width="2.6" stroke-dasharray="170 2760">
    <animate attributeName="stroke-dashoffset" from="0" to="-2930" dur="10s" repeatCount="indefinite"/>
  </path>

  <!-- Nome em Orbitron ExtraBold (#f8fafc) & Subtítulo Limpo (#cbd5e1) -->
  <text x="600" y="106" fill="#f8fafc" text-anchor="middle" class="hero-name">DIEGO DE CARVALHO</text>
  <text x="600" y="145" fill="#cbd5e1" font-family="{FONT_MONO}" font-size="15" font-weight="700" text-anchor="middle" letter-spacing="3">{sub_rich}</text>
</svg>
'''


def main():
    os.makedirs(OUT, exist_ok=True)
    fb = fetch_orbitron_b64()
    for theme in ("dark", "light"):
        with open(os.path.join(OUT, f"profile-moon-cyber-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(render_cyber_moon(theme, "pt", fb))
        with open(os.path.join(OUT, f"profile-moon-cyber-{theme}-en.svg"), "w", encoding="utf-8") as f:
            f.write(render_cyber_moon(theme, "en", fb))
    print("4 banners Cyber Moon com cores originais restauradas gerados em:", OUT)


if __name__ == "__main__":
    main()
