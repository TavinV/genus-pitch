# -*- coding: utf-8 -*-
"""Recursos da marca e do produto, lidos do repositório e embutidos no HTML."""
import base64
import json
import re
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
MEDIA = HERE / "media"  # telas capturadas, fotos, fontes e ícones
BRAND = HERE / "brand"  # logo oficial do Genus
ICONS = json.loads((MEDIA / "icons.json").read_text(encoding="utf-8"))


def icon(name, weight="regular"):
    """Ícone Phosphor (o mesmo conjunto do produto). Só os usados estão em media/icons.json."""
    return ICONS[f"{name}:{weight}"]


def img(name):
    data = (MEDIA / f"{name}.jpg").read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(data).decode()


def png(name):
    return "data:image/png;base64," + base64.b64encode((MEDIA / f"{name}.png").read_bytes()).decode()


def font(file):
    return base64.b64encode((MEDIA / file).read_bytes()).decode()


def mark(size, border=False, cls=""):
    """Símbolo oficial (docs/brand/genus-simbolo.svg)."""
    stroke = ' stroke="#ffffff" stroke-opacity=".25" stroke-width=".6"' if border else ""
    return (f'<svg class="{cls}" viewBox="0 0 28 28" width="{size}" height="{size}" style="flex:none">'
            f'<rect width="28" height="28" rx="8" fill="#102c50"{stroke}/><circle cx="18" cy="10" r="4" fill="#dbff00"/>'
            '<rect x="6" y="18" width="16" height="3" rx="1.5" fill="#ffffff"/></svg>')


def _letters():
    """Separa o caminho do logotipo oficial em G, e, n, u, s, sem alterar o desenho."""
    svg = (BRAND / "genus-logo-escuro.svg").read_text(encoding="utf-8")
    d = re.search(r'<path fill="#ffffff" d="([^"]+)"', svg).group(1)
    subs = ["M" + s for s in d.split("M") if s]
    groups = [[] for _ in range(5)]
    for s in subs:
        x = float(re.match(r"M([\d.]+)", s).group(1))
        i = 0 if x < 52.5 else 1 if x < 64 else 2 if x < 76 else 3 if x < 87 else 4
        groups[i].append(s)
    return ["".join(g) for g in groups]


def logo(left, top, width):
    h = width * 28 / 97.5
    letters = "".join(f'<path class="lt" fill="#ffffff" d="{d}"/>' for d in _letters())
    return (f'<svg class="logo" viewBox="0 0 97.5 28" style="left:{left}px;top:{top}px;width:{width}px;height:{h:.0f}px">'
            '<line class="horizon" x1="-80" y1="19.5" x2="180" y2="19.5"/>'
            '<g class="sq"><rect width="28" height="28" rx="8" fill="#102c50" stroke="#8aa9cf" stroke-opacity=".35" stroke-width=".18"/></g>'
            '<circle class="ring" cx="18" cy="10" r="4"/><circle class="ring r2" cx="18" cy="10" r="4"/>'
            '<circle class="sun" cx="18" cy="10" r="4" fill="#dbff00"/>'
            '<rect class="bar" x="6" y="18" width="16" height="3" rx="1.5" fill="#ffffff"/>'
            f'{letters}</svg>')


def field(opacity=1):
    """Linhas de plantio em perspectiva: o motivo do símbolo (sol sobre a linha)."""
    paths = ""
    for i in range(-9, 10):
        paths += f'<path d="M{960 + i * 38} 40 C{960 + i * 90} 150 {960 + i * 170} 270 {960 + i * 300} 430"/>'
    paths += '<path d="M0 40H1920"/>'
    return f'<svg class="field" viewBox="0 0 1920 420" style="opacity:{opacity}">{paths}</svg>'


def prepare_media(shots: Path, fonts: Path):
    MEDIA.mkdir(exist_ok=True)

    def save(src, dst, width, crop=None):
        im = Image.open(shots / src).convert("RGB")
        if crop:
            im = im.crop((0, 0, im.width, int(im.width * crop)))
        im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
        im.save(MEDIA / dst, quality=88, optimize=True)

    for n in ["home", "apuracao", "banco-horas", "atestados", "fechamento", "ferias"]:
        save(f"rh-{n}.png", f"rh-{n}.jpg", 1600, crop=0.625)
    save("totem-home.png", "totem-home.jpg", 780)
    save("res-2.png", "totem-done.jpg", 780)
    (MEDIA / "manrope-latin.woff2").write_bytes((fonts / "8760c4774489e4ba-s.p.woff2").read_bytes())
    (MEDIA / "manrope-ext.woff2").write_bytes((fonts / "f9e1dbe9676d9bb6-s.woff2").read_bytes())
