# "Every Level of a Con Artist" - Level 1 v3 (the real Level 1 of the long video), 1920x1080 30 fps.
# Usage: python3 render3.py OUTDIR [still times...]   (env START, STEP for parallel chunks)
# env LAYER = full (default) | plate (picture only, no captions, no badge) | overlay (captions + badge on transparent PNG)
# so the long edit can reuse the picture and the coin/captions separately.
# Needs in this folder: img/*.png|jpg, grok/hook/f%04d.png, grok/zeni/f%04d.png (30 fps, from prep.sh),
# audio/*_t.wav (trimmed voice at 1.1x), Poppins-ExtraBold.ttf, coin.py
import sys, os, math, random, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from coin import coin

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)
W, H, FPS = 1920, 1080, 30
FONT = P("Poppins-ExtraBold.ttf")

# ---- timeline (seconds) : voice line -> start
VO = {"k1": 0.30, "k2": 4.66, "k3": 8.45, "k4": 11.00, "z1": 13.70, "k5": 15.45, "k6": 19.70}
DUR = 22.4

def load(n):
    for ext in (".png", ".jpg"):
        if os.path.exists(P("img", n + ext)): return Image.open(P("img", n + ext)).convert("RGB")
    raise FileNotFoundError(n)
IM = {n: load(n) for n in ["s02", "s03", "s05", "v2_hook_closed", "v2_hook_open", "v3_zeni_closed_fix",
                          "v2_final_closed", "v2_final_open"]}

def mouth_patch(closed, opened, box, thr=40):
    """closed image with the mouth area of `opened` pasted in (feathered, only where they differ)."""
    A = np.asarray(closed, float); B = np.asarray(opened, float)
    d = (np.abs(A - B).sum(2) > thr).astype(np.uint8) * 255
    m = np.zeros_like(d); x0, y0, x1, y1 = box; m[y0:y1, x0:x1] = d[y0:y1, x0:x1]
    mk = Image.fromarray(m).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(6))
    return Image.composite(opened, closed, mk)
IM["v2_hook_openp"] = mouth_patch(IM["v2_hook_closed"], IM["v2_hook_open"], (700, 170, 830, 260))
IM["v2_final_openp"] = mouth_patch(IM["v2_final_closed"], IM["v2_final_open"], (780, 320, 960, 440))

def grok_frames(name):
    d = P("grok", name); fs = sorted(f for f in os.listdir(d) if f.endswith(".png"))
    return [os.path.join(d, f) for f in fs]
GH, GZ = grok_frames("hook"), grok_frames("zeni3")
GM = grok_frames("moku") if os.path.isdir(P("grok", "moku")) else []
LAYER = os.environ.get("LAYER", "full")
_gcache = {}
def gframe(lst, i):
    i = max(0, min(len(lst) - 1, i))
    if lst[i] not in _gcache: _gcache[lst[i]] = Image.open(lst[i]).convert("RGB")
    return _gcache[lst[i]]

# ---- voice envelopes for mouth flaps
def env(name):
    with wave.open(P("audio", name + "_t.wav")) as w:
        n = w.getnframes(); sr = w.getframerate(); ch = w.getnchannels()
        a = np.frombuffer(w.readframes(n), np.int16).astype(float).reshape(-1, ch).mean(1)
    hop = sr // FPS; k = len(a) // hop
    r = np.sqrt((a[:k * hop].reshape(k, hop) ** 2).mean(1)); r /= (r.max() + 1e-9)
    return r
ENV = {k: env(k) for k in ["k1", "k6"]}
def talking(line, t):
    e = ENV[line]; i = int((t - VO[line]) * FPS)
    if i < 0 or i >= len(e): return False
    return e[i] > 0.28 and (i // 2) % 3 != 2   # chatter: open on loud frames, short closes

_f = {}
def font(s):
    if s not in _f: _f[s] = ImageFont.truetype(FONT, s)
    return _f[s]
def ease(p): p = max(0., min(1., p)); return p * p * (3 - 2 * p)
def lerp(a, b, p): return a + (b - a) * p

def cam(img, z, cx, cy, shake=0, seed=0):
    s = max(W / img.width, H / img.height) * z
    vw, vh = W / s, H / s
    r = random.Random(seed)
    cx += r.uniform(-1, 1) * shake / img.width; cy += r.uniform(-1, 1) * shake / img.height
    x0 = min(max(cx * img.width - vw / 2, 0), img.width - vw); y0 = min(max(cy * img.height - vh / 2, 0), img.height - vh)
    return img.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + vw, y0 + vh))

