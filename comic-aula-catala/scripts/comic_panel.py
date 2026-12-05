#!/usr/bin/env python3
"""Monta bocadillos con texto real sobre una viñeta generada por IA.

Uso:
    python3 comic_panel.py entrada.png salida.png spec.json

spec.json:
{
  "font": "fonts/ComicNeue-Bold.ttf",     // opcional
  "size": 44,                              // opcional (cuerpo máximo; baja solo si no cabe)
  "bubbles": [
    {"box": [55, 30, 540, 250],
     "tail": [[300, 248], [345, 248], [330, 455]],
     "text": "¡El bosque se desmorona!",
     "shape": "round"}                   // "round" (defecto) o "cloud"
  ]
}

box  = rectángulo del bocadillo en píxeles (x0, y0, x1, y1)
tail = dos puntos en la base de la cola + la punta que señala a quien habla

El texto se ajusta solo: baja el cuerpo hasta que el bloque cabe con el relleno
pedido y, en los bocadillos redondos, descuenta la curva de los extremos
(la primera y la última línea disponen de menos ancho).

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

MIN_SIZE = 14


def resolve_font(spec):
    given = spec.get("font") or os.environ.get("COMIC_FONT")
    if given:
        if os.path.exists(given):
            return given
        # ruta relativa a la carpeta de la skill (p. ej. "fonts/ComicNeue-Bold.ttf")
        alt = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", given))
        if os.path.exists(alt):
            return alt
        print(f"Aviso: no encuentro '{given}'; se usa la fuente por defecto.", file=sys.stderr)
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
    """Ajuste por palabras a un ancho fijo."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        cand = (cur + " " + word).strip()
        if not cur or draw.textlength(cand, font=font) <= maxw:
            cur = cand
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def layout(area, text, font_path, size, box, pad):
    """Cuerpo mayor cuyo bloque de texto deja al menos `pad` px hasta el borde.

    `area` es la máscara del bocadillo ya erosionada en `pad` píxeles: si el
    bloque cabe dentro de ella, respeta el margen en cualquier forma (redonda,
    nube), no solo en un rectángulo. Devuelve (font, líneas, alto_de_línea).
    """
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    scratch = ImageDraw.Draw(Image.new("L", (8, 8)))

    def fits(font, lines, line_h):
        total = line_h * len(lines)
        if total > h:
            return False
        top = cy - total / 2
        for k, line in enumerate(lines):
            lw = scratch.textlength(line, font=font)
            if lw > w:
                return False
            y_top = round(top + k * line_h)
            y_bot = round(top + (k + 1) * line_h)
            bx0, bx1 = round(cx - lw / 2), round(cx + lw / 2)
            if bx0 < 0 or y_top < 0 or bx1 > area.width or y_bot > area.height:
                return False
            # cada línea se comprueba a su propia altura: la forma puede ser
            # más estrecha arriba y abajo, y no por eso hay que encoger todo
            if area.crop((bx0, y_top, bx1, y_bot)).getextrema()[0] != 255:
                return False
        return True

    for s in range(int(size), MIN_SIZE - 1, -1):
        font = ImageFont.truetype(font_path, s)
        asc, desc = font.getmetrics()
        line_h = asc + desc + 4
        # 92 % del ancho interior: las líneas extremas no llegan nunca al casquete
        lines = wrap(scratch, text, font, (w - 2 * pad) * 0.92)
        if fits(font, lines, line_h):
            return font, lines, line_h

    font = ImageFont.truetype(font_path, MIN_SIZE)
    asc, desc = font.getmetrics()
    return font, wrap(scratch, text, font, (w - 2 * pad) * 0.92), asc + desc + 4


def bubble(img, box, text, font_path, size, tail, pad=28, stroke=7,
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
    # Área útil: la forma encogida `pad` px, para que el texto nunca se arrime.
    try:
        area = mask.filter(ImageFilter.MinFilter(2 * pad + 1))
    except ValueError:  # radio mayor del que admite el filtro
        area = mask
    font, lines, line_h = layout(area, text, font_path, size, box, pad)
    total = line_h * len(lines)
    y = y0 + ((y1 - y0) - total) / 2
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
    font_path = resolve_font(spec)
    size = spec.get("size", 44)

    for b in spec["bubbles"]:
        bubble(img, b["box"], b.get("text", ""), font_path, size, b["tail"],
               shape=b.get("shape", "round"))

    img.save(dst)
    print("escrito:", dst)


if __name__ == "__main__":
    main()
