# Logo de Indonesia 2027: amanecer sobre un volcán humeante (el Bromo) y el mar de Bali.
# Se dibuja a 1024 px y se reduce con antialias. Genera los PNG de la app y un SVG para el favicon.
import os
from PIL import Image, ImageDraw, ImageFilter

S = 1024
CIELO_A, CIELO_B = (19, 78, 74), (244, 162, 97)      # verde azulado profundo a naranja de amanecer
SOL = (255, 226, 168)
MONTE_LEJOS, MONTE = (64, 104, 99), (24, 52, 54)
MAR, ESPUMA = (13, 148, 136), (204, 251, 241)

def lienzo():
    im = Image.new('RGB', (S, S))
    d = ImageDraw.Draw(im)
    for y in range(S):  # degradado del cielo hasta el horizonte (72 %)
        t = min(1, y / (S * 0.72)) ** 1.15
        d.line([(0, y), (S, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(CIELO_A, CIELO_B)))
    # resplandor y sol a la derecha, libre del humo
    glow = Image.new('L', (S, S), 0); ImageDraw.Draw(glow).ellipse([560, 170, 960, 570], fill=170)
    glow = glow.filter(ImageFilter.GaussianBlur(60))
    im.paste(Image.new('RGB', (S, S), (255, 214, 150)), (0, 0), glow)
    d = ImageDraw.Draw(im)
    d.ellipse([655, 265, 865, 475], fill=SOL)
    # monte lejano a la derecha y volcán principal con dos caras (luz y sombra) y cráter plano
    d.polygon([(560, 745), (790, 540), (880, 520), (1024, 610), (1024, 745)], fill=MONTE_LEJOS)
    d.polygon([(70, 745), (390, 400), (512, 400), (512, 745)], fill=(46, 84, 84))
    d.polygon([(512, 400), (634, 400), (954, 745), (512, 745)], fill=MONTE)
    for x0, x1 in [(300, 430), (230, 400), (720, 600)]:   # surcos de lava en la ladera
        d.line([(x1, 470), (x0, 745)], fill=(36, 68, 68), width=14)
    d.polygon([(398, 400), (450, 424), (512, 412), (574, 426), (626, 400)], fill=(15, 36, 38))
    # fumarola hacia la izquierda
    humo = Image.new('L', (S, S), 0); hd = ImageDraw.Draw(humo)
    for (x, y, r, a) in [(505, 360, 50, 240), (462, 296, 62, 225), (404, 236, 70, 205), (334, 190, 72, 175), (262, 160, 66, 135)]:
        hd.ellipse([x - r, y - r, x + r, y + r], fill=a)
    humo = humo.filter(ImageFilter.GaussianBlur(9))
    im.paste(Image.new('RGB', (S, S), (255, 255, 255)), (0, 0), humo)
    d = ImageDraw.Draw(im)
    # mar con dos olas
    d.rectangle([0, 740, S, S], fill=MAR)
    for y0, x0, x1 in [(812, 150, 874), (900, 268, 756)]:
        pts = []
        for i in range(0, 61):
            x = x0 + (x1 - x0) * i / 60
            import math
            pts.append((x, y0 + 13 * math.sin(i / 60 * math.pi * 4)))
        d.line(pts, fill=ESPUMA, width=22, joint='curve')
    return im

def lienzo_simple():
    im = Image.new('RGB', (S, S)); d = ImageDraw.Draw(im)
    for y in range(S):
        t = min(1, y / (S * 0.68)); d.line([(0, y), (S, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(CIELO_A, CIELO_B)))
    d.ellipse([640, 150, 900, 410], fill=SOL)
    d.polygon([(20, 720), (380, 330), (512, 330), (512, 720)], fill=(46, 84, 84))
    d.polygon([(512, 330), (644, 330), (1004, 720), (512, 720)], fill=MONTE)
    d.ellipse([360, 150, 560, 330], fill=(255, 255, 255))
    d.rectangle([0, 716, S, S], fill=MAR)
    return im

def redondea(im, radio):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], radio, fill=255)
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); o.paste(im, (0, 0), m); return o

def genera(sal):
    base = lienzo()
    full = base.copy()                                   # cuadrado completo: iOS y Android ponen su máscara
    for n, nom in [(512, 'icono-512.png'), (192, 'icono-192.png'), (180, 'icono-180.png')]:
        full.resize((n, n), Image.LANCZOS).save(os.path.join(sal, nom))
    red = redondea(base, 230)
    simple = redondea(lienzo_simple(), 230)                            # redondeado para favicon y cabeceras
    red.resize((128, 128), Image.LANCZOS).save(os.path.join(sal, 'logo-128.png'))
    for n, nom in [(64, 'favicon-64.png'), (32, 'favicon-32.png')]:
        simple.resize((n, n), Image.LANCZOS).save(os.path.join(sal, nom))
    return base

SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#134e4a"/><stop offset=".68" stop-color="#f4a261"/></linearGradient><clipPath id="r"><rect width="64" height="64" rx="14"/></clipPath></defs><g clip-path="url(#r)"><rect width="64" height="64" fill="url(#c)"/><circle cx="48" cy="17.5" r="8" fill="#ffe2a8"/><path d="M1.3 45 23.8 20.6H32V45Z" fill="#2e5454"/><path d="M32 20.6h8.2L62.7 45H32Z" fill="#183436"/><ellipse cx="28.5" cy="14.8" rx="6.3" ry="5.6" fill="#fff"/><rect y="44.8" width="64" height="20" fill="#0d9488"/><path d="M12 53q5-2.6 10 0t10 0 10 0 10 0" fill="none" stroke="#ccfbf1" stroke-width="2" stroke-linecap="round"/></g></svg>'''

if __name__ == '__main__':
    import sys
    sal = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(sal, exist_ok=True)
    genera(sal)
    open(os.path.join(sal, 'favicon.svg'), 'w').write(SVG)
    print('logo listo en', sal)
