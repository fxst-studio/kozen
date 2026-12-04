# LF01 "Every Level of a Scammer" renderer. Runs on the Legion only (Desktop\Kozen\lf01).
# python3 render_lf01.py OUT.mp4 [START_S END_S]   -> frames piped to ffmpeg (silent video)
# python3 render_lf01.py --stills DIR t1 t2 ...     -> JPEG stills for QA
# Needs: edl.json, img/lf01_<id>.png, ../level1v2/{out3/f%04d.jpg, grok/zeni3/*.png, coin.py, Poppins-ExtraBold.ttf}
import sys, os, json, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L1 = os.path.join(HERE, '..', 'level1v2')
sys.path.insert(0, L1); from coin import coin
W, H, FPS = 1080, 1920, 30
E = json.load(open(os.path.join(HERE, os.environ.get('EDL', 'short_l6/edl_short_v5.json')))); SEG = E['segments']; BADGE = E['badge']
def phrases(caps):   # merge word chunks into phrase lines (3-7 words, end on punctuation), like Baldy POV / Finance Explained
    out = []; cur = None
    for c in caps:
        if cur is None: cur = dict(t0=c['t0'], t1=c['t1'], words=list(c['words']), gold=list(c['gold']), **({'wt': list(c['wt'])} if 'wt' in c else {})); continue
        orphan = c['words'][-1][-1] in '.?!' and len(c['words']) <= 2 and len(cur['words']) + len(c['words']) <= 9 and cur['words'][-1][-1] not in '.?!'
        if not orphan and (len(cur['words']) + len(c['words']) > 7) or cur['words'][-1][-1] in '.?!' or c['t0'] - cur['t1'] > 0.35 or c['t1'] - cur['t0'] > 2.6:
            out.append(cur); cur = dict(t0=c['t0'], t1=c['t1'], words=list(c['words']), gold=list(c['gold']), **({'wt': list(c['wt'])} if 'wt' in c else {}))
        else:
            cur['t1'] = c['t1']; cur['words'] += c['words']; cur['gold'] += c['gold']
            if 'wt' in cur and 'wt' in c: cur['wt'] += c['wt']
    if cur: out.append(cur)
    for a, b in zip(out, out[1:]): a['t1'] = max(a['t1'], min(b['t0'], a['t1'] + 0.3))
    return out
for _s in SEG:
    if _s.get('caps'): _s['caps'] = phrases(_s['caps'])
FONT = os.path.join(L1, os.environ.get('CAPFONT', 'Montserrat-Black.ttf')); _f = {}
def font(s):
    if s not in _f: _f[s] = ImageFont.truetype(FONT, s)
    return _f[s]
def ease(p): p = max(0., min(1., p)); return p * p * (3 - 2 * p)
def lerp(a, b, p): return a + (b - a) * p
_im = {}
def img(i):
    if i not in _im:
        if len(_im) > 24: _im.pop(next(iter(_im)))
        p = os.path.join(HERE, 'img', f'lf01_{i}.png')
        _im[i] = Image.open(p).convert('RGB') if os.path.exists(p) else placeholder(i)
    return _im[i]
_cf = {}
def clipf(c, i):
    d = os.path.join(HERE, 'grok', 'fr', c); fs = sorted(os.listdir(d)); f = fs[max(0, min(len(fs) - 1, i))]
    if len(_cf) > 40: _cf.pop(next(iter(_cf)))
    if (c, f) not in _cf:
        for _t in range(5):  # the shared folder sometimes returns a half-read file under parallel renders: retry
            try: _cf[(c, f)] = Image.open(os.path.join(d, f)).convert('RGB'); break
            except Exception:
                import time; time.sleep(0.3)
        else: _cf[(c, f)] = Image.open(os.path.join(d, f)).convert('RGB')
    return _cf[(c, f)]
