#!/usr/bin/env python3
"""Draw the original tile patterns and trace exact Persian sign lettering for scene.py.

  python3 edit/make_textures.py   (needs numpy, opencv, uharfbuzz, fonttools, skia-pathops)

HarfBuzz shapes the letters, so the sign has correct joins without any AI lettering.
"""
import json
from pathlib import Path

import cv2
import numpy as np
import pathops
import uharfbuzz as hb
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
FONTS = HERE.parents[2] / "assets/fonts/vazirmatn"
OUT = HERE / "textures"


def star_tile(path, star, cross, inner, grout, cells=1, size=512):
    """Seamless eight-point star and cross; colours are RGB."""
    ss = 4
    s = size * ss
    img = np.full((s, s, 3), cross[::-1], np.uint8)
    c = np.array([s / 2, s / 2])

    def star_points(r):
        k = r * 0.7654
        return np.array([c + (r if i % 2 == 0 else k) * np.array([np.cos(i * np.pi / 8), np.sin(i * np.pi / 8)]) for i in range(16)])

    def poly(points, colour, shift=(0, 0)):
        cv2.fillPoly(img, [np.round(points + shift).astype(np.int32)], colour[::-1], cv2.LINE_AA)

    poly(star_points(s * 0.5), grout)
    poly(star_points(s * 0.468), star)
    poly(star_points(s * 0.26), grout)
    poly(star_points(s * 0.235), inner)
    for corner in ((0, 0), (s, 0), (0, s), (s, s)):
        poly(star_points(s * 0.135), grout, np.array(corner) - c)
        poly(star_points(s * 0.110), inner, np.array(corner) - c)
    img = cv2.resize(img, (size, size), interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(OUT / path), np.tile(img, (cells, cells, 1)))


def lettering(text, font_file, direction="rtl"):
    """Return the shaped, merged outline as polylines, 1 em = 1 unit, centred on x."""
    blob = hb.Blob.from_file_path(str(font_file))
    font = hb.Font(hb.Face(blob))
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    buf.direction = direction
    hb.shape(font, buf)
    tt = TTFont(font_file)
    glyphs, order, upem = tt.getGlyphSet(), tt.getGlyphOrder(), tt["head"].unitsPerEm
    from fontTools.pens.transformPen import TransformPen

    path, x = pathops.Path(), 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        pen = TransformPen(path.getPen(glyphSet=glyphs), (1, 0, 0, 1, x + pos.x_offset, pos.y_offset))
        glyphs[order[info.codepoint]].draw(pen)
        x += pos.x_advance
    path.simplify(fix_winding=True)
    loops, cur = [], []
    for verb, pts in path.segments:
        if verb == "moveTo":
            cur = [pts[0]]
        elif verb == "lineTo":
            cur.append(pts[0])
        elif verb == "qCurveTo":
            on = pts[-1]
            offs = list(pts[:-1])
            for i, o in enumerate(offs):
                end = on if i == len(offs) - 1 else ((o[0] + offs[i + 1][0]) / 2, (o[1] + offs[i + 1][1]) / 2)
                a = cur[-1]
                for u in np.linspace(0, 1, 9)[1:]:
                    cur.append(tuple((1 - u) ** 2 * a[k] + 2 * u * (1 - u) * o[k] + u * u * end[k] for k in (0, 1)))
        elif verb == "curveTo":
            a, (b, c, d) = cur[-1], pts
            for u in np.linspace(0, 1, 11)[1:]:
                cur.append(tuple((1 - u) ** 3 * a[k] + 3 * u * (1 - u) ** 2 * b[k] + 3 * u * u * (1 - u) * c[k] + u**3 * d[k] for k in (0, 1)))
        elif verb in ("closePath", "endPath"):
            if cur[0] == cur[-1]:
                cur.pop()
            loops.append(cur)
    lo = min(p[0] for l in loops for p in l)
    hi = max(p[0] for l in loops for p in l)
    return [[[(px - (lo + hi) / 2) / upem, py / upem] for px, py in l] for l in loops]


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    star_tile("tile-turquoise.png", (24, 142, 158), (238, 240, 236), (20, 58, 140), (214, 220, 216))
    star_tile("tile-navy.png", (20, 48, 112), (232, 196, 120), (238, 238, 232), (150, 112, 52))
    star_tile("gobo.png", (255, 255, 255), (255, 255, 255), (255, 255, 255), (20, 20, 20))
    gobo = cv2.imread(str(OUT / "gobo.png"), 0)
    gobo = cv2.erode(np.tile(gobo, (3, 3)), np.ones((17, 17), np.uint8))
    cv2.imwrite(str(OUT / "gobo.png"), cv2.GaussianBlur(gobo, (0, 0), 7)[512:1024, 512:1024])
    signs = {"sign": lettering("خواربار", FONTS / "Vazirmatn-Black.ttf"),
             "plate": lettering("۱۲", FONTS / "Vazirmatn-Bold.ttf", "ltr")}
    (OUT / "lettering.json").write_text(json.dumps(signs), encoding="utf-8")
    print({k: len(v) for k, v in signs.items()})
