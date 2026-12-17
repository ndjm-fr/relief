"""Recréer les deux exemples géométriques du dossier exemples avec Pillow."""

import math as m
from io import BytesIO

from PIL import Image, ImageDraw
from relief import ROOT, fill, modele

out = ROOT / "exemples"
out.mkdir(exist_ok=True)


def encode(im):
    flux = BytesIO()
    im.save(flux, "PNG", optimize=True)
    return "data:image/png," + "".join(f"%{i:02X}" for i in flux.getvalue())


def page(name, images, **options):
    html = fill(modele(name), "donnees", dict(images=images, **options))
    (out / (name + ".html")).write_text(html, encoding="utf-8")


# Aplats et constructions géométriques. Toutes les coordonnées sont relatives.
pieces = []
ivory = "#f6eed8"
red = "#f54726"
melon = "#ff9c77"
pink = "#e6a6ca"
sky = "#91c9f6"
sun = "#ffbd22"
navy = "#181d2e"
black = "#171716"
blue = "#2845bd"
leaf = "#35684a"
formats = [
    (800, 960),
    (840, 840),
    (1010, 740),
    (700, 960),
    (960, 680),
    (890, 890),
    (920, 700),
    (800, 1020),
    (920, 820),
    (1080, 780),
    (750, 880),
    (1020, 860),
    (880, 880),
    (900, 686),
    (820, 1070),
]
for i, (w, h) in enumerate(formats):
    j = i % 15
    bg = [
        ivory,
        blue,
        red,
        sky,
        black,
        ivory,
        navy,
        sun,
        ivory,
        leaf,
        ivory,
        pink,
        navy,
        ivory,
        red,
    ][j]
    S = 2
    im = Image.new("RGB", (w * S, h * S), bg)
    d = ImageDraw.Draw(im)

    def point(x, y, w=w, h=h, S=S):
        return (int((w * 0.5 + x * min(w, h)) * S), int((h * 0.5 + y * min(w, h)) * S))

    def circle(x, y, r, col, d=d):
        d.ellipse((point(x - r, y - r), point(x + r, y + r)), fill=col)

    def poly(pts, col, d=d):
        d.polygon([point(*p) for p in pts], fill=col)

    def rect(x, y, a, b, col):
        poly([(x, y), (a, y), (a, b), (x, b)], col)

    if j == 0:
        circle(-0.13, -0.21, 0.274, red)
        for k in range(8):
            y = k * 0.078 - 0.1
            poly(
                [(-0.46, y), (0.46, y - 0.18), (0.46, y - 0.132), (-0.46, y + 0.048)],
                navy,
            )
    elif j == 1:
        for a in range(12):
            r = a * m.pi / 6
            circle(0.26 * m.cos(r), 0.26 * m.sin(r), 0.131, ivory)
        circle(0, 0, 0.185, sun)
    elif j == 2:
        for a in range(7):
            x = a * 0.162 - 0.49
            poly(
                [
                    (x - 0.08, 0.36),
                    (x + 0.18, -0.36),
                    (x + 0.265, -0.36),
                    (x + 0.006, 0.36),
                ],
                ivory,
            )
        circle(-0.275, 0, 0.21, navy)
    elif j == 3:
        for row in range(4):
            for col in range(3):
                x = col * 0.274 - 0.274
                y = row * 0.283 - 0.425
                circle(
                    x,
                    y,
                    0.134,
                    [ivory, black, red][(row * 3 + col) % 3]
                    if row % 2 == 0
                    else [red, ivory, black][col],
                )
                rect(x - 0.14, y, x + 0.14, y + 0.138, bg)
                rect(x - 0.135, y + 0.012, x + 0.135, y + 0.13, [red, navy, ivory][col])
    elif j == 4:
        for k in range(12):
            circle(-0.17 + k * 0.04, 0, 0.414 - k * 0.017, [sun, black][k % 2])
    elif j == 5:
        for k in range(8):
            a = k * m.pi / 4

            def rot(x, y, a=a):
                return (x * m.cos(a) - y * m.sin(a), x * m.sin(a) + y * m.cos(a))

            poly(
                [rot(0, 0), rot(0.3, -0.15), rot(0.42, 0), rot(0.3, 0.15)],
                [blue, red][k % 2],
            )
        circle(0, 0, 0.117, sun)
    elif j == 6:
        for k in range(8):
            rect(
                -0.53 + 0.14 * k,
                -0.38 + k * 0.044,
                -0.424 + 0.14 * k,
                0.38 - k * 0.044,
                [red, sky][k % 2],
            )
    elif j == 7:
        for i1 in range(13):
            circle(0, 0.072, 0.444 - i1 * 0.031, [black, sun][i1 % 2])
        rect(-0.46, 0.06, 0.46, 0.54, bg)
        circle(0, 0.265, 0.178, red)
    elif j == 8:
        for k in range(4):
            x = (k % 2 - 0.5) * 0.39
            y = (k // 2 - 0.5) * 0.39
            rect(x - 0.195, y - 0.195, x + 0.195, y + 0.195, [red, navy, sky, sun][k])
            circle(x, y, 0.15, [pink, red, ivory, navy][k])
    elif j == 9:
        for k in range(9):
            x = k * 0.124 - 0.49
            circle(x, 0.165 - 0.31 * m.sin(m.pi * k / 8), 0.121, ivory)
        circle(0, 0.198, 0.143, melon)
    elif j == 10:
        for k in range(11):
            a = k * m.pi / 11
            poly(
                [
                    (x * m.cos(a) - y * m.sin(a), x * m.sin(a) + y * m.cos(a))
                    for x, y in [
                        (-0.428, -0.039),
                        (0.428, -0.039),
                        (0.428, 0.039),
                        (-0.428, 0.039),
                    ]
                ],
                red,
            )
        circle(0, 0, 0.136, black)
    elif j == 11:
        for k in range(9):
            circle(
                -0.4 + 0.1 * k, 0.24 * m.cos(k * m.pi / 8), 0.134, [blue, pink][k % 2]
            )
    elif j == 12:
        for k in range(3):
            circle(-0.23 + 0.23 * k, 0, 0.219, [red, sun, ivory][k])
            circle(-0.23 + 0.23 * k, 0, 0.14, bg)
    elif j == 13:
        for k in range(6):
            poly(
                [
                    (-0.55 + k * 0.205, -0.35),
                    (-0.55 + k * 0.205, 0.35),
                    (-0.35 + k * 0.205, 0.35),
                ],
                [red, blue][k % 2],
            )
    else:
        circle(0.1, -0.24, 0.245, sun)
        for k in range(6):
            rect(-0.43, 0.058 + k * 0.086, 0.43, 0.115 + k * 0.086, black)
    im = im.resize((w, h), Image.Resampling.LANCZOS)
    pieces.append(encode(im.quantize(96, dither=Image.Dither.NONE)))
page(
    "colonnes",
    pieces,
    titre="FORMES",
    surtitre="ÉTUDE 01 · COULEUR ET RYTHME",
    fond="#00615e",
    texte="#f2efe5",
    angle=6,
    colonnes=3,
    mode="relief",
)

layers = []
# Deux séries d'ellipses à trait constant sur un fond transparent.
for half in [0, 1]:
    w = 1680
    h = 1004
    im = Image.new("RGBA", (w * 2, h * 2))
    d = ImageDraw.Draw(im)
    for j in range(72):
        a = j * m.pi / 36
        if (j >= 36) != bool(half):
            continue
        pts = []
        for k in range(451):
            t = k * 2 * m.pi / 450
            R = 297 + 142 * m.cos(t)
            x = R * m.cos(a)
            y = R * m.sin(a)
            z = 168 * m.sin(t) + 100 * m.sin(2 * a + 0.1)
            yy = 0.625 * y + 0.78 * z
            X = (x * 0.924 + yy * 0.383) * 1.0
            Y = (-0.383 * x + yy * 0.924) * 1.0
            pts.append((int((w * 0.456 + X) * 2), int((h * 0.505 + Y) * 2)))
        b = int(62 + 56 * m.sin(a * 3 + 1))
        d.line(pts, fill=(b, b, b, 255), width=10, joint="curve")
    layers.append(
        encode(
            im.resize((w, h), Image.Resampling.LANCZOS).quantize(
                96, dither=Image.Dither.NONE
            )
        )
    )
page("particules", layers, titre="Orbites", vent=0.4, negatif=False)
