#!/usr/bin/env python3
"""Escolhe a frase do dia (rotação diária) e gera os cards SVG (PT/EN, tema escuro/claro).

As frases em português são traduções livres das originais."""
import datetime, os, textwrap
from html import escape

OUT = os.environ.get("OUT_DIR", "assets")

# (inglês, português, autor)
QUOTES = [
    ("The best way to predict the future is to invent it.", "A melhor maneira de prever o futuro é inventá-lo.", "Alan Kay"),
    ("Talk is cheap. Show me the code.", "Falar é fácil. Mostre-me o código.", "Linus Torvalds"),
    ("Programs must be written for people to read, and only incidentally for machines to execute.", "Programas devem ser escritos para pessoas lerem e, apenas incidentalmente, para máquinas executarem.", "Abelson & Sussman, SICP"),
    ("Premature optimization is the root of all evil.", "A otimização prematura é a raiz de todo o mal.", "Donald Knuth"),
    ("Simplicity is prerequisite for reliability.", "A simplicidade é pré-requisito para a confiabilidade.", "Edsger W. Dijkstra"),
    ("All models are wrong, but some are useful.", "Todos os modelos estão errados, mas alguns são úteis.", "George Box"),
    ("The purpose of computing is insight, not numbers.", "O propósito da computação é o discernimento, não os números.", "Richard Hamming"),
    ("The important thing is not to stop questioning.", "O importante é não parar de questionar.", "Albert Einstein"),
    ("If I have seen further, it is by standing on the shoulders of giants.", "Se enxerguei mais longe, foi por estar sobre os ombros de gigantes.", "Isaac Newton"),
    ("Make it work, make it right, make it fast.", "Faça funcionar, faça certo, faça rápido.", "Kent Beck"),
    ("Errors should never pass silently.", "Erros nunca devem passar em silêncio.", "The Zen of Python"),
    ("Simple is better than complex.", "O simples é melhor que o complexo.", "The Zen of Python"),
    ("Readability counts.", "Legibilidade conta.", "The Zen of Python"),
    ("Torture the data, and it will confess to anything.", "Torture os dados e eles confessarão qualquer coisa.", "Ronald Coase"),
]

LANGS = {
    "pt": dict(idx=1, label="FRASE DO DIA", suffix=""),
    "en": dict(idx=0, label="QUOTE OF THE DAY", suffix="-en"),
}
THEMES = {
    "dark": dict(bg1="#111827", bg2="#15152d", stroke="#293548", label="#38bdf8", text="#e2e8f0", muted="#94a3b8"),
    "light": dict(bg1="#ffffff", bg2="#f6f8fa", stroke="#d0d7de", label="#0969da", text="#24292f", muted="#57606a"),
}
FONT = "Segoe UI, Arial, sans-serif"

def render(text, author, label, t):
    lines = textwrap.wrap(text, 70)
    W, top, lh = 900, 66, 25
    H = top + lh * len(lines) + 46
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title description">',
           f'  <title id="title">{escape(label)}</title>',
           f'  <desc id="description">{escape(text)} — {escape(author)}</desc>',
           f'  <defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>'
           '<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#38bdf8"/><stop offset="1" stop-color="#c084fc"/></linearGradient></defs>',
           f'  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="url(#bg)" stroke="{t["stroke"]}" stroke-width="2"/>',
           f'  <rect x="28" y="26" width="4" height="{H-52}" rx="2" fill="url(#bar)"/>',
           f'  <text x="48" y="38" fill="{t["label"]}" font-family="{FONT}" font-size="12" font-weight="600" letter-spacing="2.5">{escape(label)}</text>']
    for i, ln in enumerate(lines):
        pre = "“" if i == 0 else ""
        post = "”" if i == len(lines) - 1 else ""
        out.append(f'  <text x="48" y="{top + 8 + i*lh}" fill="{t["text"]}" font-family="{FONT}" font-size="18" font-style="italic">{pre}{escape(ln)}{post}</text>')
    out.append(f'  <text x="{W-32}" y="{H-22}" fill="{t["muted"]}" font-family="{FONT}" font-size="13" text-anchor="end">— {escape(author)}</text>')
    out.append('</svg>\n')
    return "\n".join(out)

def main():
    today = datetime.datetime.now(datetime.timezone.utc).date()
    q = QUOTES[today.toordinal() % len(QUOTES)]
    os.makedirs(OUT, exist_ok=True)
    for L in LANGS.values():
        for name, t in THEMES.items():
            with open(os.path.join(OUT, f"quote-{name}{L['suffix']}.svg"), "w", encoding="utf-8") as f:
                f.write(render(q[L["idx"]], q[2], L["label"], t))
    print(today, "->", q[0], "-", q[2])

if __name__ == "__main__":
    main()
