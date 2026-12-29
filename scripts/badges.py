#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera as badges SVG no Estilo 3 (Cyber / HUD Chanfrado) em tema escuro e claro (PT/EN)."""

import os
from html import escape

OUT = os.environ.get("OUT_DIR", "assets")
FONT_MONO = "Cascadia Code, Fira Code, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"


def render_cyber_badge(label: str, val: str, neon: str, theme: str, active: bool = True, aria: str = "") -> str:
    label_u = label.upper()
    val_u = val.upper() if val else ""
    lw = round(len(label_u) * 7.6 + 26)
    vw = round(len(val_u) * 8.1 + 26) if val_u else 0
    w = lw + vw
    h = 30
    cut = 8

    bg = "#0f172a" if theme == "dark" else "#f8fafc"
    v_bg = neon if active else ("#1e293b" if theme == "dark" else "#e2e8f0")
    l_col = "#cbd5e1" if theme == "dark" else "#334155"
    dark_text_neons = {"#38bdf8", "#2dd4bf", "#facc15", "#4ade80"}
    v_col = ("#090d16" if neon.lower() in dark_text_neons else "#ffffff") if active else l_col
    stroke_op = ".88" if active else ".38"

    title_txt = aria or (f"{label}: {val}" if val else label)
    poly = f"M{cut},1 H{w-1} V{h-1-cut} L{w-1-cut},{h-1} H1 V{cut+1} Z"
    val_poly = f"M{lw},1 H{w-1} V{h-1-cut} L{w-1-cut},{h-1} H{lw} Z" if val_u else ""

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title_txt)}">',
        f"  <title>{escape(title_txt)}</title>",
        f'  <path d="{poly}" fill="{bg}" stroke="{neon}" stroke-opacity="{stroke_op}" stroke-width="1.5"/>',
        f'  <rect x="1" y="7" width="3.5" height="16" fill="{neon}" opacity="{stroke_op}"/>',
    ]
    if val_u:
        parts.append(f'  <path d="{val_poly}" fill="{v_bg}"/>')
    parts.append(
        f'  <text x="{lw / 2 + 2:.1f}" y="19" fill="{l_col}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing=".8" text-anchor="middle">{escape(label_u)}</text>'
    )
    if val_u:
        parts.append(
            f'  <text x="{lw + vw / 2 - 1:.1f}" y="19" fill="{v_col}" font-family="{FONT_MONO}" font-size="11.5" font-weight="800" letter-spacing=".5" text-anchor="middle">{escape(val_u)}</text>'
        )
    parts.append("</svg>\n")
    return "\n".join(parts)


def write_svg(filename: str, content: str, out_dir: str = OUT):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, filename), "w", encoding="utf-8") as f:
        f.write(content)


def generate_dynamic_badges(rank_level: str, public_repos: int, out_dir: str = OUT):
    """Gera as badges dinâmicas de Rank e Repositórios Públicos (PT/EN, Dark/Light)."""
    for theme in ("dark", "light"):
        write_svg(
            f"badge-rank-{theme}.svg",
            render_cyber_badge("RANK", str(rank_level), "#c084fc", theme, aria=f"GitHub Rank: {rank_level}"),
            out_dir,
        )
        write_svg(
            f"badge-repos-{theme}.svg",
            render_cyber_badge(
                "REPOSITÓRIOS PÚBLICOS",
                str(public_repos),
                "#2dd4bf",
                theme,
                aria=f"Repositórios públicos: {public_repos}",
            ),
            out_dir,
        )
        write_svg(
            f"badge-repos-{theme}-en.svg",
            render_cyber_badge(
                "PUBLIC REPOSITORIES",
                str(public_repos),
                "#2dd4bf",
                theme,
                aria=f"Public repositories: {public_repos}",
            ),
            out_dir,
        )


def generate_static_badges(views_count: str = "403", out_dir: str = OUT):
    """Gera as badges estáticas (Idiomas, GitHub, Foco e Visualizações) em Dark/Light e PT/EN."""
    for theme in ("dark", "light"):
        # Idiomas
        write_svg(
            f"badge-lang-pt-active-{theme}.svg",
            render_cyber_badge("PT-BR", "ATIVO", "#2dd4bf", theme, active=True, aria="Português (Ativo)"),
            out_dir,
        )
        write_svg(
            f"badge-lang-pt-inactive-{theme}.svg",
            render_cyber_badge("PT-BR", "", "#2dd4bf", theme, active=False, aria="Mudar para Português"),
            out_dir,
        )
        write_svg(
            f"badge-lang-en-active-{theme}.svg",
            render_cyber_badge("EN-US", "ACTIVE", "#38bdf8", theme, active=True, aria="English (Active)"),
            out_dir,
        )
        write_svg(
            f"badge-lang-en-inactive-{theme}.svg",
            render_cyber_badge("EN-US", "", "#38bdf8", theme, active=False, aria="Switch to English"),
            out_dir,
        )

        # Hero: GitHub & Foco
        write_svg(
            f"badge-github-{theme}.svg",
            render_cyber_badge("GITHUB", "DIAMONDDUST01", "#38bdf8", theme, aria="GitHub: DiamondDust01"),
            out_dir,
        )
        write_svg(
            f"badge-focus-{theme}.svg",
            render_cyber_badge("FOCO", "CIÊNCIA DE DADOS", "#8b5cf6", theme, aria="Foco: Ciência de Dados"),
            out_dir,
        )
        write_svg(
            f"badge-focus-{theme}-en.svg",
            render_cyber_badge("FOCUS", "DATA SCIENCE", "#8b5cf6", theme, aria="Focus: Data Science"),
            out_dir,
        )

        # Rodapé: Visualizações
        write_svg(
            f"badge-views-{theme}.svg",
            render_cyber_badge("VISUALIZAÇÕES", views_count, "#8b5cf6", theme, aria=f"Visualizações: {views_count}"),
            out_dir,
        )
        write_svg(
            f"badge-views-{theme}-en.svg",
            render_cyber_badge("VIEWS", views_count, "#8b5cf6", theme, aria=f"Views: {views_count}"),
            out_dir,
        )


if __name__ == "__main__":
    generate_static_badges(views_count="403", out_dir=OUT)
    generate_dynamic_badges(rank_level="C+", public_repos=6, out_dir=OUT)
    print("Estilo 3 Cyber/HUD badges geradas em:", OUT)
