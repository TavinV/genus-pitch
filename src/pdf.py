# -*- coding: utf-8 -*-
"""Monta o PDF de reserva a partir das capturas do render.cjs:  py -3 src/pdf.py <pasta das capturas>
Uma página por clique, só o roteiro principal (os slides de apoio vão num PDF separado)."""
import json
import sys
from io import BytesIO
from pathlib import Path

from PIL import Image

frames = Path(sys.argv[1])
out = Path(__file__).resolve().parent.parent
meta = json.loads((frames / "meta.json").read_text())


def save(keys, name):
    pages = []
    for i, s in keys:
        buf = BytesIO()
        Image.open(frames / f"{i:02d}-{s:02d}.png").convert("RGB").save(buf, "JPEG", quality=86)
        pages.append(Image.open(buf))
    pages[0].save(out / name, save_all=True, append_images=pages[1:], resolution=144)
    print(name, len(pages), "páginas", round((out / name).stat().st_size / 1e6, 1), "MB")


main = meta["main"]
save([(i, s) for i in range(main) for s in range(meta["steps"][i] + 1)], "Genus-Pitch-passo-a-passo.pdf")
save([(i, 0) for i in range(main, len(meta["steps"]))], "Genus-Pitch-perguntas-da-banca.pdf")
