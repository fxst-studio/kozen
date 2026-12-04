# Short 02 "He Paid $1,000 for a $50 Violin" (LF01 level 3, fiddle game, Kozen 19). Same recipe as Short 01 v7:
# cold open = the ending first (Zenibako screaming over the broken violin + "The violin was worth 50 dollars.") -> rewind -> the story, ends on the coin "Heads." (loops).
# Cuts: "You are 19 now ... with stories.", the tell, Mokume, Velvetta. Every shot a different image. Clips: g_* = LF01 Grok clips (24->30 fps motion-interpolated),
# w_* = light local animation of the real LF01 image (Wan 2.2 5B on Ryan's PC); a missing clip falls back to the still with the same framing.
# Run on the Legion from lf01/: python3 short_l3/build_edl_s02.py
import json, copy, os, subprocess, wave
import numpy as np
E = json.load(open('edl_v8.json')); S = E['segments']; SR = 44100
KEEP = {'L3_02': [(0, 0.80), (5.72, None)], 'L3_09': [(2.15, 4.62)]}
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
MODE = {j['id']: j['mode'] for j in json.load(open('short_l3/anim_jobs.json'))}   # P = 9:16 band clip, L = whole 16:9 image
P = [1.0, 1.06, .5, .45, .5, .42]          # portrait clip (already 9:16): slow push-in
# shot specs: (src, anchor word or 'seg', cam [z0 z1 cx0 cy0 cx1 cy1] for the 16:9 still / landscape clip, c0 or None)
# w_ clips: 'P' = 9:16 band of the real image centred on cx (cam P), 'L' = whole image 1280x704 (cam pans like a still)
SH = {
 'L3_01': [('w_3-18', 'seg', [1.0, 1.06, .55, .45, .55, .42]), ('w_3-01', 'ORDERS', [1.0, 1.06, .44, .5, .44, .45])],
 'L3_02': [('w_3-11', 'seg', [1.0, 1.08, .50, .45, .50, .40]), ('w_3-12', 'THIS', [1.0, 1.05, .51, .5, .51, .45])],
 'L3_03': [('3-14', 'seg', [1.05, 1.05, .22, .55, .60, .55]), ('w_3-02', '"I\'LL', [1.0, 1.0, .74, .45, .42, .45])],
 'L3_04': [('w_3-03', 'seg', [1.0, 1.08, .45, .45, .45, .38]), ('3-16', 'A', [1.05, 1.12, .40, .45, .60, .42])],
 'L3_05': [('g_3-04', 'seg', [1.0, 1.06, .52, .5, .52, .45], 0.2), ('w_3-17', 'ZENIBAKO', [1.0, 1.0, .26, .45, .68, .45])],
 'L3_06': [('w_3-15', 'seg', [1.0, 1.0, .30, .45, .45, .45]), ('w_3-05', 'ZENIBAKO', [1.0, 1.08, .34, .40, .34, .36]), ('w_3-06', 'HE', [1.0, 1.0, .40, .45, .66, .45])],
 'L3_07': [('g_3-19', 'seg', [1.0, 1.08, .45, .45, .45, .40], 0.3)],
 'L3_08': [('w_3-20', 'seg', [1.0, 1.06, .40, .45, .40, .40]), ('w_3-07', 'IT', [1.0, 1.10, .50, .50, .50, .50])],
 'L3_09': [('w_3-22', 'seg', [1.0, 1.08, .36, .45, .36, .40])],
}
Z1 = dict(src='w_3-08', z=1.15, cx=.56, cy=.35)    # "HELLO?! HELLO?!": Zenibako's panicked face (3-08), quick punch-in
T_STORY = 2.62
def shot(src, t, cm, c0=None):
    x = {'t0': t, 'cam': cm}
    if src in CLIPS: x['clip'] = src; x['c0'] = c0 or 0.0
    else: x['img'] = src.split('_', 1)[1] if src[:2] in ('w_', 'g_') else src
    if src.startswith('w_'):
        x['w'] = src[2:]
        if src in CLIPS and MODE.get(src[2:]) == 'P': x['cam'] = [cm[0], cm[1], .5, cm[3], .5, cm[5]]   # 9:16 clip: centred
    return x
