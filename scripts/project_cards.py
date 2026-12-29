#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera os cards SVG no formato Cyber / HUD Chanfrado para os dois primeiros projetos (ERCEMAPI e Visão Química) em Dark/Light e PT/EN."""

import os
from html import escape

OUT = os.environ.get("OUT_DIR", "assets")
FONT_SANS = "Segoe UI, -apple-system, BlinkMacSystemFont, Arial, sans-serif"
FONT_MONO = "Cascadia Code, Fira Code, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"


def chamfer_path(x: float, y: float, w: float, h: float, cut: float) -> str:
    return f"M{x+cut},{y} H{x+w} V{y+h-cut} L{x+w-cut},{y+h} H{x} V{y+cut} Z"


def icon_computer(is_dark: bool, neon: str) -> str:
    body_fill = "#080d18" if is_dark else "#1e293b"
    scr_fill = "#132347" if is_dark else "#eff6ff"
    code_col = "#7dd3fc" if is_dark else "#0284c7"
    return (
        f'<g transform="translate(426, 26)">'
        f'  <path d="{chamfer_path(0, 0, 102, 82, 10)}" fill="{ "#0b1325" if is_dark else "#f1f5f9" }" stroke="{neon}" stroke-opacity=".45" stroke-width="1.4"/>'
        f'  <circle cx="51" cy="41" r="32" fill="{neon}" opacity=".10">'
        f'    <animate attributeName="r" values="28;35;28" dur="5s" repeatCount="indefinite"/>'
        f'    <animate attributeName="opacity" values=".07;.18;.07" dur="5s" repeatCount="indefinite"/>'
        f'  </circle>'
        f'  <g transform="translate(-423, -24)" stroke="{neon}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
        f'    <rect x="447" y="45" width="54" height="39" rx="5" fill="{body_fill}"/>'
        f'    <rect x="452" y="50" width="44" height="29" rx="2" fill="{scr_fill}" stroke="none"/>'
        f'    <circle cx="457" cy="55" r="1.3" fill="{neon}" stroke="none"/>'
        f'    <circle cx="462" cy="55" r="1.3" fill="{neon}" stroke="none"/>'
        f'    <circle cx="467" cy="55" r="1.3" fill="{neon}" stroke="none"/>'
        f'    <path d="M464 62l-4 4 4 4m8-8 4 4-4 4m-2-9-3 10" fill="none" stroke="{code_col}" stroke-width="2.1"/>'
        f'    <path d="M470 84v5m-8 0h24l4 4h-32z" fill="{body_fill}"/>'
        f'  </g>'
        f'</g>'
    )


def icon_atom(is_dark: bool, neon: str, core: str) -> str:
    box_fill = "#08191e" if is_dark else "#ecfdf5"
    return (
        f'<g transform="translate(426, 26)">'
        f'  <path d="{chamfer_path(0, 0, 102, 82, 10)}" fill="{box_fill}" stroke="{neon}" stroke-opacity=".45" stroke-width="1.4"/>'
        f'  <g transform="translate(51, 41)" fill="none" stroke="{neon}" stroke-width="1.9" opacity="{".75" if is_dark else ".65"}">'
        f'    <ellipse rx="32" ry="12"/>'
        f'    <ellipse rx="32" ry="12" transform="rotate(60)"/>'
        f'    <ellipse rx="32" ry="12" transform="rotate(120)"/>'
        f'    <circle r="4.5" fill="{core}" stroke="none"/>'
        f'    <circle cx="32" r="2.8" fill="{neon}" stroke="none"/>'
        f'  </g>'
        f'</g>'
    )


def render_cyber_project_card(
    proj_num: str,
    kicker: str,
    title: str,
    desc_meta: str,
    subtitle: str,
    tags: list[str],
    cta: str,
    neon1: str,
    neon2: str,
    theme: str,
    icon_kind: str,
    dur: str = "8s",
) -> str:
    is_dark = theme == "dark"
    bg1 = "#090f1d" if is_dark else "#ffffff"
    bg2 = ("#11192e" if icon_kind == "computer" else "#0c2027") if is_dark else ("#f8fafc" if icon_kind == "computer" else "#f2fbf9")
    bdr = ("#1e2d45" if icon_kind == "computer" else "#1b3b42") if is_dark else ("#cbd5e1" if icon_kind == "computer" else "#b8dcd6")
    txt = "#f8fafc" if is_dark else "#0f172a"
    sub = "#cbd5e1" if is_dark else "#475569"
    tag_bg = ("#111d35" if icon_kind == "computer" else "#0e292f") if is_dark else ("#eff6ff" if icon_kind == "computer" else "#e6f9f5")
    term_bg = "#070b14" if is_dark else "#f1f5f9"
    seg_off = "#1e293b" if is_dark else "#e2e8f0"

    outer = chamfer_path(3, 3, 554, 274, 18)

    # Barras segmentadas estilo Upgrade 2C ao lado do kicker
    segs = "".join(
        f'<rect x="{208 + s * 10}" y="35" width="7" height="5" rx="1" fill="{neon1 if s < 5 else seg_off}"/>'
        for s in range(5)
    )

    # Chips chanfrados para as tags
    tag_elems = []
    tx = 34
    for tg in tags:
        tw = round(len(tg) * 7.8 + 26)
        th = 28
        ty = 180
        tpoly = chamfer_path(tx, ty, tw, th, 6)
        tag_elems.append(
            f'  <path d="{tpoly}" fill="{tag_bg}" stroke="{neon1}" stroke-opacity=".55" stroke-width="1.3"/>\n'
            f'  <text x="{tx + tw / 2:.1f}" y="{ty + 18.2}" fill="{neon1}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing=".6" text-anchor="middle">{escape(tg)}</text>'
        )
        tx += tw + 8

    art = icon_computer(is_dark, neon1) if icon_kind == "computer" else icon_atom(is_dark, neon1, neon2)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 280" role="img" aria-labelledby="title description">
  <title id="title">{escape(title)}</title>
  <desc id="description">{escape(desc_meta)}</desc>
  <defs>
    <linearGradient id="card" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{neon1}"/>
      <stop offset="100%" stop-color="{neon2}"/>
    </linearGradient>
  </defs>
  <path d="{outer}" fill="url(#card)" stroke="{bdr}" stroke-width="2"/>
  <path d="{outer}" fill="none" stroke="url(#accent)" stroke-width="2.8" stroke-dasharray="120 1560">
    <animate attributeName="stroke-dashoffset" from="0" to="-1680" dur="{dur}" repeatCount="indefinite"/>
  </path>
  <rect x="3" y="30" width="4" height="30" fill="{neon1}"/>

  <text x="34" y="43" fill="{neon1}" font-family="{FONT_MONO}" font-size="13" font-weight="800" letter-spacing="2.2">{escape(kicker)}</text>
  <text x="194" y="43" fill="{neon1}" opacity=".75" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" text-anchor="end">[{proj_num}]</text>
  {segs}

  {art}

  <text x="34" y="108" fill="{txt}" font-family="{FONT_MONO}" font-size="32" font-weight="800">{escape(title)}</text>
  <text x="34" y="146" fill="{sub}" font-family="{FONT_SANS}" font-size="16" font-weight="500">{escape(subtitle)}</text>

