# Short 01 v7 (Ryan 12-04 'la transition a fake letter et 0:08-0:09 est buggy'): clips motion-interpolated 24->30 fps (b_<id>, no more judder), 6-10 stamp starts in its calm part (c0 1.6).
# Short 01 v6 (Ryan 12-04 "quasiment tout en animation"): v5 timing and audio, every still replaced by its animated clip.
# Short 01 v4 (Ryan 12-04 after v3: voice from the first second, music on the beat from 0, a different image in every shot). Based on v3:
# Short 01 v3 (Ryan 12-04): cold open = Kozen flips his coin -> flash of the ending (Zenibako in tears, "...my money") -> rewind -> the story, shortened, ending on the coin (loops).
# Cuts: "You are 31.", "The buyer was too embarrassed to tell the police.", "Mokume reaches the hotel one minute after you check out.", "the tell" (78).
# Tower = 0-03 (the white-and-gold civic tower used everywhere), more punch-ins on beats. Run on the Legion from lf01/: python3 short_l6/build_edl_v3.py
import json, copy, os, subprocess, wave
import numpy as np
E = json.load(open('edl_v8.json')); S = E['segments']; SR = 44100
KEEP = {'L6_02': [(1.20, None)], 'L6_06': [(0, 6.47)], 'L6_10': [(0, 3.25), (6.12, None)], 'L6_11': [(0, 0.93)]}
GAPX = {'L6_08': 0.30}
def rd(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
def wr(p, a):
    with wave.open(p, 'w') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
def mapu(u, keeps):
    if u <= keeps[0][0]: return min(u, 0.0)
    acc = 0.0
    for a, b in keeps:
        if u <= b: return acc + max(0.0, u - a)
        acc += b - a
    return acc
def inkeep(u, keeps): return any(a - 0.06 <= u <= b for a, b in keeps)
# shot specs per segment: (src, anchor, cam, hit, c0) ; anchor 'seg' or (cap index, word index) in the KEPT captions
SH = {   # v6 (Ryan 12-04 "quasiment tout en animation"): every story shot is its own animated clip (a_<id>, 9:16, cut from the same still); a second entry on the same clip continues it (cont), never a cut
 'L6_01': [('b_0-03', 'seg', [1.0, 1.05, .5, .5, .5, .46], 0, 0.0), ('b_6-01', (1, 1), [1.0, 1.05, .5, .5, .5, .5], 0, 0.0), ('b_6-09', (2, 0), [1.0, 1.06, .5, .5, .5, .5], 0, 0.0)],
 'L6_02': [('b_6-10', 'seg', [1.0, 1.04, .5, .5, .5, .5], 0, 1.6), ('b_6-11', (0, 2), [1.0, 1.04, .5, .5, .5, .5], 0, 0.0),
           ('b_6-02', (1, 0), [1.0, 1.06, .5, .5, .45, .45], 0, 0.0), ('b_6-12', (5, 0), [1.0, 1.08, .5, .45, .5, .38], 0, 0.0)],
 'L6_03': [('6-04', 'seg', [1.0, 1.0, .42, .45, .42, .45], 0, 0.0)],
 'L6_04': [('b_6-13', 'seg', [1.0, 1.04, .5, .5, .5, .45], 0, 0.0), ('b_6-13', (1, 0), [1.04, 1.16, .5, .45, .6, .36], 0, 'cont.45')],
 'L6_05': [('b_6-06', 'seg', [1.0, 1.05, .5, .45, .5, .42], 0, 0.0), ('b_6-05', (2, 0), [1.0, 1.1, .5, .5, .5, .56], 0, 0.0)],
 'L6_06': [('b_6-14', 'seg', [1.0, 1.06, .5, .5, .5, .45], 0, 0.0), ('b_6-15', (2, 0), [1.0, 1.05, .5, .5, .5, .5], 0, 0.0)],
 'L6_08': [('b_6-07', 'seg', [1.0, 1.05, .5, .5, .5, .45], 0, 0.0), ('b_6-07', (2, 1), [1.05, 1.12, .5, .45, .5, .38], 0, 'cont.5')],
 'L6_10': [('b_6-08', 'seg', [1.0, 1.06, .5, .45, .5, .42], 0, 0.0),
           ('6-17', (2, 0), [1.0, 1.0, .45, .45, .45, .45], 0, 1.5), ('6-17', (3, 4), [1.0, 1.2, .45, .45, .45, .4], 0, 'cont.25')],
}
CLIPS = set(os.listdir(os.path.join('grok', 'fr')))
T_STORY = 2.92          # first story voice segment starts here (after the cold open)
out = []; cur = None; prevF1 = None
for k in range(72, 83):
    if k in (78, 82): continue   # v4: L6_11 'You've sold a tower.' moves to the first second
    s = copy.deepcopy(S[k]); F0, F1 = s['t0'], s['t1']
    gap = 0 if prevF1 is None else (F0 - prevF1)
    if s['type'] == 'vo':
        gap = GAPX.get(s['id'], gap)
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
            if not inkeep(c['t0'] - F0, keeps): continue
            c['t0'] = T0 + mapu(c['t0'] - F0, keeps); c['t1'] = T0 + mapu(c['t1'] - F0, keeps)
            if 'wt' in c: c['wt'] = [T0 + mapu(w - F0, keeps) for w in c['wt']]
            caps.append(c)
        for c, n in zip(caps, caps[1:]): c['t1'] = min(max(c['t1'], c['t0'] + 0.3), n['t0'])
        if caps: caps[-1]['t1'] = max(caps[-1]['t1'], caps[-1]['t0'] + 0.4)
        shots = []
        for src, anc, cm, hit, c0 in SH[s['id']]:
            t = T0 - 0.12 if anc == 'seg' else (caps[anc[0]]['wt'][anc[1]] if 'wt' in caps[anc[0]] else caps[anc[0]]['t0']) - 0.05
            x = {'t0': t, 'cam': cm, 'img': src.replace('b_', '')}
            # v5 (Ryan 12-04 'un peu moins de secousses'): no impact shake on story cuts; the push-ins stay
            if isinstance(c0, str) and c0.startswith('cont'):
                x['clip'] = src; x['c0'] = shots[-1]['c0'] + (t - shots[-1]['t0']); x['pd'] = float(c0[4:] or 0.5)
            elif isinstance(c0, str) and c0.startswith('pd') and c0 != 'pd*': x['pd'] = float(c0[2:])
            elif c0 is not None and not isinstance(c0, str) and src in CLIPS: x['clip'] = src; x['c0'] = c0
            shots.append(x)
        for x, n in zip(shots, shots[1:]): x['t1'] = n['t0']
        shots[-1]['t1'] = T0 + L
        s.update(t0=T0, t1=T0 + L, shots=shots, caps=caps); cur = T0 + L
    elif s['type'] == 'z1':   # the whisper "...my money" (caption on the voice, v2's +0.46 shift reverted)
        T0 = cur + gap; s['t0'] = T0; s['t1'] = T0 + 1.34
        z7 = [x for o in out if o['type'] == 'vo' for x in o['shots'] if x.get('clip') == 'b_6-07'][0]
        s.update(clip='b_6-07', c0=T0 - z7['t0'], z=1.12, cx=.5, cy=.38, audio='z_l6')   # v6: the 6-07 clip goes on (no cut, no freeze)
        s['caps'] = [{'t0': T0 + 0.02, 't1': T0 + 1.3, 'words': ['...MY', 'MONEY.'], 'gold': ['MONEY.']}]
        cur = T0 + 1.34
    prevF1 = F1
    out.append(s)
dur = round(out[-1]['t1'] + 0.5, 3)
out[-1]['caps'][-1]['t1'] = dur; out[-1]['t1'] = dur + 0.1; out[-1]['shots'][-1]['t1'] = dur + 0.7   # no black frame at the end (loops to the coin flip)
for s in out:
    if s['type'] == 'z1': s['caps'][0]['t1'] = min(s['caps'][0]['t1'], [x for x in out if x['t0'] > s['t0']][0]['t0'])
# cold open (v4): Kozen flips the coin + narrator "You've sold a tower." from 0.1 s, then Zenibako in tears "...my money", rewind
a11 = rd(os.path.join('voice_t2', 'L6_11.wav'))[:int(0.93 * SR)].copy(); n = int(0.04 * SR); a11[-n:] *= np.linspace(1, 0, n)
wr(os.path.join('voice_short', 'L6_11.wav'), a11)
c11 = copy.deepcopy(S[82]['caps'][0]); VT = 0.10
c11['wt'] = [w - S[82]['t0'] + VT for w in c11['wt']]; c11['t0'] = 0.0; c11['wt'][0] = 0.0
OPEN_T1, WH_T1, RW_T1 = 1.45, 2.35, 2.80
c11['t1'] = OPEN_T1
pre = [
 {'type': 'fx', 'kind': 'clip', 't0': 0.0, 't1': OPEN_T1, 'clip': 'open', 'c0': 1.93, 'spd': 1.5, 'cam': [1.0, 1.05, .44, .45, .44, .45],
  'voice': 'L6_11', 'vt': VT, 'caps': [c11]},
 {'type': 'z1', 't0': OPEN_T1, 't1': OPEN_T1 + 1.34, 'clip': '6-16', 'c0': 4.0, 'z': 1.0, 'cx': .57, 'cy': .4, 'audio': 'z_l6',
  'caps': [{'t0': OPEN_T1 + 0.02, 't1': WH_T1, 'words': ['...MY', 'MONEY.'], 'gold': ['MONEY.']}]},
 {'type': 'fx', 'kind': 'rewind', 't0': WH_T1, 't1': RW_T1,
  'items': [['6-17', 2.5, .45], ['6-08', None, .5], ['6-07', None, .62], ['6-15', None, .32], ['6-05', None, .47], ['6-13', None, .68], ['6-04', 1.0, .42], ['6-02', None, .39], ['0-03', None, .49]]},
]
out = pre + out
def word_t(seg_id, txt):
    for s in out:
        if s.get('id') == seg_id:
            for c in s['caps']:
                for w, t in zip(c['words'], c.get('wt', [c['t0']] * len(c['words']))):
                    if w.startswith(txt): return t
    raise KeyError(seg_id + txt)
sfx = [[0.02, 'coin_flip', 0.24], [OPEN_T1, 'stamp_thud', 0.18],
       [word_t('L6_02', 'FAKE') - 0.05, 'stamp_thud', 0.2], [word_t('L6_05', 'SO') - 0.05, 'paper_rustle', 0.16], [word_t('L6_10', 'HEADS') - 0.05, 'coin_flip', 0.22]]
json.dump({'dur': dur, 'segments': out, 'badge': [], 'sfx': sfx, 'hook_t1': 0, 'music_gap': [WH_T1, RW_T1], 'music_off': 12.48}, open('short_l6/edl_short_v7.json', 'w'), indent=0)
print('dur', dur)
for s in out:
    print(s['type'], s.get('id', s.get('kind')), round(s['t0'], 2), round(s['t1'], 2), [(x.get('clip', x.get('img')), round(x['t0'], 2), x.get('c0')) for x in s.get('shots', [])])
    for c in s.get('caps', []): print('    ', round(c['t0'], 2), round(c['t1'], 2), ' '.join(c['words']))
print(sfx)
