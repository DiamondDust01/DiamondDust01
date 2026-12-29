#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera o rodapé animado em ondas (estilo capsule-render waving) com a badge Cyber/HUD
de visualizações posicionada no canto inferior direito (Dark/Light e PT/EN)."""

import os
from html import escape

OUT = os.environ.get("OUT_DIR", "assets")
FONT_MONO = "Cascadia Code, Fira Code, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"


def render_footer_wave(label: str, views_count: str, theme: str, aria: str) -> str:
    w_svg = 854
    h_svg = 106

    label_u = label.upper()
    val_u = str(views_count).upper()
    lw = round(len(label_u) * 7.6 + 26)
    vw = round(len(val_u) * 8.1 + 26)
    bw = lw + vw
    bh = 30
    cut = 8

    # Posição no canto inferior direito, totalmente acolhida pelas duas camadas da onda
    bx = w_svg - 14 - bw
    by = h_svg - 10 - bh

    is_dark = theme == "dark"
    bg = "#0f172a" if is_dark else "#f8fafc"
    v_bg = "#8b5cf6" if is_dark else "#7c3aed"
    border_col = "#c084fc" if is_dark else "#5b21b6"
    accent_col = "#a78bfa" if is_dark else "#7c3aed"
    l_col = "#cbd5e1" if is_dark else "#334155"
    v_col = "#ffffff"
    shadow_op = "0.42" if is_dark else "0.24"

    poly = f"M{cut},1 H{bw-1} V{bh-1-cut} L{bw-1-cut},{bh-1} H1 V{cut+1} Z"
    val_poly = f"M{lw},1 H{bw-1} V{bh-1-cut} L{bw-1-cut},{bh-1} H{lw} Z"

    wave1_vals = (
        "M0 0L 0 50Q 213.5 72 427 38T 854 58L 854 0 Z;"
        "M0 0L 0 58Q 213.5 66 427 44T 854 32L 854 0 Z;"
        "M0 0L 0 68Q 213.5 48 427 66T 854 32L 854 0 Z;"
        "M0 0L 0 50Q 213.5 72 427 38T 854 58L 854 0 Z"
    )
    wave2_vals = (
        "M0 0L 0 52Q 213.5 84 427 52T 854 62L 854 0 Z;"
        "M0 0L 0 62Q 213.5 52 427 26T 854 44L 854 0 Z;"
        "M0 0L 0 54Q 213.5 50 427 54T 854 68L 854 0 Z;"
        "M0 0L 0 52Q 213.5 84 427 52T 854 62L 854 0 Z"
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w_svg}" height="{h_svg}" viewBox="0 0 {w_svg} {h_svg}" role="img" aria-label="{escape(aria)}">
  <title>{escape(aria)}</title>
  <defs>
    <linearGradient id="footerWaveGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7C3AED"/>
      <stop offset="50%" stop-color="#2563EB"/>
      <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>
    <filter id="cyberBadgeShadow" x="-12%" y="-20%" width="124%" height="150%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#060913" flood-opacity="{shadow_op}"/>
    </filter>
  </defs>

  <g transform="rotate(180 {w_svg / 2} {h_svg / 2})">
    <path d="M0 0L 0 50Q 213.5 72 427 38T 854 58L 854 0 Z" fill="url(#footerWaveGrad)" opacity="0.4">
      <animate attributeName="d" dur="20s" repeatCount="indefinite"
        keyTimes="0;0.333;0.667;1" calcMode="spline"
        keySplines="0.2 0 0.2 1;0.2 0 0.2 1;0.2 0 0.2 1"
        begin="0s" values="{wave1_vals}"/>
    </path>
    <path d="M0 0L 0 58Q 213.5 51 427 40T 854 56L 854 0 Z" fill="url(#footerWaveGrad)" opacity="0.4">
      <animate attributeName="d" dur="20s" repeatCount="indefinite"
        keyTimes="0;0.333;0.667;1" calcMode="spline"
        keySplines="0.2 0 0.2 1;0.2 0 0.2 1;0.2 0 0.2 1"
        begin="-10s" values="{wave2_vals}"/>
    </path>
  </g>

  <g transform="translate({bx}, {by})" filter="url(#cyberBadgeShadow)">
    <path d="{poly}" fill="{bg}"/>
    <path d="{val_poly}" fill="{v_bg}"/>
    <line x1="{lw}" y1="1.5" x2="{lw}" y2="{bh - 1.5}" stroke="{border_col}" stroke-opacity="0.7" stroke-width="1"/>
    <path d="{poly}" fill="none" stroke="{border_col}" stroke-opacity="0.92" stroke-width="1.5"/>
    <rect x="1.5" y="7" width="3.5" height="16" fill="{accent_col}" opacity="0.92"/>
    <text x="{lw / 2 + 2:.1f}" y="19" fill="{l_col}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing=".8" text-anchor="middle">{escape(label_u)}</text>
    <text x="{lw + vw / 2 - 1:.1f}" y="19" fill="{v_col}" font-family="{FONT_MONO}" font-size="11.5" font-weight="800" letter-spacing=".5" text-anchor="middle">{escape(val_u)}</text>
  </g>
</svg>
"""


def generate_footer_waves(views_count: str = "403", out_dir: str = OUT):
    os.makedirs(out_dir, exist_ok=True)
    specs = [
        ("footer-wave-dark.svg", "VISUALIZAÇÕES", "dark", f"Rodapé em ondas — Visualizações: {views_count}"),
        ("footer-wave-light.svg", "VISUALIZAÇÕES", "light", f"Rodapé em ondas — Visualizações: {views_count}"),
        ("footer-wave-dark-en.svg", "VIEWS", "dark", f"Wave footer — Views: {views_count}"),
        ("footer-wave-light-en.svg", "VIEWS", "light", f"Wave footer — Views: {views_count}"),
    ]
    for fname, lbl, thm, aria in specs:
        with open(os.path.join(out_dir, fname), "w", encoding="utf-8") as f:
            f.write(render_footer_wave(lbl, views_count, thm, aria))


if __name__ == "__main__":
    generate_footer_waves(views_count="403", out_dir=OUT)
    print("Rodapés em ondas com badge Cyber de visualizações gerados em:", OUT)
