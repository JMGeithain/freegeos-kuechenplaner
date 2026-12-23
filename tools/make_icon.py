#!/usr/bin/env python3
"""Programm-, Dokument- und Werkzeugsymbole von Kuechenplaner, in den
16 GEOS-Farben auf durchsichtigem Grund.

Programmsymbol: eine Kuechenzeile von vorn - Haengeschraenke, Dunstabzug,
Arbeitsplatte, Spuele, Herd, Auszuege.
Dokumentsymbol: dieselbe Zeile kleiner auf einem Blatt mit Eselsohr und
zwei Blaettern dahinter.
Werkzeuge: 19x15-Bilder, unten als Zeichenbild (ein Buchstabe je Punkt).

Erzeugt Kuechenplaner/gicon.goh und Vorschaubilder in icon/.
Aufruf:  python3 make_icon.py"""
import math
import os
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = -1
BLACK, BROWN, LGRAY, DGRAY, LBLUE, LCYAN, YELLOW, WHITE = 0, 6, 7, 8, 9, 11, 14, 15


def new(w, h):
    return [[T] * w for _ in range(h)]


def rect(img, x0, y0, x1, y1, c):
    """Rechteck fuellen; x1/y1 gehoeren nicht mehr dazu"""
    for y in range(max(0, y0), min(len(img), y1)):
        for x in range(max(0, x0), min(len(img[0]), x1)):
            img[y][x] = c


GREEN, CYAN, RED = 2, 3, 4


def frame(img, x0, y0, x1, y1, c, f):
    rect(img, x0, y0, x1, y1, c)
    rect(img, x0 + 1, y0 + 1, x1 - 1, y1 - 1, f)