CAP_Y = 968  # captions: ONE fixed place, bottom centre
OV = None   # overlay canvas (RGBA) when LAYER=overlay
def cap(cv, words, t0, t, gold=()):
    """words pop in, one line, fixed position; words in `gold` are gold."""
    if t < t0 or LAYER == "plate": return
    d = ImageDraw.Draw(OV if LAYER == "overlay" else cv); pop = 1 + 0.3 * (1 - ease((t - t0) / 0.16)); f = font(int(78 * pop))
    sp = d.textlength(" ", font=f); ws = [(w, d.textlength(w, font=f)) for w in words]
    tw = sum(x for _, x in ws) + sp * (len(ws) - 1); x = (W - tw) / 2
    for w, wd in ws:
        col = (255, 205, 60) if w in gold else (255, 255, 255)
        bb = d.textbbox((0, 0), w, font=f, stroke_width=9)
        d.text((x, CAP_Y - (bb[3] + bb[1]) / 2), w, font=f, fill=col, stroke_width=9, stroke_fill=(12, 10, 18))
        x += wd + sp

def flash(cv, a): return Image.blend(cv, Image.new("RGB", (W, H), (255, 255, 255)), max(0, min(1, a)))

# ---- signature LEVEL card: Kozen's gold coin flips in, shows LEVEL 1, flies to the corner and stays
BADGE = (165, 165, 150)   # centre x, y, height of the corner badge
def level_card(cv, t, n=1, t0=0.25, keep=False):
    lt = t - t0
    if lt < 0: return cv
    mode = cv.mode; cv = cv.convert("RGBA")
    if lt < 0.9:   # spinning in, big, centre
        p = ease(lt / 0.9); ang = (1 - p) * 4 * math.pi
        h = int(lerp(120, 520, ease(lt / 0.35)))
        c = coin(h, n, math.cos(ang))
        if lt < 0.55: cv.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(140 * ease(lt / 0.2)))))
        cv.alpha_composite(c, (int(W / 2 - c.width / 2), int(H / 2 - c.height / 2 - 40)))
    elif lt < 1.25:  # fly to the corner
        p = ease((lt - 0.9) / 0.35)
        h = int(lerp(520, BADGE[2], p)); c = coin(h, n, 1.0)
        x = lerp(W / 2, BADGE[0], p); y = lerp(H / 2 - 40, BADGE[1], p)
        cv.alpha_composite(c, (int(x - c.width / 2), int(y - c.height / 2)))
    else:  # badge: gentle sway + bob, a glint sweeps across every 4 s
        b = lt - 1.25
        s = math.cos(math.sin(b * 1.3) * 0.30)
        g = (b % 4.0) / 0.6 if (b % 4.0) < 0.6 else None
        c = coin(BADGE[2], n, s, glint=g)
        bob = 4 * math.sin(b * 2.1)
        cv.alpha_composite(c, (int(BADGE[0] - c.width / 2), int(BADGE[1] - c.height / 2 + bob)))
    return cv if keep or mode == "RGBA" else cv.convert("RGB")

