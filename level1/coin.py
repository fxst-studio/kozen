# Kozen's coin as the LEVEL badge: a REAL round gold coin drawn like the one Kozen holds
# (cel-shaded anime gold, ink outline, raised rim, milled edge), level number embossed.
# coin(h, n, squash=1.0, glint=None) -> RGBA.  squash = cos(flip angle): the face narrows
# and the milled edge (thickness) shows, like a real coin turning. Both sides show the
# same face (running gag: Kozen's coin has two heads).
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Poppins-ExtraBold.ttf")
INK = (46, 26, 6); GOLD = (246, 196, 58); SHADE = (214, 150, 30); DEEP = (170, 108, 18)
LIGHT = (255, 238, 150); EDGE = (196, 132, 24); EDGE_D = (140, 88, 12)
_cache = {}

def _face(D, n, label):
    """flat round face, D px diameter (supersampled by caller)."""
    key = (D, n, label)
    if key in _cache: return _cache[key]
    im = Image.new("RGBA", (D, D), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    o = max(2, D // 40)                                    # ink outline width
    d.ellipse((0, 0, D - 1, D - 1), fill=INK)
    d.ellipse((o, o, D - 1 - o, D - 1 - o), fill=SHADE)
    # cel light: big lit area offset up-left, leaving a shaded crescent bottom-right
    m = Image.new("L", (D, D), 0); ImageDraw.Draw(m).ellipse((o - D * .06, o - D * .06, D - 1 - o - D * .03, D - 1 - o - D * .03), fill=255)
    cm = Image.new("L", (D, D), 0); ImageDraw.Draw(cm).ellipse((o, o, D - 1 - o, D - 1 - o), fill=255)
    im.paste(Image.new("RGBA", (D, D), GOLD + (255,)), (0, 0), ImageChops.multiply(m, cm))
    # raised inner rim: thin ink ring + lit top-left arc + dark bottom-right arc
    r0 = D * .13; box = (r0, r0, D - 1 - r0, D - 1 - r0); w = max(2, D // 55)
    d.ellipse(box, outline=INK, width=w)
    d.arc((box[0] - w, box[1] - w, box[2] + w, box[3] + w), 160, 290, fill=LIGHT, width=w)
    d.arc((box[0] + w, box[1] + w, box[2] - w, box[3] - w), 340, 110, fill=DEEP, width=w)
    # number (and small LEVEL), embossed: light below-right, dark face, ink outline
    f2 = ImageFont.truetype(FONT, int(D * .44)); f1 = ImageFont.truetype(FONT, int(D * .105))
    for txt, f, yc in ((label, f1, D * .30), (str(n), f2, D * .57)):
        if not txt: continue
        bb = d.textbbox((0, 0), txt, font=f); x = D / 2 - (bb[2] - bb[0]) / 2 - bb[0]; y = yc - (bb[3] - bb[1]) / 2 - bb[1]
        e = max(1, D // 90)
        d.text((x + e, y + e), txt, font=f, fill=LIGHT)
        d.text((x - e, y - e), txt, font=f, fill=INK)
        d.text((x, y), txt, font=f, fill=DEEP)
    # cel highlight streak top-left (sharp shape, like the anime coin)
    hl = Image.new("L", (D, D), 0); hd = ImageDraw.Draw(hl)
    hd.arc((D * .07, D * .07, D * .93, D * .93), 200, 250, fill=235, width=max(3, D // 28))
    hd.arc((D * .07, D * .07, D * .93, D * .93), 256, 266, fill=235, width=max(3, D // 28))
    im.paste(Image.new("RGBA", (D, D), (255, 252, 225, 255)), (0, 0), ImageChops.multiply(hl, cm))
    _cache[key] = im
    return im

def coin(h, n, squash=1.0, glint=None, label="LEVEL", glow=True):
    S = 3; D = h * S
    s = max(-1.0, min(1.0, squash)); c = abs(s); sn = math.sqrt(max(0.0, 1 - s * s))
    T = D * 0.085                                          # coin thickness
    fw = max(2, int(D * c)); ew = int(T * sn)              # face width, visible edge width
    W = fw + ew + 4
    im = Image.new("RGBA", (W, D), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if ew > 0 and fw > 6 * max(2, D // 40):   # milled edge: a band between the back ellipse and the face ellipse
        x0 = ew  # face sits on the right of the edge when turning
        d.ellipse((0, 0, fw - 1, D - 1), fill=INK)
        d.rectangle((fw / 2, 0, fw / 2 + ew, D - 1), fill=INK)
        band = Image.new("RGBA", (W, D), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
        o = max(2, D // 40)
        bd.ellipse((o, o, fw - 1 - o, D - 1 - o), fill=EDGE); bd.rectangle((fw / 2, o * 1.2, fw / 2 + ew, D - 1 - o * 1.2), fill=EDGE)
        # reeds: horizontal ridges across the band (vertical axis spin shows them as lines)
        for k in range(0, D, max(3, D // 60)):
            bd.line((0, k, W, k), fill=EDGE_D, width=max(1, D // 160))
        bd.rectangle((fw / 2, o * 1.2, fw / 2 + ew, D * .35), fill=None)
        mask = Image.new("L", (W, D), 0); md = ImageDraw.Draw(mask)
        md.ellipse((o, o, fw - 1 - o, D - 1 - o), fill=255); md.rectangle((fw / 2, o * 1.2, fw / 2 + ew, D - 1 - o * 1.2), fill=255)
        im.paste(band, (0, 0), mask)
        # light along the edge's upper half
        hl = Image.new("L", (W, D), 0); ImageDraw.Draw(hl).rectangle((0, 0, W, D * .38), fill=70)
        im.paste(Image.new("RGBA", (W, D), LIGHT + (255,)), (0, 0), ImageChops.multiply(hl, mask))
    else:
        x0 = 0
    face = _face(D, n if s >= 0 or True else "", label).resize((fw, D), Image.LANCZOS)
    if glint is not None and 0 <= glint <= 1:
        g = Image.new("L", face.size, 0); gd = ImageDraw.Draw(g); fwid = face.width
        x = -fwid * 1.2 + glint * fwid * 2.4
        gd.polygon([(x, D), (x + fwid * .28, D), (x + fwid * .78, 0), (x + fwid * .5, 0)], fill=200)
        g = ImageChops.multiply(g.filter(ImageFilter.GaussianBlur(max(2, fwid // 40))), face.split()[3])
        face = Image.composite(Image.new("RGBA", face.size, (255, 253, 235, 255)), face, g)
    im.alpha_composite(face, (x0, 0))
    im = im.resize((max(1, W // S), h), Image.LANCZOS)
    pad = 24; out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); a = im.split()[3]
    if glow:
        gl = Image.new("RGBA", out.size, (0, 0, 0, 0)); gl.paste(Image.new("RGBA", im.size, (255, 200, 60, 100)), (pad, pad), a)
        out.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10)))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0)); sh.paste(Image.new("RGBA", im.size, (0, 0, 0, 150)), (pad + 5, pad + 7), a)
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    out.alpha_composite(im, (pad, pad))
    return out

if __name__ == "__main__":
    import sys
    bg = Image.new("RGBA", (1400, 420), (24, 26, 40, 255))
    for i, a in enumerate([0, 35, 60, 80, 120]):
        c = coin(300, 1, math.cos(math.radians(a)), None)
        bg.alpha_composite(c, (20 + i * 270, 30))
    bg.convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 else "coin_test.jpg")