out = []; cur = None; prevF1 = None
for k in range(33, 43):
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
        s.update(z=Z1['z'], cx=(.5 if s.get('clip') and MODE.get(Z1['src'][2:]) == 'P' else Z1['cx']), cy=Z1['cy'], audio='z_l3')
        s['caps'] = [{'t0': T0 + 0.02, 't1': T0 + 1.1, 'words': ['HELLO?!'], 'gold': ['HELLO?!']}, {'t0': T0 + 1.1, 't1': T0 + 2.2, 'words': ['HELLO?!'], 'gold': ['HELLO?!']}]
        cur = T0 + 2.26
    prevF1 = F1
    out.append(s)
dur = round(out[-1]['t1'] + 0.45, 3)
out[-1]['caps'][-1]['t1'] = dur; out[-1]['t1'] = dur + 0.1; out[-1]['shots'][-1]['t1'] = dur + 0.7
# cold open: Zenibako screams over the broken violin (Grok clip 3-21) + narrator "The violin was worth 50 dollars." from 0.1 s, then rewind
a9 = rd(os.path.join('voice_t2', 'L3_09.wav'))[:int(2.0 * SR)].copy(); n = int(0.05 * SR); a9[-n:] *= np.linspace(1, 0, n)
wr(os.path.join('voice_short', 'L3_09o.wav'), a9)
c9 = copy.deepcopy(S[42]['caps'][0]); VT = 0.10
c9['wt'] = [w - S[42]['t0'] + VT for w in c9['wt']]; c9['t0'] = 0.0; c9['wt'][0] = 0.0
OPEN_T1, RW_T1 = 2.17, 2.62
c9['t1'] = OPEN_T1
oc = 'g_3-21' if 'g_3-21' in CLIPS else None
pre = [
 dict({'type': 'fx', 'kind': 'clip', 't0': 0.0, 't1': OPEN_T1, 'cam': [1.0, 1.06, .5, .45, .5, .42], 'voice': 'L3_09o', 'vt': VT, 'caps': [c9]},
      **({'clip': oc, 'c0': 0.0, 'spd': 0.6} if oc else {'img': '3-21'})),
 {'type': 'fx', 'kind': 'rewind', 't0': OPEN_T1, 't1': RW_T1,
  'items': [['3-22', None, .36], ['3-08', None, .56], ['3-07', None, .5], ['3-20', None, .4], ['3-06', None, .5], ['3-05', None, .34], ['3-17', None, .5], ['3-03', None, .45], ['3-18', None, .55]]},
]
out = pre + out
def word_t(seg_id, txt):
    for s in out:
        if s.get('id') == seg_id:
            for c in s['caps']:
                for w, t in zip(c['words'], c['wt']):
                    if w.startswith(txt): return t
    raise KeyError(seg_id + txt)
zt = [s['t0'] for s in out if s['type'] == 'z1'][0]
sfx = [[0.02, 'stamp_thud', 0.2], [word_t('L3_06', 'THOUSAND') - 0.05, 'cash_count', 0.14], [word_t('L3_08', 'RINGS') - 0.1, 'phone_ring', 0.16],
       [word_t('L3_09', 'FLIP') - 0.05, 'coin_flip', 0.22]]
json.dump({'dur': dur, 'segments': out, 'badge': [], 'sfx': sfx, 'hook_t1': 0, 'music_gap': [OPEN_T1, RW_T1], 'music_off': 0.0, 'music': 'a_sly'},
          open('short_l3/edl_s02.json', 'w'), indent=0)
print('dur', dur)
for s in out:
    print(s['type'], s.get('id', s.get('kind')), round(s['t0'], 2), round(s['t1'], 2), [(x.get('clip', x.get('img')), round(x['t0'], 2), round(x['t1'] - x['t0'], 2)) for x in s.get('shots', [])], s.get('clip', s.get('img', '')))
    for c in s.get('caps', []): print('    ', round(c['t0'], 2), round(c['t1'], 2), ' '.join(c['words']))
print(sfx)
