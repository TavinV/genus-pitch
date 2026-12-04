# -*- coding: utf-8 -*-
"""Prepara fotos do time, logo do cliente e a foto da prova de vida com os pontos faciais.

    py -3 src/photos.py <pasta com os originais>

Os 106 pontos vêm do modelo 2d106det (InsightFace, buffalo_l) rodando sobre a própria foto.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from insightface.app import FaceAnalysis
from PIL import Image, ImageFilter

src = Path(sys.argv[1])
media = Path(__file__).resolve().parent / "media"


def person(file, box, name):
    im = Image.open(src / file).convert("RGBA")
    bg = Image.new("RGBA", im.size, (232, 238, 245, 255))
    bg.alpha_composite(im)
    bg.convert("RGB").crop(box).resize((560, 560), Image.LANCZOS).save(media / f"{name}.jpg", quality=90)


person("WhatsApp Image 2026-11-26 at 14.06.40.jpeg", (80, 150, 720, 790), "time-otavio")
person("1772311585240.png", (98, 20, 738, 660), "time-lucas")
person("1766256737857.png", (80, 50, 720, 690), "time-igor")
Image.open(src / "montengel.png").convert("RGBA").save(media / "montengel.png")

# prova de vida: recorte na proporção da tela do celular (394 x 854)
photo = Image.open(src / "360_F_481820238_RvrEw7dWyqvoRFkLmUmj5CYE683yjmlE.jpg").convert("RGB")
big = photo.resize((photo.width * 4, photo.height * 4), Image.LANCZOS)
app = FaceAnalysis(name="buffalo_l", allowed_modules=["detection", "landmark_2d_106"], providers=["CPUExecutionProvider"])
app.prepare(ctx_id=-1, det_size=(640, 640))
face = max(app.get(cv2.cvtColor(np.array(big), cv2.COLOR_RGB2BGR)), key=lambda f: f.bbox[2] - f.bbox[0])
x1, y1, x2, y2 = face.bbox
ch = min(big.height, 312 * 4)
cw = ch * 394 / 854
left = (x1 + x2) / 2 - cw / 2
top = max(0, min(big.height - ch, (y1 + y2) / 2 - ch * 0.40))
crop = big.crop((round(left), round(top), round(left + cw), round(top + ch))).resize((788, 1708), Image.LANCZOS)
crop.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70)).save(media / "rosto.jpg", quality=90)
k = 394 / cw
pts = [[round(float((x - left) * k), 1), round(float((y - top) * k), 1)] for x, y in face.landmark_2d_106]
box = [round(float(v), 1) for v in ((x1 - left) * k, (y1 - top) * k, (x2 - left) * k, (y2 - top) * k)]
sd = cv2.Subdiv2D((-500, -500, 2000, 2500))
for p in pts:
    sd.insert((float(p[0]), float(p[1])))
near = lambda x, y: min(range(len(pts)), key=lambda i: (pts[i][0] - x) ** 2 + (pts[i][1] - y) ** 2)
edges = set()
for t in sd.getTriangleList():
    c = [(t[0], t[1]), (t[2], t[3]), (t[4], t[5])]
    if all(box[0] - 25 < x < box[2] + 25 and box[1] - 25 < y < box[3] + 25 for x, y in c):
        i = [near(x, y) for x, y in c]
        edges |= {tuple(sorted(e)) for e in [(i[0], i[1]), (i[1], i[2]), (i[2], i[0])]}
(media / "rosto.json").write_text(json.dumps({"pts": pts, "box": box, "edges": sorted(edges)}))
print("rosto", box, len(pts))
