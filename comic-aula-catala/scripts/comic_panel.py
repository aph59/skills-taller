#!/usr/bin/env python3
"""Monta bocadillos con texto real sobre una viñeta generada por IA.

Uso:
    python3 comic_panel.py entrada.png salida.png spec.json

spec.json:
{
  "font": "fonts/ComicNeue-Bold.ttf",     // opcional
  "size": 44,                              // opcional
  "bubbles": [
    {"box": [55, 30, 540, 250],
     "tail": [[300, 248], [345, 248], [330, 455]],
     "text": "¡El bosque se desmorona!",
     "shape": "round"}                   // "round" (defecto) o "cloud"
  ]
}

box  = rectángulo del bocadillo en píxeles (x0, y0, x1, y1)
tail = dos puntos en la base de la cola + la punta que señala a quien habla

La fuente se busca en este orden: campo "font" del spec, $COMIC_FONT,
./fonts/ComicNeue-Bold.ttf junto al script, ~/.local/share/fonts y, como
último recurso, DejaVu Sans Bold del sistema.
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

CANDIDATES = [
    "fonts/ComicNeue-Bold.ttf",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "ComicNeue-Bold.ttf"),
    os.path.expanduser("~/.local/share/fonts/ComicNeue-Bold.ttf"),
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def resolve_font(spec):
    if spec.get("font"):
        return spec["font"]
    if os.environ.get("COMIC_FONT"):
        return os.environ["COMIC_FONT"]
    for path in CANDIDATES:
        if os.path.exists(path):
            return os.path.normpath(path)
    raise SystemExit(
        "No encuentro ComicNeue-Bold.ttf. Descárgala con:\n"
        "  mkdir -p fonts && curl -sL -o fonts/ComicNeue-Bold.ttf \\\n"
        "  https://github.com/google/fonts/raw/main/ofl/comicneue/ComicNeue-Bold.ttf\n"
        "o indica la ruta en el campo 'font' del spec."
    )


def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for word in text.split():
        candidate = (cur + " " + word).strip()
        if draw.textlength(candidate, font=font) <= maxw:
            cur = candidate
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def bubble(img, box, text, font, tail, pad=28, stroke=7,
           fill="white", ink="#151515", shape="round"):
    """Dibuja un bocadillo con su cola como una sola forma (contorno continuo)."""
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    inset = 0

    if shape == "cloud":
        # Núcleo sólido + bultos en el borde. Con los bultos solos, la forma no
        # cierra y el contorno se cuela entre los círculos.
        r = min(rx, ry) * 0.30
        md.ellipse((cx - rx * 0.95, cy - ry * 0.95,
                    cx + rx * 0.95, cy + ry * 0.95), fill=255)
        for i in range(12):
            angle = 2 * math.pi * i / 12
            px = cx + rx * math.cos(angle) * 0.95
            py = cy + ry * math.sin(angle) * 0.95
            md.ellipse((px - r, py - r, px + r, py + r), fill=255)
        inset = int(r)
    else:
        md.rounded_rectangle(box, radius=(y1 - y0) // 2, fill=255)

    # La base de la cola se hunde hacia el centro: si queda justo en el borde
    # curvo, asoma una arista que el contorno marca como una raya.
    k = 0.18
    b1, b2, tip = tail
    base = [(b1[0] + (cx - b1[0]) * k, b1[1] + (cy - b1[1]) * k),
            (b2[0] + (cx - b2[0]) * k, b2[1] + (cy - b2[1]) * k)]
    md.polygon([tuple(base[0]), tuple(base[1]), tuple(tip)], fill=255)
    outer = mask.filter(ImageFilter.MaxFilter(stroke * 2 + 1))
    img.paste(Image.new("RGB", img.size, ink), (0, 0), outer)
    img.paste(Image.new("RGB", img.size, fill), (0, 0), mask)

    if not text.strip():
        return

    d = ImageDraw.Draw(img)
    lines = wrap(d, text, font, (x1 - x0) - 2 * pad - 2 * inset)
    asc, desc = font.getmetrics()
    line_h = asc + desc + 4
    y = y0 + ((y1 - y0) - line_h * len(lines)) // 2
    for line in lines:
        w = d.textlength(line, font=font)
        d.text((x0 + ((x1 - x0) - w) / 2, y), line, font=font, fill=ink)
        y += line_h


def main():
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    src, dst, spec_path = sys.argv[1:4]
    with open(spec_path, encoding="utf-8") as f:
        spec = json.load(f)

    img = Image.open(src).convert("RGB")
    font = ImageFont.truetype(resolve_font(spec), spec.get("size", 44))

    for b in spec["bubbles"]:
        bubble(img, b["box"], b.get("text", ""), font, b["tail"],
               shape=b.get("shape", "round"))

    img.save(dst)
    print("escrito:", dst)


if __name__ == "__main__":
    main()
