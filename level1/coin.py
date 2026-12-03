# Kozen's gold koban coin with a level number. coin(h, n, squash, glint) -> RGBA
# Premium look: metallic gradient, bevelled rim, embossed text, glint sweep, soft glow.
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Poppins-ExtraBold.ttf")
INK = (64, 36, 6)
_cache = {}

def _face(h, n, label):
    key = (h, n, label)
    if key in _cache: return _cache[key]
    S = 3; w = int(h * 0.74); W, H = w * S, h * S
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    cx, cy, a, b = W / 2, H / 2, W / 2 - 2 * S, H / 2 - 2 * S
    r = ((xx - cx) / a) ** 2 + ((yy - cy) / b) ** 2
    inside = r <= 1
    t = yy / H
    base = np.stack([255 - 60 * t, 222 - 105 * t, 120 - 95 * t], -1)
    band = np.exp(-((t - 0.30) / 0.10) ** 2)[..., None] * np.array([25, 28, 40])
    col = np.clip(base + band, 0, 255)
    ang = np.arctan2(yy - cy, xx - cx)
    light = np.cos(ang + 2.3)[..., None]
    rim = ((r > 0.80) & inside)[..., None]
    col = np.where(rim, np.clip(col + light * 55, 0, 255), col)
    groove = ((r > 0.74) & (r <= 0.80))[..., None]
    col = np.where(groove, np.clip(col - light * 45 - 25, 0, 255), col)
    lines = ((np.sin(yy / H * 2 * math.pi * 11) > 0.93) & (r < 0.70))[..., None]
    col = np.where(lines, col * 0.93, col)
    rgba = np.dstack([col, inside * 255]).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA")
    d = ImageDraw.Draw(im)
    d.ellipse((cx - a, cy - b, cx + a, cy + b), outline=(70, 40, 5, 255), width=2 * S)
    if n != "" or label:
        f1 = ImageFont.truetype(FONT, int(h * 0.12 * S)); f2 = ImageFont.truetype(FONT, int(h * 0.44 * S))
        for txt, f, yc in ((label, f1, H * 0.29), (str(n), f2, H * 0.59)):
            if not txt: continue
            bb = d.textbbox((0, 0), txt, font=f); x = cx - (bb[2] - bb[0]) / 2 - bb[0]; y = yc - (bb[3] - bb[1]) / 2 - bb[1]
            d.text((x + 1.5 * S, y + 1.5 * S), txt, font=f, fill=(255, 240, 180, 255))
            d.text((x, y), txt, font=f, fill=INK + (255,))
    im = im.resize((w, h), Image.LANCZOS)
    _cache[key] = im
    return im

def coin(h, n, squash=1.0, glint=None, label="LEVEL", glow=True):
    """squash = cos of flip angle (negative shows the blank back); glint in [0,1] sweeps a shine."""
    im = (_face(h, n, label) if squash >= 0 else _face(h, "", "")).copy()
    if glint is not None and 0 <= glint <= 1:
        g = Image.new("L", im.size, 0); gd = ImageDraw.Draw(g)
        x = -im.width * 1.2 + glint * im.width * 2.4
        gd.polygon([(x, im.height), (x + im.width * 0.30, im.height), (x + im.width * 0.80, 0), (x + im.width * 0.50, 0)], fill=190)
        g = ImageChops.multiply(g.filter(ImageFilter.GaussianBlur(max(2, im.width // 30))), im.split()[3])
        im = Image.composite(Image.new("RGBA", im.size, (255, 252, 230, 255)), im, g)
    sw = max(2, int(im.width * abs(squash)))
    im = im.resize((sw, im.height), Image.LANCZOS)
    pad = 24; out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    a = im.split()[3]
    if glow:
        gl = Image.new("RGBA", out.size, (0, 0, 0, 0)); gl.paste(Image.new("RGBA", im.size, (255, 200, 60, 110)), (pad, pad), a)
        out.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10)))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0)); sh.paste(Image.new("RGBA", im.size, (0, 0, 0, 150)), (pad + 5, pad + 7), a)
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    out.alpha_composite(im, (pad, pad))
    return out

if __name__ == "__main__":
    import sys
    bg = Image.new("RGBA", (1100, 420), (30, 30, 40, 255))
    for i, (s, g) in enumerate([(1.0, None), (1.0, 0.5), (0.5, None), (-0.6, None)]):
        bg.alpha_composite(coin(320, 1, s, g), (20 + i * 270, 20))
    bg.alpha_composite(coin(150, 1, 1.0, None), (930, 120))
    bg.convert("RGB").save(sys.argv[1] if len(sys.argv) > 1 else "coin_test.jpg")
