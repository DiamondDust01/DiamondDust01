#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera os cards SVG (Dark/Light e PT/EN) das bibliotecas Python no estilo Cyber/HUD Chanfrado — Upgrade 2C."""

import os
from html import escape

OUT = os.environ.get("OUT_DIR", "assets")
FONT_SANS = "Segoe UI, -apple-system, BlinkMacSystemFont, Arial, sans-serif"
FONT_MONO = "Cascadia Code, Fira Code, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"


def ic_pandas(c1: str, c2: str = "#facc15") -> str:
    return (
        f'<rect x="3" y="4" width="3.5" height="16" rx="1.5" fill="{c1}"/>'
        f'<rect x="8.5" y="2" width="3.5" height="7" rx="1.5" fill="{c1}"/>'
        f'<rect x="8.5" y="11" width="3.5" height="3.2" rx="1.2" fill="{c2}"/>'
        f'<rect x="8.5" y="16" width="3.5" height="6" rx="1.5" fill="{c1}"/>'
        f'<rect x="14" y="5" width="3.5" height="6" rx="1.5" fill="{c1}"/>'
        f'<rect x="14" y="12.8" width="3.5" height="3.2" rx="1.2" fill="#ec4899"/>'
        f'<rect x="14" y="17.5" width="3.5" height="4.5" rx="1.5" fill="{c1}"/>'
        f'<rect x="19" y="4" width="3.5" height="16" rx="1.5" fill="{c1}"/>'
    )


def ic_numpy(c1: str) -> str:
    return (
        f'<polygon points="12,2 21,7 12,12 3,7" fill="{c1}" opacity=".95"/>'
        f'<polygon points="3,7 12,12 12,22 3,17" fill="{c1}" opacity=".72"/>'
        f'<polygon points="21,7 12,12 12,22 21,17" fill="{c1}" opacity=".48"/>'
    )


def ic_sklearn(c_blue: str = "#38bdf8", c_orange: str = "#fb923c") -> str:
    return (
        f'<line x1="6" y1="17" x2="17" y2="7" stroke="{c_blue}" stroke-width="2"/>'
        f'<line x1="6" y1="17" x2="18" y2="16" stroke="{c_orange}" stroke-width="1.8"/>'
        f'<circle cx="6" cy="17" r="4.2" fill="{c_blue}"/>'
        f'<circle cx="17" cy="7" r="4.8" fill="{c_orange}"/>'
        f'<circle cx="18.5" cy="16.5" r="3" fill="{c_blue}" opacity=".85"/>'
    )


def ic_tensorflow(c1: str = "#fbbf24") -> str:
    return (
        f'<path fill="{c1}" d="M12 2L4 6.5v3.6l5.2-3v13.4L12 22V8.8l2.8 1.6v3.3l2.8-1.6V8.9l-2.8-1.6V5.5L20 8.5V4.9L12 2z"/>'
    )


def ic_jupyter(c1: str = "#f97316", c2: str = "#94a3b8") -> str:
    return (
        f'<path d="M4 9.5C6.5 6 17.5 6 20 9.5" fill="none" stroke="{c1}" stroke-width="2.4" stroke-linecap="round"/>'
        f'<path d="M4 14.5C6.5 18 17.5 18 20 14.5" fill="none" stroke="{c1}" stroke-width="2.4" stroke-linecap="round"/>'
        f'<circle cx="18.5" cy="4.5" r="2" fill="{c2}"/>'
        f'<circle cx="5" cy="19.5" r="2.3" fill="{c1}"/>'
        f'<circle cx="5.5" cy="5" r="1.4" fill="{c1}"/>'
    )


def ic_matplotlib(c1: str = "#38bdf8", c2: str = "#2dd4bf", c3: str = "#fbbf24") -> str:
    return (
        f'<circle cx="12" cy="12" r="9.5" fill="none" stroke="{c1}" stroke-width="1.6" opacity=".6"/>'
        f'<polygon points="12,12 12,3.5 18.5,7.5" fill="{c2}" opacity=".85"/>'
        f'<polygon points="12,12 19.5,14 14.5,19.5" fill="{c3}" opacity=".85"/>'
        f'<polygon points="12,12 5,15.5 7.5,7" fill="{c1}" opacity=".85"/>'
        f'<circle cx="12" cy="12" r="2" fill="#ffffff"/>'
    )