def placeholder(i):
    im = Image.new('RGB', (1376, 768), (40, 30, 50)); d = ImageDraw.Draw(im); d.text((500, 330), 'MISSING ' + i, font=font(60), fill=(255, 80, 80)); return im
def cam(im, z, cx, cy, shake=0, seed=0):
    s = max(W / im.width, H / im.height) * z; vw, vh = W / s, H / s; r = random.Random(seed)
    cx += r.uniform(-1, 1) * shake / im.width; cy += r.uniform(-1, 1) * shake / im.height
    x0 = min(max(cx * im.width - vw / 2, 0), im.width - vw); y0 = min(max(cy * im.height - vh / 2, 0), im.height - vh)
    return im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + vw, y0 + vh))
CAP_Y = 1270
def cap(cv, c, t):
    d = ImageDraw.Draw(cv); f = font(74); sp = d.textlength(' ', font=f)
    ws = [(w, d.textlength(w, font=f)) for w in c['words']]; lines = [[]]; lw = 0
    for k, (w, wd) in enumerate(ws):
        if lines[-1] and lw + sp + wd > 800: lines.append([]); lw = 0
        lines[-1].append(k); lw += (sp if len(lines[-1]) > 1 else 0) + wd
    act = max([j for j, wt in enumerate(c['wt']) if wt <= t], default=0) if 'wt' in c else None
    bb = d.textbbox((0, 0), 'HX', font=f, stroke_width=7); lh = (bb[3] - bb[1]) + 14
    y0 = CAP_Y - lh * len(lines) / 2
    for li, ln in enumerate(lines):
        tw = sum(ws[k][1] for k in ln) + sp * (len(ln) - 1); x = (W - tw) / 2; y = y0 + li * lh
        for k in ln:
            w, wd = ws[k]; col = (255, 205, 60) if (k == act if act is not None else w in c['gold']) else (255, 255, 255)
            d.text((x, y - bb[1]), w, font=f, fill=col, stroke_width=7, stroke_fill=(12, 10, 18)); x += wd + sp
_BAN = {}
HOOK_T1 = E.get('hook_t1', 1.5)
def banner(cv, t):
    # v3: hook text over the opening coin flip only, no LEVEL coin (Ryan 12-04)
    if t >= HOOK_T1: return cv
    if 'hook' not in _BAN:
        b = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
        for txt, col, y in (('SELLING A TOWER', (255, 255, 255), 1110), ("YOU DON'T OWN", (255, 205, 60), 1222)):
            f = font(100); tw = d.textlength(txt, font=f)
            if tw > W - 90: f = font(int(100 * (W - 90) / tw)); tw = d.textlength(txt, font=f)
            d.text(((W - tw) / 2, y), txt, font=f, fill=col, stroke_width=10, stroke_fill=(12, 10, 18))
        _BAN['hook'] = b
    cv = cv.convert('RGBA'); cv.alpha_composite(_BAN['hook']); return cv.convert('RGB')
_SCAN = {}
def rewind_fx(cv, fi):
    # v3: "rewind" between the flash of the ending and the start of the story: grey, jitter, tracking bands, scanlines, << icon
    rr = random.Random(fi * 7 + 3)
    cv = Image.blend(cv, cv.convert('L').convert('RGB'), 0.5); cv = Image.blend(cv, Image.new('RGB', (W, H), (24, 18, 44)), 0.18)
    cv = ImageChops.offset(cv, rr.randint(-8, 8), 0)   # v5: less jitter
    for _ in range(3):
        y = rr.randint(0, H - 40); hh = rr.randint(8, 30); band = ImageChops.offset(cv.crop((0, y, W, y + hh)), rr.randint(-140, 140), 0)
        cv.paste(Image.blend(band, Image.new('RGB', band.size, (235, 235, 245)), 0.5), (0, y))
    if 's' not in _SCAN:
        s = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
        for y in range(0, H, 6): d.line([(0, y), (W, y)], fill=(0, 0, 0, 60), width=2)
        sz = 74; cy = 430; x0 = W / 2 - sz
        for k in (0, 1):
            tip = x0 + k * sz; o = 10
            d.polygon([(tip - o, cy), (tip + sz + o * 0.6, cy - sz * 0.8 - o), (tip + sz + o * 0.6, cy + sz * 0.8 + o)], fill=(12, 10, 18, 255))
        for k in (0, 1):
            tip = x0 + k * sz
            d.polygon([(tip, cy), (tip + sz, cy - sz * 0.8), (tip + sz, cy + sz * 0.8)], fill=(255, 255, 255, 255))
        _SCAN['s'] = s
    cv = cv.convert('RGBA'); cv.alpha_composite(_SCAN['s']); return cv.convert('RGB')
