"""Erzeugt das Logo „Gemeinsam statt einsam“ als SVG (Schrift in Pfade umgewandelt).

Aufruf: fontvenv/bin/python -I gen.py <fonts-ordner> <ausgabe-ordner>
"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

GREEN = '#1A332F'
BLUSH = '#D27D77'
CREAM = '#F5F3E6'


def load(name, wght):
    font = TTFont(FONTS / name)
    return instantiateVariableFont(font, {'wght': wght})


LORA = load('lora.woff2', 500)
LORA_IT = load('lora-italic.woff2', 500)
NUNITO = load('nunito-sans.woff2', 700)


def text_path(font, text, size, x, y, tracking=0.0):
    """SVG-Pfad für text; x,y = linke Grundlinie. Gibt (d, breite) zurück."""
    upm = font['head'].unitsPerEm
    scale = size / upm
    cmap = font.getBestCmap()
    glyphs = font.getGlyphSet()
    hmtx = font['hmtx']
    pen = SVGPathPen(glyphs)
    cursor = 0.0
    for ch in text:
        gname = cmap.get(ord(ch))
        if gname is None:
            raise SystemExit(f'Zeichen fehlt in Schrift: {ch!r}')
        tpen = TransformPen(pen, (scale, 0, 0, -scale, x + cursor, y))
        glyphs[gname].draw(tpen)
        cursor += hmtx[gname][0] * scale + tracking * size
    width = cursor - tracking * size
    return pen.getCommands(), width


def text_width(font, text, size, tracking=0.0):
    return text_path(font, text, size, 0, 0, tracking)[1]


def mark(x, y, s, light=False):
    """Bildmarke: zwei Erwachsene bilden ein Herz, in der Mitte ein Kind. Box 100x100 bei (x,y), Faktor s."""
    left, right = (CREAM, CREAM) if light else (BLUSH, GREEN)
    child = BLUSH if light else CREAM
    return f'''<g transform="translate({x} {y}) scale({s})">
  <g fill="{left}">
    <circle cx="29.4" cy="14" r="8.5"/>
    <path d="M50 90 C 33 78 9.4 63 9.4 44 C 9.4 32 18.4 25.5 28.9 25.5 C 38.4 25.5 44.6 30.3 48.4 35.6 L 48.4 55 L 50 55 Z"/>
  </g>
  <g fill="{right}">
    <circle cx="70.6" cy="14" r="8.5"/>
    <path d="M50 90 C 67 78 90.6 63 90.6 44 C 90.6 32 81.6 25.5 71.1 25.5 C 61.6 25.5 55.4 30.3 51.6 35.6 L 51.6 55 L 50 55 Z"/>
  </g>
  <g fill="{child}">
    <circle cx="50" cy="53" r="6"/>
    <path d="M39 77 A 11 11 0 0 1 61 77 Z"/>
  </g>
</g>'''


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" '
            f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}">\n'
            f'<title>{title}</title>\n{body}\n</svg>\n')


TITLE = 'Gemeinsam statt einsam'
TAG = 'MAINHATTAN MAMAS E.V.'


def wordmark(x, y, size, align, light=False):
    """Zwei Zeilen + Absender. y = Oberkante. Gibt (svg, breite, höhe) zurück."""
    c1 = CREAM if light else GREEN
    c2 = CREAM if light else BLUSH
    c3 = CREAM if light else GREEN
    l1, l2 = 'Gemeinsam', 'statt einsam'
    tsize, ttrack = size * 0.26, 0.16
    w1 = text_width(LORA, l1, size)
    w2 = text_width(LORA_IT, l2, size)
    w3 = text_width(NUNITO, TAG, tsize, ttrack)
    width = max(w1, w2, w3)
    base1 = y + size * 0.78
    base2 = base1 + size * 1.02
    base3 = base2 + size * 0.62
    def xo(w):
        return x + (width - w) / 2 if align == 'center' else x
    d1, _ = text_path(LORA, l1, size, xo(w1), base1)
    d2, _ = text_path(LORA_IT, l2, size, xo(w2), base2)
    d3, _ = text_path(NUNITO, TAG, tsize, xo(w3), base3, ttrack)
    body = (f'<path fill="{c1}" d="{d1}"/>\n<path fill="{c2}" d="{d2}"/>\n'
            f'<path fill="{c3}" fill-opacity="{1 if light else 0.75}" d="{d3}"/>')
    return body, width, base3 - y + tsize * 0.1


def write(name, content):
    (OUT / name).write_text(content)
    print('geschrieben', name)


for light in (False, True):
    suffix = '-hell' if light else ''
    # Nur Bildmarke
    write(f'gemeinsam-statt-einsam-zeichen{suffix}.svg',
          svg(100, 100, mark(0, 0, 1, light), TITLE))

    # Gestapelt: Zeichen oben, Schrift darunter (für Flyer-Titel, Social Media)
    pad = 24
    size = 64
    wm, ww, wh = wordmark(0, 0, size, 'center', light)
    W = ww + 2 * pad
    msize = 150
    mx = (W - msize) / 2
    ty = pad + msize + 18
    wm, ww, wh = wordmark(pad, ty, size, 'center', light)
    H = ty + wh + pad
    write(f'gemeinsam-statt-einsam-gestapelt{suffix}.svg',
          svg(W, H, mark(mx, pad, msize / 100, light) + '\n' + wm, TITLE))

    # Quer: Zeichen links, Schrift rechts (für Website, Briefkopf, Flyer-Fuß)
    pad = 12
    msize = 132
    size = 46
    _, ww, wh = wordmark(0, 0, size, 'left', light)
    tx = pad + msize + 22
    ty = pad + (msize - wh) / 2
    wm, ww, wh = wordmark(tx, ty, size, 'left', light)
    W = tx + ww + pad
    H = msize + 2 * pad
    write(f'gemeinsam-statt-einsam-quer{suffix}.svg',
          svg(W, H, mark(pad, pad, msize / 100, light) + '\n' + wm, TITLE))
