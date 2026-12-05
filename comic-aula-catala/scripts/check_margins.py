#!/usr/bin/env python3
"""Mide el hueco real entre el texto y el contorno de cada bocadillo.

    python3 check_margins.py [comic_panel.py]

Genera los casos de referencia, monta los bocadillos con el script indicado
(por defecto el de esta misma carpeta) y mide la distancia mínima, en píxeles,
entre la tinta de cada letra y el trazo del contorno.

Método: se binariza la imagen, se separan las componentes conexas y la mayor
(el contorno del bocadillo) se toma como referencia; las demás son letras.
La distancia es la euclídea al píxel de contorno más cercano.

Necesita: pillow, numpy, scipy.
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt, label

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get(
    "COMIC_FONT", os.path.join(HERE, "..", "fonts", "ComicNeue-Bold.ttf"))
if not os.path.exists(FONT):
    FONT = None  # deja que comic_panel.py resuelva la suya
TEXTO = "Hola! Sóc la Líria: l'àvia llegeix «El Tastaolletes» amb una pinya."

CASOS = [
    # nombre, caja, texto, forma, cuerpo máximo
    ("redondo 485x220", [60, 60, 545, 280], TEXTO, "round", 44),
    ("redondo 505x275", [60, 60, 565, 335], TEXTO, "round", 44),
    ("redondo 585x315", [60, 60, 645, 375], TEXTO, "round", 44),
    ("nube 485x220", [760, 60, 1245, 280], "Pensa-ho bé!", "cloud", 44),
    ("nube 350x170", [760, 60, 1110, 230], "Pensa-ho bé!", "cloud", 44),
]


def margen(img_path):
    gray = np.array(Image.open(img_path).convert("L")).astype(np.int16)
    tinta = gray < 90
    etiquetas, n = label(tinta)
    if n < 2:
        return None
    tamanos = np.bincount(etiquetas.ravel())
    tamanos[0] = 0
    contorno = etiquetas == int(np.argmax(tamanos))
    letras = tinta & ~contorno
    if not letras.any():
        return None
    dist = distance_transform_edt(~contorno)
    return float(dist[letras].min())


def main():
    script = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "comic_panel.py")
    print(f"script: {script}")
    print(f"fuente: {FONT or 'la que resuelva comic_panel.py'}\n")
    print(f"{'caso':20s} {'caja':10s} {'máx.':>7s} {'margen mín.':>12s}")
    with tempfile.TemporaryDirectory() as tmp:
        base = os.path.join(tmp, "base.png")
        Image.new("RGB", (1500, 900), (235, 215, 180)).save(base)
        for nombre, caja, texto, forma, cuerpo in CASOS:
            tail = [[caja[0] + 200, caja[3] - 2], [caja[0] + 250, caja[3] - 2],
                    [caja[0] + 225, caja[3] + 150]]
            spec = {"size": cuerpo,
                    "bubbles": [{"box": caja, "tail": tail,
                                 "text": texto, "shape": forma}]}
            spec_path = os.path.join(tmp, "spec.json")
            out = os.path.join(tmp, "out.png")
            if FONT:
                spec["font"] = FONT
            with open(spec_path, "w", encoding="utf-8") as f:
                json.dump(spec, f, ensure_ascii=False)
            r = subprocess.run([sys.executable, script, base, out, spec_path],
                               capture_output=True, text=True)
            if r.returncode != 0:
                print(f"{nombre:20s} ERROR: {r.stderr.strip()[:80]}")
                continue
            m = margen(out)
            ancho = f"{caja[2]-caja[0]}x{caja[3]-caja[1]}"
            print(f"{nombre:20s} {ancho:10s} {cuerpo:7d} {m:11.1f} px" if m is not None
                  else f"{nombre:20s} {ancho:10s} {cuerpo:7d}  sin letras")


if __name__ == "__main__":
    main()
