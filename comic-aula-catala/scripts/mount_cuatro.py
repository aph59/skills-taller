#!/usr/bin/env python3
"""Monta cuatro viñetas en una página A4 (2 × 2) y exporta PNG y PDF.

Uso:
    python3 mount_cuatro.py v1.png v2.png v3.png v4.png salida.png

- A4 a 300 dpi, márgenes de 15 mm.
- Rejilla de 2 columnas × 2 filas, hueco de 6 mm: viñetas de 87 × 61 mm.
- La viñeta se escala y se recorta al centro para llenar su celda; nunca se
  estira.
- Debajo quedan marcadas con puntos las dos filas de cuartos que aún no se usan,
  para seguir la página cuando haya más escenas.
"""
import sys

from PIL import Image, ImageDraw

DPI = 300
MM = DPI / 25.4

PAGINA = (round(210 * MM), round(297 * MM))
MARGEN = round(15 * MM)
HUECO = round(6 * MM)
CELDA = (round(87 * MM), round(61 * MM))


def ajusta(panel, caja):
    bw, bh = caja
    w, h = panel.size
    escala = max(bw / w, bh / h)
    red = panel.resize((round(w * escala), round(h * escala)), Image.LANCZOS)
    nw, nh = red.size
    return red.crop(((nw - bw) // 2, (nh - bh) // 2,
                     (nw - bw) // 2 + bw, (nh - bh) // 2 + bh))


def monta(paneles, salida):
    pagina = Image.new("RGB", PAGINA, "white")
    cw, ch = CELDA
    for i, ruta in enumerate(paneles[:4]):
        col, fila = i % 2, i // 2
        x = MARGEN + col * (cw + HUECO)
        y = MARGEN + fila * (ch + HUECO)
        pagina.paste(ajusta(Image.open(ruta).convert("RGB"), CELDA), (x, y))

    d = ImageDraw.Draw(pagina)
    gris = (215, 215, 215)
    ancho, alto = PAGINA

    def puntos_h(y):
        for x in range(MARGEN, ancho - MARGEN, 34):
            d.line([(x, y), (x + 16, y)], fill=gris, width=2)

    def puntos_v(x):
        for y in range(MARGEN, alto - MARGEN, 34):
            d.line([(x, y), (x, y + 16)], fill=gris, width=2)

    # Guías de los cuartos que faltan (dos filas más y la columna derecha).
    for fila in range(2, 4):
        puntos_h(MARGEN + fila * (ch + HUECO) - HUECO // 2)
    puntos_v(MARGEN + cw + HUECO // 2)

    pagina.save(salida, dpi=(DPI, DPI))
    pdf = salida.rsplit(".", 1)[0] + ".pdf"
    pagina.save(pdf, "PDF", resolution=DPI)
    return salida, pdf


if __name__ == "__main__":
    if len(sys.argv) != 6:
        raise SystemExit(__doc__)
    print(*monta(sys.argv[1:5], sys.argv[5]))
