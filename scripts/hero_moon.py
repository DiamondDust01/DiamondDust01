#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera o banner principal animado (Diego de Carvalho + Lua + Maré) no formato Cyber / HUD Chanfrado com Orbitron Bold embutida."""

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


def render_cyber_moon(theme: str, lang: str, font_b64: str, variant: str = "v1") -> str:
    """
    variant:
      'v1' -> Dark Noturno + Light Ártico Adaptativo (padrão)
      'v2' -> Céu Noturno nos dois temas (com aro adaptativo)
      'v3' -> Overdrive HUD (com telemetria nos cantos + constelação de dados)
    """
    use_night_sky = (theme == "dark") or (variant == "v2")
    is_dark_frame = theme == "dark"

    if use_night_sky:
        bg1, bg2 = "#060b17", "#141136"
        grid_col, grid_op = "#1e293b", ".42"
        title_col = "#f8fafc"
        sub_bg, sub_bdr, sub_txt = "#0b1326", "#38bdf8", "#cbd5e1"
        c_cyan, c_purple = "#38bdf8", "#a855f7"
        w_purple_1, w_purple_2, w_purple_op = "#6d28d9", "#c084fc", ".48"
        w_blue_1, w_blue_2, w_blue_op = "#1d4ed8", "#38bdf8", ".64"
        moon_s0, moon_s1, moon_s2 = "#ffffff", "#f1f5f9", "#cbd5e1"
        crater_col, crater_op = "#94a3b8", ".38"
        halo_col = "#38bdf8"
    else:
        bg1, bg2 = "#e6f0ff", "#ece8ff"
        grid_col, grid_op = "#cbd5e1", ".55"
        title_col = "#0f172a"
        sub_bg, sub_bdr, sub_txt = "#ffffff", "#0284c7", "#1e293b"
        c_cyan, c_purple = "#0284c7", "#7c3aed"
        w_purple_1, w_purple_2, w_purple_op = "#7c3aed", "#c084fc", ".34"
        w_blue_1, w_blue_2, w_blue_op = "#2563eb", "#38bdf8", ".48"
        moon_s0, moon_s1, moon_s2 = "#ffffff", "#e2e8f0", "#cbd5e1"
        crater_col, crater_op = "#64748b", ".28"
        halo_col = "#6366f1"

    frame_stroke = "#1e2d45" if is_dark_frame else ("#94a3b8" if variant == "v2" else "#b6c8e0")

    if lang == "pt":
        desc_txt = "Painel Cyber/HUD com ondas azuis e roxas animadas e lua cheia orbital."
        areas = ["CIÊNCIA DE DADOS", "MACHINE LEARNING", "ANALYTICS"]
        sys_lbl = "SYS // PERFIL ATIVO"
    else:
        desc_txt = "Cyber/HUD banner with animated blue and purple waves and an orbital full moon."
        areas = ["DATA SCIENCE", "MACHINE LEARNING", "ANALYTICS"]
        sys_lbl = "SYS // ACTIVE PROFILE"

    outer = chamfer_path(3, 3, 1194, 274, 22)
    inner_clip = chamfer_path(4, 4, 1192, 272, 21)

    # Subtítulo limpo sem caixa (apenas texto aberto sobre o céu noturno com pontos ciano neon)
    dot = f'<tspan fill="{c_cyan}">  ·  </tspan>'
    sub_rich = f"{escape(areas[0])}{dot}{escape(areas[1])}{dot}{escape(areas[2])}"

    # Ondas estendidas de x=-10 a x=1210 e y=290 para que o stroke neon apareça SÓ na crista superior!
    pw_d1 = "M-10 182 C150 122 300 232 450 180 S750 122 900 180 S1050 234 1210 172 V290 H-10 Z"
    pw_d2 = "M-10 166 C150 224 300 112 450 164 S750 234 900 164 S1050 116 1210 182 V290 H-10 Z"
    bw_d1 = "M-10 212 C150 156 300 252 450 210 S750 160 900 210 S1050 246 1210 202 V290 H-10 Z"
    bw_d2 = "M-10 198 C150 256 300 154 450 196 S750 252 900 196 S1050 156 1210 216 V290 H-10 Z"

    overdrive = ""
    if variant == "v3":
        overdrive = f'''
  <!-- Telemetria Extra (Opção 3) -->
  <g font-family="{FONT_MONO}" font-size="10.5" font-weight="700">
    <text x="34" y="34" fill="{c_cyan}" letter-spacing="1.4">{sys_lbl}</text>
    <rect x="34" y="42" width="10" height="4" fill="{c_cyan}"/><rect x="48" y="42" width="10" height="4" fill="{c_cyan}"/>
    <rect x="62" y="42" width="10" height="4" fill="{c_cyan}"/><rect x="76" y="42" width="10" height="4" fill="{c_purple}"/>
    <rect x="90" y="42" width="10" height="4" fill="{c_purple}" opacity=".4"/>
    <text x="975" y="42" fill="{c_cyan}" opacity=".8" text-anchor="end">LUNAR_NODE // 01</text>
    <text x="975" y="57" fill="{c_purple}" opacity=".75" text-anchor="end">TIDE_SYNC :: OK</text>
  </g>
  <g stroke="{c_cyan}" stroke-opacity=".35" stroke-width="1.1">
    <line x1="120" y1="76" x2="178" y2="58"/><line x1="178" y1="58" x2="226" y2="88"/><line x1="178" y1="58" x2="218" y2="36"/>
    <circle cx="120" cy="76" r="2.5" fill="{c_cyan}"/><circle cx="178" cy="58" r="3" fill="{c_purple}"/>
    <circle cx="226" cy="88" r="2.2" fill="{c_cyan}"/><circle cx="218" cy="36" r="2" fill="{c_purple}"/>
  </g>'''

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
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <linearGradient id="blueWave" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{w_blue_1}"/>
      <stop offset="100%" stop-color="{w_blue_2}"/>
    </linearGradient>
    <linearGradient id="purpleWave" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{w_purple_1}"/>
      <stop offset="100%" stop-color="{w_purple_2}"/>
    </linearGradient>
    <linearGradient id="perimeter" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{c_cyan}"/>
      <stop offset="50%" stop-color="{c_purple}"/>
      <stop offset="100%" stop-color="#2dd4bf"/>
    </linearGradient>
    <radialGradient id="moon" cx="35%" cy="30%" r="70%">
      <stop offset="0%" stop-color="{moon_s0}"/>
      <stop offset="72%" stop-color="{moon_s1}"/>
      <stop offset="100%" stop-color="{moon_s2}"/>
    </radialGradient>
    <pattern id="cyberGrid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="{grid_col}" stroke-width="0.8" opacity="{grid_op}"/>
    </pattern>
    <clipPath id="boxClip">
      <path d="{inner_clip}"/>
    </clipPath>
  </defs>

  <!-- Fundo chanfrado + Grade Cyber -->
  <path d="{outer}" fill="url(#background)" stroke="{frame_stroke}" stroke-width="2"/>
  <g clip-path="url(#boxClip)">
    <rect width="1200" height="280" fill="url(#cyberGrid)"/>

    <!-- Lua + Anel Orbital HUD Animado -->
    <circle cx="1055" cy="68" r="54" fill="{halo_col}" opacity="{'.14' if use_night_sky else '.18'}">
      <animate attributeName="r" values="50;57;50" dur="6s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values=".09;.20;.09" dur="6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="1055" cy="68" r="47" fill="none" stroke="{c_cyan}" stroke-opacity=".55" stroke-width="1.4" stroke-dasharray="18 8 5 8">
      <animateTransform attributeName="transform" type="rotate" from="0 1055 68" to="360 1055 68" dur="26s" repeatCount="indefinite"/>
    </circle>
    <g>
      <animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="7s" repeatCount="indefinite"/>
      <circle cx="1055" cy="68" r="35" fill="url(#moon)" stroke="{c_cyan if not use_night_sky else 'none'}" stroke-opacity=".35" stroke-width="1.2"/>
      <g fill="{crater_col}" opacity="{crater_op}">
        <circle cx="1043" cy="58" r="4.8"/>
        <circle cx="1064" cy="53" r="3.3"/>
        <circle cx="1066" cy="76" r="5.8"/>
        <circle cx="1048" cy="81" r="2.8"/>
      </g>
    </g>

    {overdrive}

    <!-- Maré Roxa com Crista Neon Animada -->
    <path fill="url(#purpleWave)" fill-opacity="{w_purple_op}" stroke="#c084fc" stroke-opacity=".75" stroke-width="2" d="{pw_d1}">
      <animate attributeName="d" dur="11s" repeatCount="indefinite" values="{pw_d1};{pw_d2};{pw_d1}"/>
    </path>

    <!-- Maré Azul com Crista Ciano Neon Animada -->
    <path fill="url(#blueWave)" fill-opacity="{w_blue_op}" stroke="{c_cyan}" stroke-opacity=".9" stroke-width="2.2" d="{bw_d1}">
      <animate attributeName="d" dur="8s" repeatCount="indefinite" values="{bw_d1};{bw_d2};{bw_d1}"/>
    </path>
  </g>

  <!-- Cantoneiras HUD & Barra Lateral -->
  <rect x="3" y="42" width="4.5" height="44" fill="{c_cyan}"/>
  <path d="M3,44 V25 L25,3 H56" fill="none" stroke="{c_cyan}" stroke-width="2.6"/>
  <path d="M1197,236 V255 L1175,277 H1144" fill="none" stroke="{c_purple}" stroke-width="2.6"/>

  <!-- Feixe Laser Animado na Borda Chanfrada -->
  <path d="{outer}" fill="none" stroke="url(#perimeter)" stroke-width="2.8" stroke-dasharray="170 2760">
    <animate attributeName="stroke-dashoffset" from="0" to="-2930" dur="10s" repeatCount="indefinite"/>
  </path>

  <!-- Nome em Orbitron Bold & Subtítulo Limpo Sem Caixa -->
  <text x="600" y="105" fill="{title_col}" text-anchor="middle" class="hero-name">DIEGO DE CARVALHO</text>
  <text x="600" y="143" fill="{sub_txt}" font-family="{FONT_MONO}" font-size="14.5" font-weight="700" text-anchor="middle" letter-spacing="2.8">{sub_rich}</text>
</svg>
'''


def main():
    os.makedirs(OUT, exist_ok=True)
    variant = os.environ.get("HERO_VARIANT", "v2")
    fb = fetch_orbitron_b64()
    for theme in ("dark", "light"):
        with open(os.path.join(OUT, f"profile-moon-cyber-{theme}.svg"), "w", encoding="utf-8") as f:
            f.write(render_cyber_moon(theme, "pt", fb, variant=variant))
        with open(os.path.join(OUT, f"profile-moon-cyber-{theme}-en.svg"), "w", encoding="utf-8") as f:
            f.write(render_cyber_moon(theme, "en", fb, variant=variant))
    print(f"4 banners Cyber Moon ({variant}) gerados em:", OUT)


if __name__ == "__main__":
    main()