def kitchen(img, x0, y0, w, h, detail):
    """Kuechenzeile von vorn in das Feld x0,y0,w,h"""
    x1, y1 = x0 + w, y0 + h
    s = w // 4                                  # vier Schraenke
    uh = h * 36 // 100                          # Hoehe der Haengeschraenke
    ty = y0 + h * 56 // 100                     # Oberkante der Platte
    tt = 3 if detail > 1 else 1
    # Haengeschraenke links, Dunstabzug ueber dem Herd
    for i in (0, 1, 3):
        a, b = x0 + i * s, (x1 if i == 3 else x0 + (i + 1) * s + 1)
        frame(img, a, y0, b, y0 + uh, BLACK, CYAN)
        if detail:
            rect(img, b - 3, y0 + uh - 2 - 2 * detail, b - 2, y0 + uh - 2, WHITE)
    hx = x0 + 2 * s
    frame(img, hx + s // 3, y0, hx + s - s // 3 + 1, y0 + uh, DGRAY, LGRAY)
    frame(img, hx + 1, y0 + uh - max(2, 2 * tt - 1), hx + s, y0 + uh, DGRAY, LGRAY)
    # Unterschraenke
    for i in range(4):
        a, b = x0 + i * s, (x1 if i == 3 else x0 + (i + 1) * s + 1)
        frame(img, a, ty + tt, b, y1 - 1, BLACK, CYAN)
        if i == 2:                              # Backofen
            rect(img, a + 1, ty + tt, b - 1, y1 - 2, LGRAY)
            rect(img, a + 2, ty + tt + 1 + detail * 2, b - 2, y1 - 2 - detail, BLACK)
            if detail > 1:
                rect(img, a + 4, y1 - 9, b - 4, y1 - 5, YELLOW)
                img[ty + tt + 2][a + 3] = RED
                img[ty + tt + 2][b - 4] = RED
        elif i in (0, 3) and detail > 1:        # Auszuege
            m = (ty + tt + y1) // 2
            rect(img, a, m, b, m + 1, BLACK)
            rect(img, a + 4, ty + tt + 2, b - 4, ty + tt + 3, WHITE)
            rect(img, a + 4, m + 2, b - 4, m + 3, WHITE)
        elif detail:
            rect(img, b - 3, ty + tt + 2, b - 2, ty + tt + 3 + 2 * detail, WHITE)
    # Platte und Sockel
    rect(img, x0 - 1, ty, x1 + 1, ty + tt, BROWN)
    if tt > 1:
        rect(img, x0 - 1, ty, x1 + 1, ty + 1, YELLOW)
    rect(img, x0 + 1, y1 - 1, x1 - 1, y1, DGRAY)
    # Armatur ueber dem zweiten Schrank, Topf auf dem Herd
    ax = x0 + s + s // 2
    if detail:
        rect(img, ax, ty - 2 - detail * 2, ax + 1, ty, DGRAY)
        rect(img, ax, ty - 2 - detail * 2, ax + 2 + detail, ty - 1 - detail * 2, DGRAY)
        rect(img, hx + s // 3, ty - 1 - detail, hx + s - s // 3 + 1, ty, RED)


def page(img, x, y, w, h, ear):
    """Blatt Papier mit grauem Rand und Eselsohr"""
    rect(img, x, y, x + w, y + h, DGRAY)
    rect(img, x + 1, y + 1, x + w - 1, y + h - 1, WHITE)
    for i in range(ear):
        rect(img, x + w - ear + i, y + i, x + w, y + i + 1, T)
        img[y + i][x + w - ear + i] = DGRAY
        img[y + ear - 1][x + w - ear + i] = DGRAY


def app_icon(W, H):
    img = new(W, H)
    if W >= 64:
        kitchen(img, 6, 2, 52, 36, 2)
    elif W >= 48:
        kitchen(img, 4, 1, 40, 28, 2)
    elif W >= 32:
        kitchen(img, 2, 1, 28, 18, 1)
    else:
        kitchen(img, 1, 1, 13, 13, 0)
    return img


def doc_icon(W, H):
    img = new(W, H)
    fx, fy, fw, fh, d, ear, t = {
        64: (4, 8, 48, 31, 4, 6, 1), 48: (3, 6, 36, 23, 3, 5, 1),
        32: (2, 4, 25, 15, 2, 4, 0), 15: (0, 4, 11, 11, 2, 3, 0)}[W]
    for i in (2, 1):
        page(img, fx + d * i, fy - d * i * 3 // 4 if W > 15 else fy - 2 * i, fw, fh, 0)
    page(img, fx, fy, fw, fh, ear)
    if W > 15:
        kitchen(img, fx + 4, fy + 3 + (W > 32) * 2, fw - ear - 6, fh - 5 - (W > 32) * 3, t)
    else:
        rect(img, 2, 7, 7, 9, CYAN)
        rect(img, 1, 10, 10, 11, BROWN)
        rect(img, 2, 11, 9, 14, CYAN)
        rect(img, 5, 11, 7, 14, BLACK)
    return img


# Werkzeugbilder: . durchsichtig, # schwarz, g dunkelgrau, h hellgrau,
# b blau, c hellblau, r rot, t tuerkis, o braun, w weiss, y gelb
CH = {'.': T, '#': BLACK, 'g': DGRAY, 'h': LGRAY, 'b': LBLUE, 'c': LCYAN,
      'r': 4, 't': 3, 'o': BROWN, 'w': WHITE, 'y': YELLOW}
TOOLS = {
 'GToolWall': """
...................
...................
.######............
.######............
.######............
.######............
.#################.
.#################.
.#################.
.#################.
...................
.r...............r.
.rrrrrrrrrrrrrrrrr.
.r...............r.
...................""",
 'GToolRoom': """
...................
.#################.
.#################.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.#################.
.#################.
...................""",
 'GToolDoor': """
.....o.............
.....oogg..........
.....o...gg........
.....o.....g.......
.....o......g......
.....o.......g.....
.....o.......g.....
.....o........g....
.....o........g....
.....o........g....
######........#####
######........#####
######........#####
...................
...................""",
 'GToolWindow': """
...................
...................
...................
...................
.....#.......#.....
######bbbbbbb######
######ccccccc######
######bbbbbbb######
######ccccccc######
######bbbbbbb######
.....#.......#.....
...................
...................
...................
...................""",
 'GToolSymbol': """
.######.....######.
.#tttt#.ggg.#tttt#.
.#tttt#.ghg.#tttt#.
.#tttt#ggggg#tttt#.
.######.....######.
...................
....gg...rrr.......
....g....rrr.......
ooooooooooooooooooo
.#tttt#ggggg#tttt#.
.#tttt#g###g#wwww#.
.#tttt#g#y#g######.
.#tttt#g###g#tttt#.
.######ggggg######.
...................""",
 'GToolView': """
.#################.
.#wwwwwwwwwwwwwww#.
.#w####w####w####w.
.#w#tt#w#tt#w#tt#w.
.#w####w####w####w.
.#wwwwwwwwwwwwwww#.
.#woooooooooooooow.
.#w#tt##tt##tt##tw.
.#w#tt##tt##tt##tw.
.#################.
...................
.r....r.....r....r.
.rrrrrrrrrrrrrrrrr.
.r....r.....r....r.
...................""",
 'GToolDim': """
...................
.g...............g.
.g...............g.
.g...............g.
.g.....#..###....g.
.g....##..#......g.
.g.....#..##.....g.
.g.....#....#....g.
.g.....#.#.#.....g.
.gr.............rg.
.rrrrrrrrrrrrrrrrr.
rg.............r.g.
.g...............g.
...................
...................""",
 'GToolArea': """
...................
.#################.
.#ccccccccccccccc#.
.#ccccccccccc##cc#.
.#cc#######cc.#cc#.
.#cc##c##c##c#ccc#.
.#cc##c##c##c###c#.
.#cc##c##c##ccccc#.
.#cc##c##c##ccccc#.
.#cc##c##c##ccccc#.
.#cc##c##c##ccccc#.
.#ccccccccccccccc#.
.#ccccccccccccccc#.
.#################.
..................."""}


def tool(txt):
    rows = txt.strip('\n').split('\n')
    assert len(rows) == 15 and all(len(r) == 19 for r in rows), [len(r) for r in rows]
    return [[CH[c] if c != '.' else T for c in r] for r in rows]


def bitmap(img):
    """je Zeile erst die Maske, dann 4 Bit je Punkt"""
    w = len(img[0])
    out = []
    for row in img:
        for x in range(0, w, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < w and row[x + k] != T))
        for x in range(0, w, 2):
            a = max(row[x], 0)
            b = max(row[x + 1], 0) if x + 1 < w else 0
            out.append((a << 4) | b)
    return out


def moniker(name, size, style, img):
    d = bitmap(img)
    w, h = len(img[0]), len(img)
    data = ',\n'.join('\t\t' + ', '.join('0x%02x' % v for v in d[i:i + 16])
                      for i in range(0, len(d), 16))
    return ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            '%s,\n\tGSEndString()\n    }\n}\n\n' % (name, size, style, w, h, len(d) + 6, w, h, data))


SIZES = [('Large', 'large', 'icon', 64, 40), ('Small', 'standard', 'icon', 48, 30),
         ('Tiny', 'tiny', 'icon', 32, 20), ('Mini', 'tiny', 'tool', 15, 15)]
out = ['/* Erzeugt von tools/make_icon.py - Programm-, Dokument- und\n'
       ' * Werkzeugsymbole von Kuechenplaner (durchsichtig) */\n\n']
imgs = []
for pre, fn in (('G', app_icon), ('GDoc', doc_icon)):
    for name, size, style, w, h in SIZES:
        img = fn(w, h)
        imgs.append(img)
        out.append(moniker('%s%sIconMoniker' % (pre, name), size, style, img))
for name, txt in TOOLS.items():
    img = tool(txt)
    imgs.append(img)
    out.append(moniker(name + 'Moniker', 'tiny', 'tool', img))
with open(os.path.join(here, '..', 'Kuechenplaner', 'gicon.goh'), 'w', newline='\n') as f:
    f.write(''.join(out))

# Vorschau auf Weiss und Grau, vierfach vergroessert
W = sum(len(i[0]) * 4 + 12 for i in imgs)
prev = Image.new('RGB', (W, 360))
for r, bg in enumerate(((255, 255, 255), (170, 170, 170))):
    prev.paste(bg, (0, r * 180, W, r * 180 + 180))
    x = 6
    for i in imgs:
        im = Image.new('RGB', (len(i[0]), len(i)), bg)
        for yy, rw in enumerate(i):
            for xx, v in enumerate(rw):
                if v != T:
                    im.putpixel((xx, yy), GEOS[v])
        prev.paste(im.resize((im.width * 4, im.height * 4), Image.NEAREST), (x, r * 180 + 8))
        x += im.width * 4 + 12
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))

# Programmsymbol zum Nachbearbeiten im Icon-Editor
pal = Image.new('P', (64, 40))
pal.putpalette([v for c in GEOS for v in c] + [0] * (768 - 48))
pal.putdata([LGRAY if v == T else v for row in imgs[0] for v in row])
pal.save(os.path.join(here, '..', 'icon', 'kueche-64x40.pcx'))
