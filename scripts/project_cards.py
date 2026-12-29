#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera os cards SVG dos Projetos 01 e 02 (ERCEMAPI e Visão Química) no formato
Opção 12A — Lousa Escolar Verde-Escura Clássica (Dark/Light e PT/EN)."""

import os
from html import escape

OUT = os.environ.get("OUT_DIR", "assets")
FONT_SANS = "Segoe UI, -apple-system, BlinkMacSystemFont, Arial, sans-serif"
FONT_MONO = "Cascadia Code, Fira Code, SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"
FONT_SCRIPT = "Segoe Script, 'Brush Script MT', cursive"


def card_texts(proj: str, lang: str) -> dict:
    if proj == "ercemapi":
        if lang == "pt":
            return dict(
                title="ERCEMAPI",
                desc_meta="Lousa escolar ilustrada do projeto ERCEMAPI com grafo de busca e código Python.",
                kicker="PROJETO 01  ·  Computação & Educação",
                sub="Computação, educação e aprendizagem",
                detail="Desafios OBI Quest e tutoria pedagógica com IA",
                tags=["OBI", "IA", "WEB", "ANDROID", "WINDOWS"],
                cta="Abrir repositório",
                code1="def busca_obi(g, u):",
                code2="    visitados.add(u)",
                note="IA Tutor · O(V + E)",
            )
        return dict(
            title="ERCEMAPI",
            desc_meta="Illustrated school chalkboard card for ERCEMAPI with a search graph and Python snippet.",
            kicker="PROJECT 01  ·  Computing & Education",
            sub="Computing, education and learning",
            detail="OBI Quest challenges and pedagogical AI tutoring",
            tags=["OBI", "AI", "WEB", "ANDROID", "WINDOWS"],
            cta="Open repository",
            code1="def obi_search(g, u):",
            code2="    visited.add(u)",
            note="AI Tutor · O(V + E)",
        )
    if lang == "pt":
        return dict(
            title="Visão Química",
            desc_meta="Lousa escolar ilustrada do projeto Visão Química com elemento IUPAC, Erlenmeyer e anel benzênico.",
            kicker="PROJETO 02  ·  Ciências & Laboratório",
            sub="Estudo e treino de Química",
            detail="Trilhas por etapa, 477 questões e tabela IUPAC",
            tags=["OFFLINE", "WEB", "ANDROID", "WINDOWS"],
            cta="Explorar repositório",
            elem_name="Carbono",
            chem_l1="C₆H₆ · SMILES",
            chem_l2="477 questões",
        )
    return dict(
        title="Visão Química",
        desc_meta="Illustrated school chalkboard card for Visão Química with IUPAC element, flask and benzene ring.",
        kicker="PROJECT 02  ·  Science & Lab Study",
        sub="Chemistry study and practice",
        detail="Grade tracks, 477 questions & IUPAC periodic tools",
        tags=["OFFLINE", "WEB", "ANDROID", "WINDOWS"],
        cta="Explore repository",
        elem_name="Carbon",
        chem_l1="C₆H₆ · SMILES",
        chem_l2="477 questions",
    )


def palette_12a(proj: str, theme: str) -> dict:
    is_dark = theme == "dark"
    is_erc = proj == "ercemapi"
    return dict(
        b1="#1b3a2b",
        b2="#132a1f",
        dust="#e2f2e9",
        frame_outer="#8c5a2b",
        frame_inner="#a9713b",
        corner="#5c3818",
        tray_top="#9b6634",
        tray_bot="#69411c",
        txt="#f8fafc",
        sub="#d9efe3",
        c_main="#93c5fd" if is_erc else "#fde047",
        c_sec="#fde047" if is_erc else "#86efac",
        c_tert="#f87171" if is_erc else "#86efac",
        tag_bg="#0f2319",
        shadow_op=".28" if is_dark else ".18",
    )


def chalk_illustration_ercemapi(p: dict, t: dict) -> str:
    box_fill = p["tag_bg"]
    # Todo o grupo fica entre x = 368 e x = 526 (17px de folga interna antes da moldura em x = 543)
    return f'''
    <g transform="translate(368, 34)" opacity=".82">
      <!-- Grafo de busca OBI desenhado a giz -->
      <g transform="translate(80, 44)" stroke="{p['c_main']}" stroke-width="1.9" fill="none" stroke-linecap="round">
        <line x1="0" y1="-25" x2="-27" y2="8" stroke-dasharray="3 2"/>
        <line x1="0" y1="-25" x2="27" y2="8"/>
        <line x1="27" y1="8" x2="10" y2="37" stroke-dasharray="3 2"/>
        <line x1="-27" y1="8" x2="-10" y2="37"/>

        <circle cx="0" cy="-25" r="10" fill="{box_fill}" stroke="{p['c_sec']}" stroke-width="2"/>
        <text x="0" y="-21.5" fill="{p['c_sec']}" stroke="none" font-family="{FONT_MONO}" font-size="9.5" font-weight="800" text-anchor="middle">s</text>

        <circle cx="-27" cy="8" r="9" fill="{box_fill}"/>
        <text x="-27" y="11.5" fill="{p['txt']}" stroke="none" font-family="{FONT_MONO}" font-size="9" font-weight="700" text-anchor="middle">u</text>

        <circle cx="27" cy="8" r="9" fill="{box_fill}" stroke="{p['c_tert']}"/>
        <text x="27" y="11.5" fill="{p['c_tert']}" stroke="none" font-family="{FONT_MONO}" font-size="9" font-weight="700" text-anchor="middle">v</text>

        <circle cx="-10" cy="37" r="7" fill="{box_fill}"/>
        <circle cx="10" cy="37" r="7" fill="{box_fill}" stroke="{p['c_sec']}"/>
      </g>

      <!-- Bloco de código a giz na lousa (largura 156 -> termina em x = 524, 19px antes da moldura) -->
      <g transform="translate(0, 106)">
        <rect x="0" y="0" width="156" height="54" rx="7" fill="{box_fill}" fill-opacity=".65" stroke="{p['c_main']}" stroke-opacity=".48" stroke-dasharray="4 3"/>
        <text x="9" y="18.5" fill="{p['c_sec']}" font-family="{FONT_MONO}" font-size="9.4" font-weight="700">{escape(t['code1'])}</text>
        <text x="9" y="33.5" fill="{p['txt']}" font-family="{FONT_MONO}" font-size="9.2">{escape(t['code2'])}</text>
        <text x="9" y="47.5" fill="{p['c_main']}" font-family="{FONT_SCRIPT}" font-size="10.2">{escape(t['note'])}</text>
      </g>
    </g>'''


def chalk_illustration_quimica(p: dict, t: dict) -> str:
    box_fill = p["tag_bg"]
    # Todo o grupo fica entre x = 374 e x = 524 (19px de folga limpa antes da moldura em x = 543!)
    return f'''
    <g transform="translate(374, 30)" opacity=".84">
      <!-- Célula IUPAC do Carbono -->
      <g transform="translate(0, 8)">
        <rect x="0" y="0" width="64" height="70" rx="7" fill="{box_fill}" fill-opacity=".70" stroke="{p['c_sec']}" stroke-width="1.8"/>
        <text x="7" y="14.5" fill="{p['c_sec']}" font-family="{FONT_MONO}" font-size="9.2" font-weight="800">6</text>
        <text x="57" y="14.5" fill="{p['sub']}" font-family="{FONT_MONO}" font-size="8" text-anchor="end">12.01</text>
        <text x="32" y="44" fill="{p['txt']}" font-family="{FONT_SANS}" font-size="24" font-weight="800" text-anchor="middle">C</text>
        <text x="32" y="60.5" fill="{p['c_main']}" font-family="{FONT_SANS}" font-size="9" font-weight="700" text-anchor="middle">{escape(t['elem_name'])}</text>
      </g>

      <!-- Frasco Erlenmeyer borbulhando (centro em x = 374 + 114 = 488, borda direita em 510) -->
      <g transform="translate(114, 47)" stroke="{p['c_main']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none">
        <path d="M-9,-25 H9 M-5,-25 V-11 L-21,18 Q-24,24 -17,24 H17 Q24,24 21,18 L5,-11 V-25"/>
        <path d="M-14,8 Q-5,4 0,8 T14,8 L19,17 Q21,21 16,21 H-16 Q-21,21 -19,17 Z" fill="{p['c_main']}" fill-opacity=".30" stroke="none"/>
        <circle cx="-4" cy="14.5" r="2.1" fill="{p['c_sec']}" stroke="none"/>
        <circle cx="5" cy="11.5" r="1.7" fill="{p['txt']}" stroke="none"/>
        <circle cx="2" cy="-3" r="1.9" fill="{p['c_sec']}" stroke="none"/>
        <circle cx="-3" cy="-15" r="1.5" fill="{p['c_tert']}" stroke="none"/>
      </g>

      <!-- Anel de Benzeno + Legenda compacta contida dentro de um quadro tracejado (largura 148 -> termina em x = 522!) -->
      <g transform="translate(0, 98)">
        <rect x="0" y="0" width="148" height="58" rx="7" fill="{box_fill}" fill-opacity=".60" stroke="{p['c_sec']}" stroke-opacity=".45" stroke-dasharray="4 3"/>
        <g transform="translate(24, 29)" stroke="{p['c_main']}" stroke-width="1.7" fill="none">
          <polygon points="0,-16 14,-8 14,8 0,16 -14,8 -14,-8"/>
          <circle cx="0" cy="0" r="7.5" stroke="{p['c_sec']}" stroke-dasharray="3.5 2"/>
        </g>
        <text x="47" y="24.5" fill="{p['txt']}" font-family="{FONT_MONO}" font-size="10.2" font-weight="700">{escape(t['chem_l1'])}</text>
        <text x="47" y="42.5" fill="{p['c_sec']}" font-family="{FONT_SCRIPT}" font-size="10.8">{escape(t['chem_l2'])}</text>
      </g>
    </g>'''


def render_lousa_12a(proj: str, theme: str, lang: str) -> str:
    t = card_texts(proj, lang)
    p = palette_12a(proj, theme)

    pills = []
    px = 34
    for tg in t["tags"]:
        pw = round(len(tg) * 7.5 + 20)
        pills.append(
            f'    <rect x="{px}" y="190" width="{pw}" height="25" rx="6" fill="{p["tag_bg"]}" fill-opacity=".55" stroke="{p["c_main"]}" stroke-opacity=".72" stroke-width="1.4"/>\n'
            f'    <text x="{px + pw / 2:.1f}" y="206.5" fill="{p["c_main"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" text-anchor="middle">{escape(tg)}</text>'
        )
        px += pw + 7

    right_art = chalk_illustration_ercemapi(p, t) if proj == "ercemapi" else chalk_illustration_quimica(p, t)

    red_chalk = '<rect x="352" y="259.5" width="24" height="4.8" rx="2" fill="#f87171"/>\n  ' if proj == "ercemapi" else ""

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 284" role="img" aria-labelledby="title description">
  <title id="title">{escape(t['title'])}</title>
  <desc id="description">{escape(t['desc_meta'])}</desc>
  <defs>
    <linearGradient id="bd" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{p['b1']}"/>
      <stop offset="100%" stop-color="{p['b2']}"/>
    </linearGradient>
    <linearGradient id="fr" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{p['frame_inner']}"/>
      <stop offset="100%" stop-color="{p['frame_outer']}"/>
    </linearGradient>
    <radialGradient id="dust" cx="68%" cy="44%" r="52%">
      <stop offset="0%" stop-color="{p['dust']}" stop-opacity=".09"/>
      <stop offset="100%" stop-color="{p['dust']}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="boardClip">
      <rect x="14" y="14" width="528" height="248" rx="7"/>
    </clipPath>
  </defs>

  <!-- Sombra externa projetada na página -->
  <rect x="7" y="9" width="548" height="270" rx="15" fill="#000000" opacity="{p['shadow_op']}"/>

  <!-- Moldura de madeira da lousa -->
  <rect x="3" y="3" width="550" height="270" rx="14" fill="url(#fr)" stroke="{p['corner']}" stroke-width="1.6"/>
  <g fill="{p['corner']}" opacity=".55">
    <circle cx="13" cy="13" r="2.2"/><circle cx="543" cy="13" r="2.2"/>
    <circle cx="13" cy="263" r="2.2"/><circle cx="543" cy="263" r="2.2"/>
  </g>

  <!-- Superfície verde-escura clássica da lousa -->
  <rect x="13" y="13" width="530" height="250" rx="8" fill="url(#bd)" stroke="{p['corner']}" stroke-opacity=".65" stroke-width="1.4"/>

  <!-- Conteúdo recortado estritamente dentro da área interna da lousa -->
  <g clip-path="url(#boardClip)">
    <rect x="13" y="13" width="530" height="250" fill="url(#dust)"/>
    <path d="M54 72 Q190 62 330 78 M80 165 Q220 155 340 170" fill="none" stroke="{p['dust']}" stroke-opacity=".04" stroke-width="14" stroke-linecap="round"/>

    {right_art}

    <text x="34" y="46" fill="{p['c_sec']}" font-family="{FONT_SCRIPT}" font-size="14.5" font-weight="700">{escape(t['kicker'])}</text>
    <text x="34" y="94" fill="{p['txt']}" font-family="{FONT_SANS}" font-size="32" font-weight="800">{escape(t['title'])}</text>
    <path d="M34 105 C110 107 185 103 258 106" fill="none" stroke="{p['c_main']}" stroke-width="2.2" stroke-linecap="round" opacity=".82"/>
    <path d="M38 110 C95 111 155 109 210 111" fill="none" stroke="{p['c_sec']}" stroke-width="1.2" stroke-linecap="round" opacity=".55"/>

    <text x="34" y="137" fill="{p['txt']}" opacity=".95" font-family="{FONT_SANS}" font-size="15" font-weight="600">{escape(t['sub'])}</text>
    <text x="34" y="162" fill="{p['sub']}" opacity=".90" font-family="{FONT_SANS}" font-size="12.6">{escape(t['detail'])}</text>

{chr(10).join(pills)}

    <text x="34" y="245" fill="{p['c_sec']}" font-family="{FONT_SANS}" font-size="13.8" font-weight="800">{escape(t['cta'])}  →</text>
  </g>

  <!-- Calha inferior (bandeja) + Gizes + Apagador em 2 camadas (feltro + madeira) -->
  <rect x="44" y="264" width="468" height="8" rx="2.5" fill="{p['tray_top']}" stroke="{p['tray_bot']}" stroke-width="1.2"/>
  {red_chalk}<rect x="382" y="259.5" width="26" height="4.8" rx="2" fill="#ffffff" stroke="#94a3b8" stroke-width=".5"/>
  <rect x="414" y="259.5" width="24" height="4.8" rx="2" fill="{p['c_main']}"/>
  <rect x="444" y="259.5" width="22" height="4.8" rx="2" fill="{p['c_sec']}"/>
  <rect x="474" y="258.5" width="38" height="5.8" rx="1.5" fill="#cbd5e1"/>
  <rect x="474" y="253.5" width="38" height="5.5" rx="2" fill="#c2884e"/>
</svg>
'''


def main():
    os.makedirs(OUT, exist_ok=True)
    for theme in ("dark", "light"):
        lt = "" if theme == "dark" else "-light"
        with open(os.path.join(OUT, f"ercemapi-featured-card{lt}-v4.svg"), "w", encoding="utf-8") as f:
            f.write(render_lousa_12a("ercemapi", theme, "pt"))
        with open(os.path.join(OUT, f"ercemapi-featured-card{lt}-v4-en.svg"), "w", encoding="utf-8") as f:
            f.write(render_lousa_12a("ercemapi", theme, "en"))
        with open(os.path.join(OUT, f"visao-quimica-card{lt}-v2.svg"), "w", encoding="utf-8") as f:
            f.write(render_lousa_12a("visao-quimica", theme, "pt"))
        with open(os.path.join(OUT, f"visao-quimica-card{lt}-v2-en.svg"), "w", encoding="utf-8") as f:
            f.write(render_lousa_12a("visao-quimica", theme, "en"))
    print("8 cards Opção 12A (Lousa Escolar Verde-Escura) gerados em:", OUT)


if __name__ == "__main__":
    main()