def frame(t):
    global OV
    OV = Image.new("RGBA", (W, H), (0, 0, 0, 0)) if LAYER == "overlay" else None
    fi = int(round(t * FPS))
    if t < VO["k1"] + 3.15:        # Grok clip: coin flip + shuffle
        cv = cam(gframe(GH, fi), 1.0, .5, .5)
        if t >= VO["k1"] + 1.2: cap(cv, ["THREE", "CUPS.", "ONE", "BALL."], VO["k1"] + 1.2, t)
    elif t < VO["k2"]:             # "zero dollars" - Kozen to camera, push to the empty jar
        lt = t - (VO["k1"] + 3.15)
        img = IM["v2_hook_openp"] if talking("k1", t) else IM["v2_hook_closed"]
        cv = cam(img, lerp(1.15, 1.55, ease(lt / 1.2)), .52, lerp(.38, .62, ease(lt / 1.2)))
        cap(cv, ["ZERO", "DOLLARS."], VO["k1"] + 3.2, t, gold=("ZERO",))
    elif t < VO["k3"] - 0.15:      # the secret: cups lifted, nothing under them
        lt = t - VO["k2"]
        cv = cam(IM["s02"], lerp(1.35, 1.05, ease(lt / 0.35)) + 0.13 * ease((lt - 0.35) / 3.3), .5, lerp(.40, .55, ease(lt / 0.35)),
                 shake=10 * max(0, 1 - lt * 3), seed=fi)
        cap(cv, ["NEVER", "UNDER", "A", "CUP."], VO["k2"] + 1.0, t, gold=("NEVER",))
    elif t < VO["k4"] - 0.1:       # ball between your fingers
        lt = t - (VO["k3"] - 0.15)
        cv = cam(IM["s03"], lerp(1.0, 1.5, ease(lt / 1.8)), .54, .56)
        cap(cv, ["BETWEEN", "YOUR", "FINGERS."], VO["k3"] + 0.7, t, gold=("FINGERS.",))
    elif t < VO["z1"]:             # Zenibako bets everything
        lt = t - (VO["k4"] - 0.1)
        cv = cam(IM["v3_zeni_closed_fix"], lerp(1.0, 1.12, ease(lt / 2.6)), .5, .42)
        cap(cv, ["HIS", "WHOLE", "WALLET."], VO["k4"] + 1.2, t, gold=("WALLET.",))
    elif t < VO["k5"] - 0.1:       # Grok clip: Zenibako shouts
        lt = t - VO["z1"]
        cv = cam(gframe(GZ, int(lt * FPS)), 1.04, .5, .45, shake=12 * max(0, 1 - lt * 2), seed=fi)
        if lt < 0.1: cv = flash(cv, 0.8 * (1 - lt / 0.1))
        cap(cv, ["MY", "MONEY!"], VO["z1"], t, gold=("MONEY!",))
    elif t < VO["k6"] - 0.1:       # Mokume lifts your hand
        lt = t - (VO["k5"] - 0.1); whip = 3.0
        if GM:   # Grok clip: Mokume grabs your wrist and lifts it (no frozen still)
            q = ease((lt - 2.4) / 1.8); cv = cam(gframe(GM, int(lt * FPS)), lerp(1.0, 1.12, q), lerp(.5, .6, q), .5)   # drift right so the badge never covers Mokume
            if lt < whip: cap(cv, ["INSPECTOR", "MOKUME..."], VO["k5"] + 0.6, t)
            else: cap(cv, ["YOUR", "HAND."], VO["k5"] + whip - 0.05, t, gold=("HAND.",))
        elif lt < whip:
            cv = cam(IM["s05"], lerp(2.2, 2.0, ease(lt / 2.8)), .24, .30)
            cap(cv, ["INSPECTOR", "MOKUME..."], VO["k5"] + 0.6, t)
        else:
            q = ease((lt - whip) / 0.15)
            cv = cam(IM["s05"], lerp(2.0, 1.15, q), lerp(.24, .52, q), lerp(.30, .45, q),
                     shake=12 * max(0, 1 - (lt - whip) * 2), seed=fi)
            if lt < whip + 0.12: cv = flash(cv, 0.7)
            cap(cv, ["YOUR", "HAND."], VO["k5"] + whip - 0.05, t, gold=("HAND.",))
    else:                          # Kozen caught, nervous: "...Level two?"
        lt = t - (VO["k6"] - 0.1)
        img = IM["v2_final_openp"] if talking("k6", t) else IM["v2_final_closed"]
        cv = cam(img, lerp(1.0, 1.08, ease(lt / 2.6)), .55, .45)
        cap(cv, ["LEVEL", "TWO?"], VO["k6"] + 0.4, t, gold=("TWO?",))
    if LAYER == "plate": return cv
    if LAYER == "overlay": cv = OV   # badge drawn on the transparent overlay
    # coin badge: LEVEL 1, flips to 2 at the very end
    n = 2 if t > VO["k6"] + 1.3 else 1
    if n == 2:
        lt = t - (VO["k6"] + 1.3); s = math.cos(min(1, lt / 0.4) * 2 * math.pi)
        cv = cv.convert("RGBA"); c = coin(int(BADGE[2] * (1 + 0.25 * math.sin(min(1, lt / 0.4) * math.pi))), 2 if lt > 0.2 else 1, s)
        cv.alpha_composite(c, (int(BADGE[0] - c.width / 2), int(BADGE[1] - c.height / 2)))
        if LAYER != "overlay": cv = cv.convert("RGB")
    else:
        cv = level_card(cv, t, 1, keep=LAYER == "overlay")
    return cv

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 2:
        for s in sys.argv[2:]:
            im = frame(float(s)); ext = "png" if LAYER == "overlay" else "jpg"
            im.save(os.path.join(out, f"still_{s}.{ext}"))
    else:
        n = int(DUR * FPS); st = int(os.environ.get("START", 0)); sp = int(os.environ.get("STEP", 1))
        for i in range(st, n, sp):
            if LAYER == "overlay": frame(i / FPS).save(os.path.join(out, f"f{i:04d}.png"))
            elif not os.path.exists(os.path.join(out, f"f{i:04d}.jpg")): frame(i / FPS).save(os.path.join(out, f"f{i:04d}.jpg"), quality=92)
