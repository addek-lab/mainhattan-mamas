"""Logo-Entwürfe „Gemeinsam statt einsam“ (Schrift in Pfade umgewandelt).

Farblogik: Die zwei großen Figuren tragen die Farbe von „Gemeinsam“ (Grün),
die kleine Figur in der Mitte die Farbe von „einsam“ (Rosé).

Aufruf: python -I entwuerfe_erzeugen.py <fonts-ordner> <ausgabe-ordner>   (braucht fonttools[woff])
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
    return instantiateVariableFont(TTFont(FONTS / name), {'wght': wght})


LORA = load('lora.woff2', 500)
LORA_IT = load('lora-italic.woff2', 500)
NUNITO = load('nunito-sans.woff2', 700)


def text_path(font, text, size, x, y, tracking=0.0):
    scale = size / font['head'].unitsPerEm
    cmap, glyphs, hmtx = font.getBestCmap(), font.getGlyphSet(), font['hmtx']
    pen = SVGPathPen(glyphs)
    cursor = 0.0
    for ch in text:
        g = cmap[ord(ch)]
        glyphs[g].draw(TransformPen(pen, (scale, 0, 0, -scale, x + cursor, y)))
        cursor += hmtx[g][0] * scale + tracking * size
    return pen.getCommands(), cursor - tracking * size


def width(font, text, size, tracking=0.0):
    return text_path(font, text, size, 0, 0, tracking)[1]


# ── Bildmarken, jeweils in einer 100×100-Box. big = Farbe der zwei Großen, small = Farbe der Kleinen ──

def mark_herz(big, small, hole):
    """A – Herz: zwei Erwachsene bilden ein Herz, das Kind ist darin geborgen."""
    return f'''<g fill="{big}">
    <circle cx="29.4" cy="14" r="8.5"/>
    <path d="M50 90 C 33 78 9.4 63 9.4 44 C 9.4 32 18.4 25.5 28.9 25.5 C 38.4 25.5 44.6 30.3 48.4 35.6 L 48.4 55 L 50 55 Z"/>
    <circle cx="70.6" cy="14" r="8.5"/>
    <path d="M50 90 C 67 78 90.6 63 90.6 44 C 90.6 32 81.6 25.5 71.1 25.5 C 61.6 25.5 55.4 30.3 51.6 35.6 L 51.6 55 L 50 55 Z"/>
  </g>
  <g fill="{small}"><circle cx="50" cy="53" r="6"/><path d="M39 77 A 11 11 0 0 1 61 77 Z"/></g>'''


def mark_umarmung(big, small, hole):
    """B – Umarmung: zwei große Figuren legen sich wie Arme um die kleine Figur."""
    return f'''<g fill="{big}">
    <circle cx="24" cy="18" r="9"/>
    <path d="M24 31 C 10 31 4 44 4 58 C 4 76 16 89 33 94 C 21 84 16 72 16 60 C 16 48 22 40 31 36 C 29 33 27 31 24 31 Z"/>
    <circle cx="76" cy="18" r="9"/>
    <path d="M76 31 C 90 31 96 44 96 58 C 96 76 84 89 67 94 C 79 84 84 72 84 60 C 84 48 78 40 69 36 C 71 33 73 31 76 31 Z"/>
  </g>
  <g fill="{small}"><circle cx="50" cy="50" r="8"/><path d="M35 84 C 35 69 41 62 50 62 C 59 62 65 69 65 84 Z"/></g>'''


def mark_halt(big, small, hole):
    """C – Halt: zwei große Figuren reichen sich unter der kleinen die Hände wie eine Schale."""
    return f'''<g fill="{big}">
    <circle cx="17" cy="17" r="9"/>
    <path d="M6 94 L 6 42 C 6 34 11 30 17 30 C 23 30 28 34 28 42 L 28 94 Z"/>
    <circle cx="83" cy="17" r="9"/>
    <path d="M72 94 L 72 42 C 72 34 77 30 83 30 C 89 30 94 34 94 42 L 94 94 Z"/>
    <path d="M28 52 C 28 74 37 86 50 86 C 63 86 72 74 72 52 L 72 62 C 72 80 62 93 50 93 C 38 93 28 80 28 62 Z"/>
  </g>
  <g fill="{small}"><circle cx="50" cy="44" r="7.5"/><path d="M38 76 C 38 63 43 56 50 56 C 57 56 62 63 62 76 Z"/></g>'''


def mark_geborgen(big, small, hole):
    """D – Geborgen: zwei große Blätter wölben sich schützend um den kleinen Kreis."""
    return f'''<g fill="{big}">
    <path d="M47 92 C 20 88 5 64 7 26 C 30 32 45 54 47 92 Z"/>
    <path d="M53 92 C 80 88 95 64 93 26 C 70 32 55 54 53 92 Z"/>
  </g>
  <circle cx="50" cy="40" r="10" fill="{small}"/>'''


MARKS = {
    'a-herz': ('A · Herz', mark_herz),
    'b-umarmung': ('B · Umarmung', mark_umarmung),
    'c-halt': ('C · Halt', mark_halt),
    'd-geborgen': ('D · Geborgen', mark_geborgen),
}


def mark(fn, x, y, s, light):
    big, small, hole = (CREAM, BLUSH, GREEN) if light else (GREEN, BLUSH, '#FFFFFF')
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">{fn(big, small, hole)}</g>'


def wordmark(x, y, size, align, light):
    """„Gemeinsam“ (Grün) / „statt“ (Grün) „einsam“ (Rosé) / Absender. y = Oberkante."""
    green = CREAM if light else GREEN
    tsize, ttrack = size * 0.26, 0.16
    tag = 'MAINHATTAN MAMAS E.V.'
    w1 = width(LORA, 'Gemeinsam', size)
    ws = width(LORA_IT, 'statt ', size)
    w2 = ws + width(LORA_IT, 'einsam', size)
    w3 = width(NUNITO, tag, tsize, ttrack)
    full = max(w1, w2, w3)
    b1 = y + size * 0.78
    b2 = b1 + size * 1.02
    b3 = b2 + size * 0.62
    xo = (lambda w: x + (full - w) / 2) if align == 'center' else (lambda w: x)
    d1, _ = text_path(LORA, 'Gemeinsam', size, xo(w1), b1)
    ds, _ = text_path(LORA_IT, 'statt ', size, xo(w2), b2)
    de, _ = text_path(LORA_IT, 'einsam', size, xo(w2) + ws, b2)
    d3, _ = text_path(NUNITO, tag, tsize, xo(w3), b3, ttrack)
    body = (f'<path fill="{green}" d="{d1}"/>\n<path fill="{green}" d="{ds}"/>\n'
            f'<path fill="{BLUSH}" d="{de}"/>\n'
            f'<path fill="{green}" fill-opacity="{1 if light else 0.75}" d="{d3}"/>')
    return body, full, b3 - y + tsize * 0.1


def svg(w, h, body):
    t = 'Gemeinsam statt einsam'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.0f}" '
            f'height="{h:.0f}" role="img" aria-label="{t}">\n<title>{t}</title>\n{body}\n</svg>\n')


for key, (label, fn) in MARKS.items():
    for light in (False, True):
        sfx = '-hell' if light else ''
        # gestapelt
        pad, size, msize = 24, 64, 150
        _, ww, _ = wordmark(0, 0, size, 'center', light)
        W = ww + 2 * pad
        ty = pad + msize + 18
        wm, ww, wh = wordmark(pad, ty, size, 'center', light)
        (OUT / f'{key}-gestapelt{sfx}.svg').write_text(
            svg(W, ty + wh + pad, mark(fn, (W - msize) / 2, pad, msize / 100, light) + '\n' + wm))
        # quer
        pad, msize, size = 12, 132, 46
        _, ww, wh = wordmark(0, 0, size, 'left', light)
        tx = pad + msize + 22
        wm, ww, wh = wordmark(tx, pad + (msize - wh) / 2, size, 'left', light)
        (OUT / f'{key}-quer{sfx}.svg').write_text(
            svg(tx + ww + pad, msize + 2 * pad, mark(fn, pad, pad, msize / 100, light) + '\n' + wm))
        # nur Zeichen
        (OUT / f'{key}-zeichen{sfx}.svg').write_text(svg(100, 100, mark(fn, 0, 0, 1, light)))
    print('geschrieben', label)
