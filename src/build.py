# -*- coding: utf-8 -*-
"""Gera Genus-Pitch.html (arquivo único, funciona offline) e roteiro-de-cliques.md.

    py -3 src/build.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import assets  # noqa: E402

if len(sys.argv) == 3:  # build.py <pasta das capturas> <pasta das fontes>
    assets.prepare_media(Path(sys.argv[1]), Path(sys.argv[2]))

import slides  # noqa: E402

LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215"
EXT = "U+0100-02BA,U+1E00-1E9F,U+20A0-20AB"
faces = "".join(
    f"@font-face{{font-family:Manrope;font-weight:200 800;src:url(data:font/woff2;base64,{assets.font(f)}) format('woff2');unicode-range:{r}}}"
    for f, r in [("manrope-latin.woff2", LATIN), ("manrope-ext.woff2", EXT)])

sections = "".join(
    f'<section class="slide {s["cls"]}" id="{s["id"]}" data-steps="{s["steps"]}">{s["html"]}</section>' for s in slides.S)
data = {"main": slides.MAIN, "slides": [{"steps": s["steps"], "notes": s["notes"], "time": s["time"]} for s in slides.S]}
helptext = ("<b>→ Espaço PageDown</b> avançar<br><b>← PageUp</b> voltar<br><b>F</b> tela cheia<br><b>N</b> janela do apresentador (roteiro e relógio)<br>"
            "<b>B</b> tela preta<br><b>Q</b> perguntas da banca (1–6, Esc volta)<br><b>Home</b> recomeçar")
html = f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Genus · Startup Challenge UMC 2026</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 28 28'%3E%3Crect width='28' height='28' rx='5' fill='%23102c50'/%3E%3Ccircle cx='18' cy='10' r='4' fill='%23dbff00'/%3E%3Crect x='6' y='18' width='16' height='3' rx='1.5' fill='%23fff'/%3E%3C/svg%3E">
<style>{faces}{(HERE / "deck.css").read_text(encoding="utf-8")}</style></head>
<body><div id="stage">{sections}<div id="sweep"></div></div>
<div id="black"></div><div id="help">{helptext}</div>
<script>window.DECK={json.dumps(data, ensure_ascii=False)};</script>
<script>{(HERE / "deck.js").read_text(encoding="utf-8")}</script></body></html>'''
out = HERE.parent / "Genus-Pitch.html"
out.write_text(html, encoding="utf-8")

md = ["# Genus · roteiro de cliques", "",
      "Cada linha numerada é **um clique**; a frase é o que você fala depois dele. Linha “ao entrar” é o que se fala assim que o slide aparece (a passagem para ele também é um clique).", ""]
for i, s in enumerate(slides.S[: slides.MAIN]):
    md.append(f"## Slide {i + 1} · {s['id']} (alvo {s['time']})")
    md.append(f"- ao entrar: {s['notes'][0]}")
    md += [f"{k}. {n}" for k, n in enumerate(s["notes"]) if k]
    md.append("")
(HERE.parent / "roteiro-de-cliques.md").write_text("\n".join(md), encoding="utf-8")
clicks = sum(s["steps"] for s in slides.S[: slides.MAIN]) + slides.MAIN - 1
print(f"{out}  {out.stat().st_size / 1024:.0f} KB · {slides.MAIN} slides + {len(slides.S) - slides.MAIN} de apoio · {clicks} cliques")
