#!/usr/bin/env python3
"""Mide la holgura real del texto en una viñeta ya montada.

    python3 check_clearance.py vinyeta.png spec.json [comic_panel.py]

Monta los bocadillos con `comic_panel.py` tres veces:

  * sobre la viñeta, con el texto   → tinta de la letra
  * sobre la viñeta, sin el texto   → referencia para aislar esa tinta
  * sobre un lienzo plano, sin texto → solo el trazo del globo y la cola

El contorno **no** se deduce comparando con la viñeta: el relleno blanco y el
fondo real lo contaminan (un cielo claro da un número y un bosque oscuro otro, y
si la lámina ya trae bocadillos, el fantasma del viejo se cuela como contorno).
Sacándolo de un lienzo plano, el resultado no depende del dibujo y coincide con
`check_margins.py` dentro del píxel.

El mínimo debería superar ~0,8 × pad (pad por defecto: 28 px). Si no, la caja
es pequeña para ese texto.

Necesita: pillow, numpy, scipy.
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt

HERE = os.path.dirname(os.path.abspath(__file__))


def render(script, base, spec, out):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False,
                                     encoding="utf-8") as f:
        json.dump(spec, f, ensure_ascii=False)
        spec_path = f.name
    try:
        r = subprocess.run([sys.executable, script, base, out, spec_path],
                           capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit(r.stderr.strip() or "fallo al montar")
        if r.stderr.strip():
            print(r.stderr.strip(), file=sys.stderr)
    finally:
        os.unlink(spec_path)


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    panel, spec_path = sys.argv[1], sys.argv[2]
    script = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, "comic_panel.py")

    spec = json.load(open(spec_path, encoding="utf-8"))
    # Fijar la fuente del paquete: si se ejecuta desde otra carpeta, la ruta
    # relativa del spec no existe y caería a DejaVu sin avisar, dando otras cifras.
    propia = os.path.normpath(os.path.join(HERE, "..", "fonts", "ComicNeue-Bold.ttf"))
    dada = spec.get("font")
    if os.path.exists(propia):
        if not dada:
            spec["font"] = propia
        else:
            en_skill = os.path.normpath(os.path.join(HERE, "..", dada))
            if not (os.path.exists(dada) or os.path.exists(en_skill)):
                spec["font"] = propia
    con_texto = json.loads(json.dumps(spec))
    sin_texto = json.loads(json.dumps(spec))
    for b in sin_texto["bubbles"]:
        b["text"] = ""

    with tempfile.TemporaryDirectory() as tmp:
        a = os.path.join(tmp, "con.png")
        b = os.path.join(tmp, "sin.png")
        plano = os.path.join(tmp, "plano.png")
        vacio = os.path.join(tmp, "vacio.png")
        render(script, panel, con_texto, a)
        render(script, panel, sin_texto, b)
        Image.new("RGB", Image.open(panel).size, (128, 128, 128)).save(plano)
        render(script, plano, sin_texto, vacio)

        con = np.array(Image.open(a).convert("L")).astype(np.int16)
        sin = np.array(Image.open(b).convert("L")).astype(np.int16)
        vac = np.array(Image.open(vacio).convert("L")).astype(np.int16)

    contorno = vac < 90                             # solo el trazo del globo y la cola
    tinta = (con < 90) & (np.abs(con - sin) > 40)   # solo la letra
    if not tinta.any():
        print("no hay texto que medir")
        return
    dist = distance_transform_edt(~contorno)
    pad = spec.get("pad", 28)
    print(f"viñeta: {panel}")
    print(f"px de letra: {int(tinta.sum())} | mínimo global: {dist[tinta].min():.1f} px "
          f"| recomendado ≥ {0.8 * pad:.0f} px\n")
    for i, b in enumerate(spec["bubbles"]):
        x0, y0, x1, y1 = b["box"]
        m = np.zeros_like(tinta)
        m[y0:y1, x0:x1] = tinta[y0:y1, x0:x1]
        if not m.any():
            print(f"  globo {i+1}: sin texto")
            continue
        d = dist[m]
        print(f"  globo {i+1} ({x1-x0}×{y1-y0}): mínimo {d.min():.1f} px · "
              f"mediana {np.median(d):.1f} px")


if __name__ == "__main__":
    main()
