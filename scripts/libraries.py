#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera os SVGs (Dark/Light e PT/EN) das bibliotecas Python na Variação 1 — Quebra-Cabeça 2.0 (encaixes circulares + ícones vetoriais)."""

import os
from html import escape

OUT = os.environ.get("OUT_DIR", "assets")
FONT_SANS = "Segoe UI, -apple-system, BlinkMacSystemFont, Arial, sans-serif"


def ic_pandas(c1: str, c2: str = "#fde047") -> str:
    return (
        f'<rect x="3" y="4" width="3.5" height="16" rx="1.5" fill="{c1}"/>'
        f'<rect x="8.5" y="2" width="3.5" height="7" rx="1.5" fill="{c1}"/>'
        f'<rect x="8.5" y="11" width="3.5" height="3.2" rx="1.2" fill="{c2}"/>'
        f'<rect x="8.5" y="16" width="3.5" height="6" rx="1.5" fill="{c1}"/>'
        f'<rect x="14" y="5" width="3.5" height="6" rx="1.5" fill="{c1}"/>'
        f'<rect x="14" y="12.8" width="3.5" height="3.2" rx="1.2" fill="#f9a8d4"/>'
        f'<rect x="14" y="17.5" width="3.5" height="4.5" rx="1.5" fill="{c1}"/>'
        f'<rect x="19" y="4" width="3.5" height="16" rx="1.5" fill="{c1}"/>'
    )


def ic_numpy(c1: str) -> str:
    return (
        f'<polygon points="12,2 21,7 12,12 3,7" fill="{c1}" opacity=".95"/>'
        f'<polygon points="3,7 12,12 12,22 3,17" fill="{c1}" opacity=".72"/>'
        f'<polygon points="21,7 12,12 12,22 21,17" fill="{c1}" opacity=".48"/>'
    )


def ic_sklearn(c_blue: str = "#bae6fd", c_orange: str = "#fed7aa") -> str:
    return (
        f'<line x1="6" y1="17" x2="17" y2="7" stroke="{c_blue}" stroke-width="2"/>'
        f'<line x1="6" y1="17" x2="18" y2="16" stroke="{c_orange}" stroke-width="1.8"/>'
        f'<circle cx="6" cy="17" r="4.2" fill="{c_blue}"/>'
        f'<circle cx="17" cy="7" r="4.8" fill="{c_orange}"/>'
        f'<circle cx="18.5" cy="16.5" r="3" fill="{c_blue}" opacity=".85"/>'
    )


def ic_tensorflow(c1: str = "#ffffff") -> str:
    return (
        f'<path fill="{c1}" d="M12 2L4 6.5v3.6l5.2-3v13.4L12 22V8.8l2.8 1.6v3.3l2.8-1.6V8.9l-2.8-1.6V5.5L20 8.5V4.9L12 2z"/>'
    )


def ic_jupyter(c1: str = "#ffffff", c2: str = "#fde68a") -> str:
    return (
        f'<path d="M4 9.5C6.5 6 17.5 6 20 9.5" fill="none" stroke="{c1}" stroke-width="2.4" stroke-linecap="round"/>'
        f'<path d="M4 14.5C6.5 18 17.5 18 20 14.5" fill="none" stroke="{c1}" stroke-width="2.4" stroke-linecap="round"/>'
        f'<circle cx="18.5" cy="4.5" r="2" fill="{c2}"/>'
        f'<circle cx="5" cy="19.5" r="2.3" fill="{c1}"/>'
        f'<circle cx="5.5" cy="5" r="1.4" fill="{c1}"/>'
    )


def ic_matplotlib(c1: str = "#bae6fd", c2: str = "#a7f3d0", c3: str = "#fde68a") -> str:
    return (
        f'<circle cx="12" cy="12" r="9.5" fill="none" stroke="{c1}" stroke-width="1.6" opacity=".7"/>'
        f'<polygon points="12,12 12,3.5 18.5,7.5" fill="{c2}" opacity=".9"/>'
        f'<polygon points="12,12 19.5,14 14.5,19.5" fill="{c3}" opacity=".9"/>'
        f'<polygon points="12,12 5,15.5 7.5,7" fill="{c1}" opacity=".9"/>'
        f'<circle cx="12" cy="12" r="2" fill="#ffffff"/>'
    )


