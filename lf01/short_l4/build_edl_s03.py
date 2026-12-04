# Short 03 "He Bought a Box That Prints Money" (LF01 level 4, money box, Kozen 22). Same recipe as Short 01 v7 / Short 02:
# cold open = the ending first (Zenibako in the blank-paper storm, 4-07 Grok clip: "...and the box prints blank paper." + "BLANK PAPER?!") -> rewind -> the story,
# ends on the lesson "If a machine could really make money, nobody would sell it." (loops into "and the box prints blank paper").
# Cuts: "You are 22,", "Remember that name. He comes back.", "The tell.", Mokume. Every shot a different image.
# Run on the Legion from lf01/: python3 short_l4/build_edl_s03.py
import json, copy, os, subprocess, wave
import numpy as np
E = json.load(open('edl_v8.json')); S = E['segments']; SR = 44100
KEEP = {'L4_02': [(1.45, None)], 'L4_05': [(0, 5.55)], 'L4_06': [(0, 4.45)], 'L4_07': [(0.85, None)]}
def rd(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
def wr(p, a):
    with wave.open(p, 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
def mapu(u, keeps):
    acc = 0.0
    for a, b in keeps:
        if u <= b: return acc + max(0.0, u - a)
        acc += b - a
    return acc
def inkeep(u, keeps): return any(a - 0.06 <= u <= b for a, b in keeps)
CLIPS = set(os.listdir(os.path.join('grok', 'fr')))
MODE = {j['id']: j['mode'] for j in json.load(open('short_l4/anim_jobs.json'))}   # P = 9:16 band clip, L = whole 16:9 image
P = [1.0, 1.06, .5, .45, .5, .42]          # portrait clip (already 9:16): slow push-in
# shot specs: (src, anchor word or 'seg', cam [z0 z1 cx0 cy0 cx1 cy1] for the 16:9 still / landscape clip, c0 or None)
# w_ clips: 'P' = 9:16 band of the real image centred on cx (cam P), 'L' = whole image 1280x704 (cam pans like a still)
SH = {
 'L4_01': [('w_4-01', 'seg', [1.0, 1.06, .64, .5, .64, .55]), ('w_4-10', 'PUT', [1.0, 1.0, .35, .5, .58, .5]), ('w_4-12', 'WAIT', [1.0, 1.06, .74, .5, .74, .45]),
           ('g_4-15', 'AND', [1.0, 1.06, .56, .5, .56, .55], 1.0)],
 'L4_02': [('w_4-02', 'seg', [1.0, 1.0, .30, .45, .62, .45]), ('g_4-11', 'NEVER', [1.0, 1.06, .5, .45, .5, .40], 0.3)],
 'L4_03': [('w_4-03', 'seg', [1.0, 1.0, .25, .45, .60, .45]), ('g_4-04', 'SIX', [1.0, 1.06, .5, .45, .5, .40], 0.3)],
 'L4_04': [('w_4-05', 'seg', [1.0, 1.1, .68, .6, .68, .6])],
 'L4_05': [('w_4-06', 'seg', [1.0, 1.0, .30, .45, .62, .45]), ('w_4-16', 'THEN', [1.0, 1.08, .62, .5, .62, .5])],
 'L4_06': [('w_4-13', 'seg', [1.0, 1.06, .30, .5, .30, .5])],
 'L4_07': [('w_4-14', 'seg', [1.0, 1.1, .50, .5, .50, .5])],
}
T_STORY = 3.55
def shot(src, t, cm, c0=None):
    x = {'t0': t, 'cam': cm}
    if src in CLIPS: x['clip'] = src; x['c0'] = c0 or 0.0
    else: x['img'] = src.split('_', 1)[1] if src[:2] in ('w_', 'g_') else src
    if src.startswith('w_'):
        x['w'] = src[2:]
        if src in CLIPS and MODE.get(src[2:]) == 'P': x['cam'] = [cm[0], cm[1], .5, cm[3], .5, cm[5]]   # 9:16 clip: centred
    return x
out = []; cur = None; prevF1 = None
for k in [47, 48, 49, 50, 51, 53, 54]:
    s = copy.deepcopy(S[k]); F0, F1 = s['t0'], s['t1']
    gap = 0 if prevF1 is None else min(0.22, F0 - prevF1)
    if s['type'] == 'vo':
        a = rd(os.path.join('voice_t2', s['id'] + '.wav')); D = len(a) / SR
        keeps = [(x, D if y is None else y) for x, y in KEEP.get(s['id'], [(0, None)])]
        parts = []
        for x, y in keeps:
            p = a[int(x * SR):int(y * SR)].copy(); n = int(0.008 * SR); p[:n] *= np.linspace(0, 1, n); p[-n:] *= np.linspace(1, 0, n); parts.append(p)
        wr(os.path.join('voice_short', s['id'] + '.wav'), np.concatenate(parts))
        L = sum(y - x for x, y in keeps)
        if gap > 0.5: gap = 0.2
        T0 = T_STORY if cur is None else cur + gap
        caps = []
        for c in s.get('caps', []):
            wt = c.get('wt', [c['t0']] * len(c['words']))
            kw = [(w, t) for w, t in zip(c['words'], wt) if inkeep(t - F0, keeps)]
            if not kw: continue
            c['words'] = [w for w, _ in kw]; c['gold'] = [g for g in c.get('gold', []) if g in c['words']]
            c['wt'] = [T0 + mapu(t - F0, keeps) for _, t in kw]; c['t0'] = c['wt'][0]; c['t1'] = T0 + mapu(c['t1'] - F0, keeps)
            caps.append(c)
        for c, n in zip(caps, caps[1:]): c['t1'] = min(max(c['t1'], c['t0'] + 0.3), n['t0'])
        if caps: caps[-1]['t1'] = max(caps[-1]['t1'], caps[-1]['t0'] + 0.4)
        shots = []
        for spec in SH[s['id']]:
            src, anc, cm = spec[:3]; c0 = spec[3] if len(spec) > 3 else None
            if anc == 'seg': t = T0 - 0.12
            else: t = [wt for c in caps for w, wt in zip(c['words'], c['wt']) if w == anc][0] - 0.05
            shots.append(shot(src, t, cm, c0))
        for x, n in zip(shots, shots[1:]): x['t1'] = n['t0']
        shots[-1]['t1'] = T0 + L
        s.update(t0=T0, t1=T0 + L, shots=shots, caps=caps); cur = T0 + L
    elif s['type'] == 'z1':
        T0 = cur + gap; s['t0'] = T0; s['t1'] = T0 + 2.26
        for kk in ('clip', 'c0', 'img'): s.pop(kk, None)
        if Z1['src'] in CLIPS: s['clip'] = Z1['src']; s['c0'] = 0.0
        else: s['img'] = Z1['src'][2:]
        s.update(z=Z1['z'], cx=Z1['cx'], cy=Z1['cy'], audio='z_l3')
        s['caps'] = [{'t0': T0 + 0.02, 't1': T0 + 1.1, 'words': ['HELLO?!'], 'gold': ['HELLO?!']}, {'t0': T0 + 1.1, 't1': T0 + 2.2, 'words': ['HELLO?!'], 'gold': ['HELLO?!']}]
        cur = T0 + 2.26
    prevF1 = F1
    out.append(s)
dur = round(out[-1]['t1'] + 0.45, 3)
out[-1]['caps'][-1]['t1'] = dur; out[-1]['t1'] = dur + 0.1; out[-1]['shots'][-1]['t1'] = dur + 0.7
# cold open on the 4-07 Grok clip: narrator "and the box prints blank paper." from 0.1 s, then Zenibako "BLANK PAPER?!" on the same continuous clip, then rewind
a5 = rd(os.path.join('voice_t2', 'L4_05.wav'))[int(5.68 * SR):].copy(); n = int(0.01 * SR); a5[:n] *= np.linspace(0, 1, n)
wr(os.path.join('voice_short', 'L4_05o.wav'), a5)
c5 = copy.deepcopy(S[51]['caps'][3]); VT = 0.10
c5['wt'] = [w - S[51]['t0'] - 5.68 + VT for w in c5['wt']]; c5['t0'] = 0.0; c5['wt'][0] = 0.0; c5['gold'] = ['BLANK']
OPEN_T1 = 1.62; Z_T1 = OPEN_T1 + 1.45; RW_T1 = Z_T1 + 0.45
c5['t1'] = OPEN_T1
oc = 'g_4-07' if 'g_4-07' in CLIPS else None
pre = [
 dict({'type': 'fx', 'kind': 'clip', 't0': 0.0, 't1': OPEN_T1, 'cam': [1.0, 1.04, .5, .45, .5, .42], 'voice': 'L4_05o', 'vt': VT, 'caps': [c5]},
      **({'clip': oc, 'c0': 0.5} if oc else {'img': '4-07'})),
 dict({'type': 'z1', 't0': OPEN_T1, 't1': Z_T1, 'z': 1.04 * 1.0, 'cx': .5, 'cy': .42, 'audio': 'z_l4',
       'caps': [{'t0': OPEN_T1 + 0.02, 't1': Z_T1, 'words': ['BLANK', 'PAPER?!'], 'gold': ['PAPER?!']}]},
      **({'clip': oc, 'c0': 0.5 + OPEN_T1} if oc else {'img': '4-07'})),
 {'type': 'fx', 'kind': 'rewind', 't0': Z_T1, 't1': RW_T1,
  'items': [['4-14', None, .5], ['4-13', None, .3], ['4-16', None, .62], ['4-06', None, .5], ['4-05', None, .68], ['4-03', None, .5], ['4-02', None, .5], ['4-12', None, .74], ['4-01', None, .64]]},
]
out = pre + out
def word_t(seg_id, txt):
    for s in out:
        if s.get('id') == seg_id:
            for c in s['caps']:
                for w, t in zip(c['words'], c['wt']):
                    if w.startswith(txt): return t
    raise KeyError(seg_id + txt)
sfx = [[0.02, 'paper_rustle', 0.2], [word_t('L4_01', 'PUT') - 0.05, 'bill_slide', 0.16], [word_t('L4_03', 'TWO') - 0.05, 'cash_count', 0.14],
       [word_t('L4_05', '50,000') - 0.05, 'cash_count', 0.12]]
json.dump({'dur': dur, 'segments': out, 'badge': [], 'sfx': sfx, 'hook_t1': 0, 'music_gap': [Z_T1, RW_T1], 'music_off': 12.48, 'music': 'b_heist'},
          open('short_l4/edl_s03.json', 'w'), indent=0)
print('dur', dur)
for s in out:
    print(s['type'], s.get('id', s.get('kind')), round(s['t0'], 2), round(s['t1'], 2), [(x.get('clip', x.get('img')), round(x['t0'], 2), round(x['t1'] - x['t0'], 2)) for x in s.get('shots', [])], s.get('clip', s.get('img', '')))
    for c in s.get('caps', []): print('    ', round(c['t0'], 2), round(c['t1'], 2), ' '.join(c['words']))
print(sfx)