{chr(10).join(tag_elems)}

  <path d="{chamfer_path(34, 226, 494, 32, 7)}" fill="{term_bg}" stroke="{neon1}" stroke-opacity=".35" stroke-width="1.2"/>
  <text x="48" y="246.5" fill="{neon1}" font-family="{FONT_MONO}" font-size="12.5" font-weight="800" letter-spacing=".8">&gt; {escape(cta)}</text>
  <text x="512" y="247" fill="{neon1}" font-family="{FONT_MONO}" font-size="14" font-weight="800" text-anchor="end">↗</text>
</svg>
'''


def main():
    os.makedirs(OUT, exist_ok=True)
    for theme in ("dark", "light"):
        lt = "" if theme == "dark" else "-light"
        c_blue = "#38bdf8" if theme == "dark" else "#0284c7"
        c_indigo = "#818cf8" if theme == "dark" else "#6366f1"
        c_teal = "#2dd4bf" if theme == "dark" else "#0d9488"
        c_purple = "#a78bfa" if theme == "dark" else "#7c3aed"

        # 1. ERCEMAPI (PT & EN)
        with open(os.path.join(OUT, f"ercemapi-featured-card{lt}-v4.svg"), "w", encoding="utf-8") as f:
            f.write(
                render_cyber_project_card(
                    proj_num="01",
                    kicker="PROJETO 01",
                    title="ERCEMAPI",
                    desc_meta="Cartão Cyber/HUD do projeto ERCEMAPI com logotipo de computador vetorial.",
                    subtitle="Computação, educação e aprendizagem",
                    tags=["OBI", "IA", "WEB", "ANDROID", "WINDOWS"],
                    cta="ABRIR REPOSITÓRIO",
                    neon1=c_blue,
                    neon2=c_indigo,
                    theme=theme,
                    icon_kind="computer",
                    dur="8s",
                )
            )
        with open(os.path.join(OUT, f"ercemapi-featured-card{lt}-v4-en.svg"), "w", encoding="utf-8") as f:
            f.write(
                render_cyber_project_card(
                    proj_num="01",
                    kicker="PROJECT 01",
                    title="ERCEMAPI",
                    desc_meta="Cyber/HUD card for ERCEMAPI with a vector computer logo.",
                    subtitle="Computing, education and learning",
                    tags=["OBI", "AI", "WEB", "ANDROID", "WINDOWS"],
                    cta="OPEN REPOSITORY",
                    neon1=c_blue,
                    neon2=c_indigo,
                    theme=theme,
                    icon_kind="computer",
                    dur="8s",
                )
            )

        # 2. VISÃO QUÍMICA (PT & EN)
        with open(os.path.join(OUT, f"visao-quimica-card{lt}-v2.svg"), "w", encoding="utf-8") as f:
            f.write(
                render_cyber_project_card(
                    proj_num="02",
                    kicker="PROJETO 02",
                    title="Visão Química",
                    desc_meta="Cartão Cyber/HUD animado do projeto de estudo e treino de Química.",
                    subtitle="Estudo e treino de Química",
                    tags=["OFFLINE", "WEB", "ANDROID", "WINDOWS"],
                    cta="EXPLORAR REPOSITÓRIO",
                    neon1=c_teal,
                    neon2=c_purple,
                    theme=theme,
                    icon_kind="atom",
                    dur="9s",
                )
            )
        with open(os.path.join(OUT, f"visao-quimica-card{lt}-v2-en.svg"), "w", encoding="utf-8") as f:
            f.write(
                render_cyber_project_card(
                    proj_num="02",
                    kicker="PROJECT 02",
                    title="Visão Química",
                    desc_meta="Animated Cyber/HUD card for the Chemistry study and practice project.",
                    subtitle="Chemistry study and practice",
                    tags=["OFFLINE", "WEB", "ANDROID", "WINDOWS"],
                    cta="EXPLORE REPOSITORY",
                    neon1=c_teal,
                    neon2=c_purple,
                    theme=theme,
                    icon_kind="atom",
                    dur="9s",
                )
            )
    print("8 cards Cyber/HUD dos projetos gerados em:", OUT)


if __name__ == "__main__":
    main()