def flash(cv, a): return Image.blend(cv, Image.new('RGB', (W, H), (255, 255, 255)), max(0, min(1, a)))
BX, BY, BH = 172, 172, 170
def badge_layer(cv, t):
    ev = [b for b in BADGE if b[0] <= t]
    if not ev: return cv
    tt, n, kind = ev[-1]; lt = t - tt
    # inside v3 segments the badge is already in the picture
    for s in SEG:
        if s['type'] == 'v3' and s['t0'] <= t < s['t1']: return cv
    cv = cv.convert('RGBA')
    if kind == 'spin' and lt < 1.25:
        if lt < 0.9:
            p = ease(lt / 0.9); ang = (1 - p) * 4 * math.pi; h = int(lerp(120, 480, ease(lt / 0.35)))
            c = coin(h, n, math.cos(ang))
            if lt < 0.6: cv.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(120 * ease(lt / 0.2) * (1 - ease((lt - 0.4) / 0.2))))))
            cv.alpha_composite(c, (int(W / 2 - c.width / 2), int(H / 2 - c.height / 2 - 60)))
        else:
            p = ease((lt - 0.9) / 0.35); h = int(lerp(480, BH, p)); c = coin(h, n, 1.0)
            cv.alpha_composite(c, (int(lerp(W / 2, BX, p) - c.width / 2), int(lerp(H / 2 - 60, BY, p) - c.height / 2)))
    else:
        b = lt - (1.25 if kind == 'spin' else 0); s = math.cos(math.sin(b * 1.3) * 0.30)
        g = (b % 4.0) / 0.6 if (b % 4.0) < 0.6 else None
        c = coin(BH, n, s, glint=g); bob = 4 * math.sin(b * 2.1)
        cv.alpha_composite(c, (int(BX - c.width / 2), int(BY - c.height / 2 + bob)))
    return cv.convert('RGB')
ZF = sorted(os.listdir(os.path.join(L1, 'grok', 'zeni3'))); _z = {}
def zframe(i):
    i = max(0, min(len(ZF) - 1, i)); f = ZF[i]
    if f not in _z: _z[f] = Image.open(os.path.join(L1, 'grok', 'zeni3', f)).convert('RGB')
    return _z[f]
def v3frame(i):
    p = os.path.join(L1, os.environ.get('V3DIR', 'out6'), f'f{max(0, min(671, i)):04d}.jpg'); return Image.open(p).convert('RGB')
def badge_free(im): return im
def black(): return Image.new('RGB', (W, H), (8, 6, 12))
zcount = {}
for k, s in enumerate(SEG):
    if s['type'] == 'z1': zcount[k] = sum(1 for x in SEG[:k] if x['type'] == 'z1')