def render_libraries_cyber(theme: str, lang: str) -> str:
    is_dark = theme == "dark"
    panel_bg = "#090f1d" if is_dark else "#f8fafc"
    card_bg = "#11192c" if is_dark else "#ffffff"
    bdr = "#1e293b" if is_dark else "#cbd5e1"
    txt = "#f8fafc" if is_dark else "#0f172a"
    muted = "#94a3b8" if is_dark else "#64748b"
    hdr_col = "#38bdf8" if is_dark else "#0284c7"
    code_box = "#080d18" if is_dark else "#f1f5f9"
    seg_off = "#1e293b" if is_dark else "#e2e8f0"

    if lang == "pt":
        header = "BIBLIOTECAS · ANÁLISE DE DADOS · MACHINE LEARNING · VISUALIZAÇÃO"
        title_tag = "Bibliotecas para análise de dados, machine learning e visualização"
        desc_tag = "Pandas, NumPy, Scikit-learn, TensorFlow, Jupyter e Matplotlib em módulos Cyber/HUD com exemplos de código."
        items = [
            ("01", "Pandas", "DataFrames & Tabelas", "df.groupby()", "#818cf8" if is_dark else "#6366f1", 5),
            ("02", "NumPy", "Arrays & Álgebra", "np.ndarray", "#38bdf8" if is_dark else "#0284c7", 5),
            ("03", "Scikit-learn", "Machine Learning", "model.fit(X,y)", "#fb923c" if is_dark else "#ea580c", 4),
            ("04", "TensorFlow", "Deep Learning", "tf.keras.layers", "#fbbf24" if is_dark else "#d97706", 4),
            ("05", "Jupyter", "Notebooks Lab", "cell.execute()", "#f97316" if is_dark else "#ea580c", 5),
            ("06", "Matplotlib", "Gráficos & Plots", "plt.subplots()", "#2dd4bf" if is_dark else "#0d9488", 5),
        ]
    else:
        header = "LIBRARIES · DATA ANALYSIS · MACHINE LEARNING · VISUALIZATION"
        title_tag = "Libraries for data analysis, machine learning and visualization"
        desc_tag = "Pandas, NumPy, Scikit-learn, TensorFlow, Jupyter and Matplotlib shown as Cyber/HUD modules with code snippets."
        items = [
            ("01", "Pandas", "DataFrames & Tables", "df.groupby()", "#818cf8" if is_dark else "#6366f1", 5),
            ("02", "NumPy", "N-D Arrays & Math", "np.ndarray", "#38bdf8" if is_dark else "#0284c7", 5),
            ("03", "Scikit-learn", "Machine Learning", "model.fit(X,y)", "#fb923c" if is_dark else "#ea580c", 4),
            ("04", "TensorFlow", "Deep Learning", "tf.keras.layers", "#fbbf24" if is_dark else "#d97706", 4),
            ("05", "Jupyter", "Interactive Lab", "cell.execute()", "#f97316" if is_dark else "#ea580c", 5),
            ("06", "Matplotlib", "Charts & Plotting", "plt.subplots()", "#2dd4bf" if is_dark else "#0d9488", 5),
        ]

    H = 160
    mods = []
    for i, (num, name, role, snippet, neon, lvl) in enumerate(items):
        x = 20 + i * 148
        y = 44
        w, h, cut = 136, 98, 9
        poly = f"M{x+cut},{y} H{x+w} V{y+h-cut} L{x+w-cut},{y+h} H{x} V{y+cut} Z"
        icon_svg = (
            ic_pandas(neon) if i == 0 else
            ic_numpy(neon) if i == 1 else
            ic_sklearn("#38bdf8" if is_dark else "#0284c7", "#fb923c" if is_dark else "#ea580c") if i == 2 else
            ic_tensorflow(neon) if i == 3 else
            ic_jupyter(neon, muted) if i == 4 else
            ic_matplotlib("#38bdf8" if is_dark else "#0284c7", neon, "#fbbf24" if is_dark else "#d97706")
        )
        segs = "".join(
            f'<rect x="{x + 86 + s * 8}" y="{y + 12}" width="6" height="4" rx="1" fill="{neon if s < lvl else seg_off}"/>'
            for s in range(5)
        )
        link = (
            f'<line x1="{x+w}" y1="{y+h/2}" x2="{x+148}" y2="{y+h/2}" stroke="{neon}" stroke-width="1.8" stroke-dasharray="3 2"/>'
            if i < 5
            else ""
        )
        mods.append(
            f'  <path d="{poly}" fill="{card_bg}" stroke="{neon}" stroke-opacity=".8" stroke-width="1.5"/>\n'
            f'  <rect x="{x}" y="{y+12}" width="3.5" height="22" fill="{neon}"/>\n'
            f'  <g transform="translate({x+12}, {y+10}) scale(0.9)">{icon_svg}</g>\n'
            f'  <text x="{x+w-10}" y="{y+26}" fill="{neon}" opacity=".75" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" text-anchor="end">[{num}]</text>\n'
            f'  {segs}\n'
            f'  <text x="{x+12}" y="{y+50}" fill="{txt}" font-family="{FONT_MONO}" font-size="12" font-weight="800">{escape(name)}</text>\n'
            f'  <text x="{x+12}" y="{y+64}" fill="{muted}" font-family="{FONT_SANS}" font-size="9.4" font-weight="600">{escape(role)}</text>\n'
            f'  <rect x="{x+10}" y="{y+73}" width="{w-20}" height="17" rx="3" fill="{code_box}" stroke="{neon}" stroke-opacity=".28"/>\n'
            f'  <text x="{x+16}" y="{y+85}" fill="{neon}" font-family="{FONT_MONO}" font-size="9.3" font-weight="700">&gt; {escape(snippet)}</text>\n'
            + (f"  {link}\n" if link else "")
        )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 {H}" role="img" aria-labelledby="title description">\n'
        f'  <title id="title">{escape(title_tag)}</title>\n'
        f'  <desc id="description">{escape(desc_tag)}</desc>\n'
        f'  <path d="M14,2 H918 V{H-14} L904,{H-2} H2 V14 Z" fill="{panel_bg}" stroke="{bdr}" stroke-width="1.5"/>\n'
        f'  <rect x="20" y="15" width="4" height="14" fill="{hdr_col}"/>\n'
        f'  <text x="32" y="26" fill="{hdr_col}" font-family="{FONT_MONO}" font-size="10.8" font-weight="700" letter-spacing="1.2">{escape(header)}</text>\n'
        + "".join(mods)
        + "</svg>\n"
    )


def main():
    os.makedirs(OUT, exist_ok=True)
    for theme in ("dark", "light"):
        for lang in ("pt", "en"):
            sfx = "" if lang == "pt" else "-en"
            fname = f"libraries-cyber-{theme}{sfx}.svg"
            with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
                f.write(render_libraries_cyber(theme, lang))
    print("Upgrade 2C SVGs gerados em:", OUT)


if __name__ == "__main__":
    main()
