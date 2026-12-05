#!/usr/bin/env python3
"""Monta una viñeta en su cuarto de página A4 y exporta PNG y PDF.

Uso:
    python3 mount_page.py vineta.png salida.png [--sin-guias]

- Página A4 a 300 dpi (2481 × 3508 px), márgenes de 15 mm.
- Una viñeta de cuarto de página mide 105 × 74 mm y va arriba a la izquierda.
- Las guías son dos líneas de puntos muy claras que marcan dónde caerían la
  segunda fila y la segunda columna; se pueden quitar con --sin-guias.
- La viñeta se escala para encajar en 105 × 74 mm sin deformarse: si la
  proporción no es exacta, se recorta un pelo por el lado largo, nunca se estira.
"""
import sys

from PIL import Image, ImageDraw

DPI = 300
MM = DPI / 25.4  # píxeles por milímetro

PAGINA = (round(210 * MM), round(297 * MM))
MARGEN = round(15 * MM)
PANEL = (round(105 * MM), round(74 * MM))


def ajusta(panel, caja):
    """Escala y recorta al centro hasta llenar la caja, sin deformar."""
    bw, bh = caja
    w, h = panel.size
    escala = max(bw / w, bh / h)
    nw, nh = round(w * escala), round(h * escala)
    red = panel.resize((nw, nh), Image.LANCZOS)
    x0 = (nw - bw) // 2
    y0 = (nh - bh) // 2
    return red.crop((x0, y0, x0 + bw, y0 + bh))


def monta(entrada, salida, guias=True):
    panel = Image.open(entrada).convert("RGB")
    pagina = Image.new("RGB", PAGINA, "white")

    caja = PANEL
    pagina.paste(ajusta(panel, caja), (MARGEN, MARGEN))

    if guias:
        d = ImageDraw.Draw(pagina)
        gris = (215, 215, 215)

        def puntos_horizontal(y):
            for x in range(MARGEN, PAGINA[0] - MARGEN, 34):
                d.line([(x, y), (x + 16, y)], fill=gris, width=2)

        def puntos_vertical(x):
            for y in range(MARGEN, PAGINA[1] - MARGEN, 34):
                d.line([(x, y), (x, y + 16)], fill=gris, width=2)

        puntos_horizontal(MARGEN + caja[1])
        puntos_horizontal(MARGEN + 2 * caja[1])
        puntos_vertical(MARGEN + caja[0])

    pagina.save(salida, dpi=(DPI, DPI))
    pdf = salida.rsplit(".", 1)[0] + ".pdf"
    pagina.save(pdf, "PDF", resolution=DPI)
    return salida, pdf


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    print(*monta(sys.argv[1], sys.argv[2], guias="--sin-guias" not in sys.argv))