# Visual blocks: each segment owns the screen from its start until the next segment starts (no gaps, no black frames; 12-03 v4 fix)
BST = [min([x['t0'] for x in s['shots']] + [s['t0'] - 0.12]) if s['type'] == 'vo' else s['t0'] for s in SEG]
BEND = BST[1:] + [SEG[-1]['t1'] + 0.6]
def frame(t):
    fi = int(round(t * FPS)); cv = None; caps = []
    for k, s in enumerate(SEG):
        if not (BST[k] <= t < BEND[k]): continue
        if s['type'] == 'v3':
            return badge_free(v3frame(int(round((s['src0'] + min(t, s['t1'] - 0.034) - s['t0']) * FPS))))
        if s['type'] == 'fx':
            lt = t - s['t0']; p = lt / max(0.01, s['t1'] - s['t0'])
            if s['kind'] == 'clip':
                z0, z1, cx0, cy0, cx1, cy1 = s['cam']
                cv = cam(clipf(s['clip'], int((s['c0'] + lt * s.get('spd', 1)) * FPS)), lerp(z0, z1, ease(p)), lerp(cx0, cx1, ease(p)), lerp(cy0, cy1, ease(p)))
            else:
                it = s['items'][min(len(s['items']) - 1, int(p * len(s['items'])))]
                src = clipf(it[0], int(it[1] * FPS)) if it[1] is not None else img(it[0])
                cv = rewind_fx(cam(src, 1.0, it[2], .45), fi)
            caps = [c for c in s.get('caps', []) if c['t0'] <= t < c['t1']]; break
        if s['type'] == 'z1':
            lt = max(0, t - s['t0']); v = zcount[k] % 3
            if 'img' in s or 'clip' in s:   # gag shout on the shot that matches the story: quick punch-in + short impact shake
                src = clipf(s['clip'], int((lt + s.get('c0', 0)) * FPS)) if 'clip' in s else img(s['img'])
                z0 = s.get('z', 1.05); cv = cam(src, lerp(z0, z0 * 1.12, ease(lt / 0.25)), s.get('cx', .5), s.get('cy', .4), shake=3 * max(0, 1 - lt * 4), seed=fi)   # v5: less shake (Ryan 12-04)
            else:
                cv = cam(zframe(int(lt * FPS)), [1.04, 1.25, 1.12][v], [.5, .46, .54][v], [.45, .40, .45][v], shake=10 * max(0, 1 - lt * 3), seed=fi)
                if v == 1: cv = cv.transpose(Image.FLIP_LEFT_RIGHT)
            caps = [c for c in s['caps'] if c['t0'] <= t < c['t1']]; break
        if s['type'] == 'vo':
            sh = [x for x in s['shots'] if x['t0'] <= t]; x = sh[-1] if sh else s['shots'][0]
            p = (t - x['t0']) / x.get('pd', max(0.5, x['t1'] - x['t0'])); z0, z1, cx0, cy0, cx1, cy1 = x['cam']   # v4: 'pd' = a faster move inside a continuous shot
            src = clipf(x['clip'], int((t - x['t0'] + x.get('c0', 0)) * FPS)) if 'clip' in x else img(x['img'])
            cv = cam(src, lerp(z0, z1, ease(p)), lerp(cx0, cx1, ease(p)), lerp(cy0, cy1, ease(p)), shake=8 * max(0, 1 - (t - x['t0']) * 4) if x.get('hit') else 0, seed=fi)
            caps = [c for c in s['caps'] if c['t0'] <= t < c['t1']]; break
    if cv is None: cv = black()
    for c in caps[-1:]:
        if c['t0'] <= t < c['t1']: cap(cv, c, t)
    cv = badge_layer(cv, t)
    cv = banner(cv, t)
    return cv
if __name__ == '__main__':
    if sys.argv[1] == '--stills':
        os.makedirs(sys.argv[2], exist_ok=True)
        for s in sys.argv[3:]: frame(float(s)).save(os.path.join(sys.argv[2], f'st_{float(s):07.2f}.jpg'), quality=85)
        sys.exit()
    out = sys.argv[1]; a = float(sys.argv[2]) if len(sys.argv) > 2 else 0; b = float(sys.argv[3]) if len(sys.argv) > 3 else E['dur']
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(int(round(a * FPS)), int(round(b * FPS))):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