def render_puzzle_v1(theme: str, lang: str) -> str:
    is_dark = theme == "dark"
    stroke_sep = "#0d1117" if is_dark else "#ffffff"
    sub_col = "#94a3b8" if is_dark else "#475569"

    fills_dark = [
        ("#2e2585", "#4338ca"),
        ("#0b4a6f", "#0284c7"),
        ("#9a3412", "#ea580c"),
        ("#92400e", "#d97706"),
        ("#991b1b", "#ea580c"),
        ("#115e59", "#0d9488"),
    ]
    fills_light = [
        ("#4338ca", "#6366f1"),
        ("#0369a1", "#0ea5e9"),
        ("#c2410c", "#f97316"),
        ("#b45309", "#f59e0b"),
        ("#c2410c", "#fb923c"),
        ("#0f766e", "#14b8a6"),
    ]
    fills = fills_dark if is_dark else fills_light

    if lang == "pt":
        subtitle = "Bibliotecas para análise de dados, machine learning e visualização."
        title_tag = "Bibliotecas em peças de quebra-cabeça"
        desc_tag = "Pandas, NumPy, Scikit-learn, TensorFlow, Jupyter e Matplotlib em peças de quebra-cabeça com encaixes circulares e ícones."
        libs = [
            ("Pandas", "DataFrames & Tabelas"),
            ("NumPy", "Arrays & Álgebra"),
            ("Scikit-learn", "Machine Learning"),
            ("TensorFlow", "Deep Learning"),
            ("Jupyter", "Notebooks Interativos"),
            ("Matplotlib", "Gráficos & Plots"),
        ]
    else:
        subtitle = "Libraries for data analysis, machine learning and visualization."
        title_tag = "Libraries as interlocking puzzle pieces"
        desc_tag = "Pandas, NumPy, Scikit-learn, TensorFlow, Jupyter and Matplotlib shown as interlocking puzzle pieces with round tabs and icons."
        libs = [
            ("Pandas", "DataFrames & Tables"),
            ("NumPy", "N-D Arrays & Math"),
            ("Scikit-learn", "Machine Learning"),
            ("TensorFlow", "Deep Learning"),
            ("Jupyter", "Interactive Notebooks"),
            ("Matplotlib", "Charts & Plotting"),
        ]

    grads = []
    pieces = []
    pw = 146
    x0 = 22
    y0, y1 = 38, 104
    ym = (y0 + y1) / 2

    for i, (name, role) in enumerate(libs):
        c1, c2 = fills[i]
        grads.append(
            f'<linearGradient id="pg{i}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/>'
            f"</linearGradient>"
        )
        xl = x0 + i * pw
        xr = xl + pw

        if i == 0:
            left_edge = f"M {xl+12},{y0}"
            close_left = f"H {xl+12} Q {xl},{y1} {xl},{y1-12} V {y0+12} Q {xl},{y0} {xl+12},{y0} Z"
        else:
            left_edge = f"M {xl},{y0}"
            close_left = (
                f"H {xl} V {ym+10} "
                f"C {xl+4},{ym+10} {xl+15},{ym+12} {xl+15},{ym} "
                f"C {xl+15},{ym-12} {xl+4},{ym-10} {xl},{ym-10} "
                f"V {y0} Z"
            )

        if i < 5:
            right_edge = (
                f"H {xr} V {ym-10} "
                f"C {xr+4},{ym-10} {xr+15},{ym-12} {xr+15},{ym} "
                f"C {xr+15},{ym+12} {xr+4},{ym+10} {xr},{ym+10} "
                f"V {y1} "
            )
        else:
            right_edge = f"H {xr-12} Q {xr},{y0} {xr},{y0+12} V {y1-12} Q {xr},{y1} {xr-12},{y1} "

        d = left_edge + " " + right_edge + close_left
        cx = xl + pw / 2 + (4 if i > 0 else 0)
        icon_svg = (
            ic_pandas("#ffffff", "#fde047") if i == 0 else
            ic_numpy("#ffffff") if i == 1 else
            ic_sklearn("#bae6fd", "#fed7aa") if i == 2 else
            ic_tensorflow("#ffffff") if i == 3 else
            ic_jupyter("#ffffff", "#fde68a") if i == 4 else
            ic_matplotlib("#bae6fd", "#a7f3d0", "#fde68a")
        )
        pieces.append(
            f'  <path d="{d}" fill="url(#pg{i})" stroke="{stroke_sep}" stroke-width="2.4" stroke-linejoin="round"/>\n'
            f'  <g transform="translate({cx - 10:.1f}, {y0 + 8}) scale(0.85)">{icon_svg}</g>\n'
            f'  <text x="{cx:.1f}" y="{y0 + 44}" fill="#ffffff" font-family="{FONT_SANS}" font-size="13" font-weight="800" text-anchor="middle">{escape(name)}</text>\n'
            f'  <text x="{cx:.1f}" y="{y0 + 57}" fill="#e2e8f0" fill-opacity=".9" font-family="{FONT_SANS}" font-size="8.8" font-weight="600" text-anchor="middle">{escape(role)}</text>\n'
        )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 114" role="img" aria-labelledby="title description">\n'
        f'  <title id="title">{escape(title_tag)}</title>\n'
        f'  <desc id="description">{escape(desc_tag)}</desc>\n'
        f'  <defs>{"".join(grads)}</defs>\n'
        f'  <text x="460" y="21" fill="{sub_col}" font-family="{FONT_SANS}" font-size="13.5" font-style="italic" text-anchor="middle">{escape(subtitle)}</text>\n'
        + "".join(pieces)
        + "</svg>\n"
    )


def main():
    os.makedirs(OUT, exist_ok=True)
    for theme in ("dark", "light"):
        for lang in ("pt", "en"):
            sfx = "" if lang == "pt" else "-en"
            fname = f"library-puzzle-v2-{theme}{sfx}.svg"
            with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
                f.write(render_puzzle_v1(theme, lang))
    print("Quebra-Cabeça 2.0 (Variação 1) gerado em:", OUT)


if __name__ == "__main__":
    main()
