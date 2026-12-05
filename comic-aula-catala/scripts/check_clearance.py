#!/usr/bin/env python3
"""Mide la holgura real del texto en una viñeta ya montada.

    python3 check_clearance.py vinyeta_original.png spec.json [comic_panel.py]

Monta los bocadillos dos veces con `comic_panel.py` —con el texto y sin él— y
compara ambas con la viñeta original:

  * contorno del bocadillo = lo que cambia entre la original y la versión sin texto
  * tinta del texto        = lo que cambia entre la versión sin texto y la que lo lleva

Así funciona sobre una viñeta real, donde la tinta del dibujo se confunde con
el contorno del globo si se usan componentes conexas (para eso está
`check_margins.py`, que usa casos sintéticos).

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
    finally:
        os.unlink(spec_path)


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    panel, spec_path = sys.argv[1], sys.argv[2]
    script = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, "comic_panel.py")

    spec = json.load(open(spec_path, encoding="utf-8"))
    con_texto = json.loads(json.dumps(spec))
    sin_texto = json.loads(json.dumps(spec))
    for b in sin_texto["bubbles"]:
        b["text"] = ""

    with tempfile.TemporaryDirectory() as tmp:
        a = os.path.join(tmp, "con.png")
        b = os.path.join(tmp, "sin.png")
        render(script, panel, con_texto, a)
        render(script, panel, sin_texto, b)
        orig = np.array(Image.open(panel).convert("L")).astype(np.int16)
        con = np.array(Image.open(a).convert("L")).astype(np.int16)
        sin = np.array(Image.open(b).convert("L")).astype(np.int16)

    contorno = np.abs(sin - orig) > 40          # globo + cola añadidos
    tinta = np.abs(con - sin) > 40              # texto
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
