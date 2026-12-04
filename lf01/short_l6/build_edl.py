# Short "Selling a tower you don't own" = LF01 Level 6 (segments 72-82), "the tell" (78) removed, ends on "You've sold a tower." (loops to the first line)
import json, copy, os, subprocess
E = json.load(open('edl_v8.json')); S = E['segments']
A = 362.11; CUT0, CUT1 = 402.94, 407.09; GAP = CUT1 - CUT0
def m(t): return t - A if t < CUT0 else t - A - GAP
# vertical framing per image (cx for a 9:16 window): [z0, z1, cx0, cy0, cx1, cy1]
V = {'6-19': [1.0, 1.06, .5, .45, .5, .42], '6-09': [1.28, 1.34, .6, .4, .6, .4], '6-10': [1.0, 1.05, .5, .5, .5, .5],
     '6-11': [1.0, 1.0, .62, .5, .62, .5], '6-12': [1.0, 1.04, .48, .45, .48, .42], '6-04': [1.0, 1.0, .42, .45, .42, .45],
     '6-13': [1.0, 1.0, .3, .45, .68, .45], '6-06': [1.0, 1.04, .6, .45, .6, .45], '6-05': [1.0, 1.04, .47, .5, .47, .5],
     '6-15': [1.0, 1.04, .32, .5, .32, .5], '6-08': [1.0, 1.04, .6, .45, .6, .45], '6-17': [1.0, 1.0, .45, .45, .45, .45],
     '6-18': [1.0, 1.0, .34, .5, .45, .5], '6-16': [1.0, 1.0, .62, .45, .62, .45]}
SPECIAL = {(73, 0): [1.0, 1.0, .58, .45, .58, .45], (73, 3): [1.0, 1.0, .22, .5, .76, .5],
           (77, 0): [1.0, 1.04, .72, .5, .72, .5], (77, 1): [1.3, 1.36, .72, .4, .72, .4], (77, 2): [1.0, 1.04, .32, .5, .32, .5],
           (79, 0): [1.0, 1.0, .22, .5, .62, .5], (81, 0): [1.15, 1.15, .62, .45, .62, .45]}
out = []
for k in range(72, 83):
    if k == 78: continue
    s = copy.deepcopy(S[k])
    for key in ('t0', 't1'): s[key] = m(s[key])
    for j, x in enumerate(s.get('shots', [])):
        x['t0'], x['t1'] = m(x['t0']), m(x['t1']); x['cam'] = SPECIAL.get((k, j), V.get(x.get('img'), x['cam'])); x.pop('hit', None)
    if s['type'] == 'z1': s['cx'] = .62; s['z'] = 1.0
    caps = s.get('caps', [])
    if k == 82: caps = caps[:1]
    for c in caps:
        c['t0'], c['t1'] = m(c['t0']), m(c['t1'])
        if 'wt' in c: c['wt'] = [m(w) for w in c['wt']]
    s['caps'] = caps
    out.append(s)
end_voice = out[-1]['caps'][-1]['t1']
# trim L6_11 after "You've sold a tower."
src = os.path.join('voice_t2', 'L6_11.wav'); keep = 58.74 - out[-1]['t0']   # v2: STT puts the end of 'tower.' at 58.68; the old cut let 'Ne-' (next word) through
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-t', f'{keep:.3f}', '-af', f'afade=t=out:st={keep-0.04:.3f}:d=0.04', os.path.join('voice_short', 'L6_11.wav')], check=True)
for s in out:
    if s['type'] == 'vo' and s['id'] != 'L6_11':
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join('voice_t2', s['id'] + '.wav'), '-c', 'copy', os.path.join('voice_short', s['id'] + '.wav')], check=True)
dur = 59.25
out[-1]['caps'][-1]['t1'] = dur; out[-1]['t1'] = dur + 0.1; out[-1]['shots'][-1]['t1'] = dur + 0.7   # no black frame at the end (loop)
for s in out:
    if s['type'] == 'z1':
        for c in s['caps']:
            c['t0'] += 0.46
            if c.get('wt'): c['wt'] = [w + 0.46 for w in c['wt']]
            else: c.pop('wt', None)
    if s.get('id') == 'L6_04':   # v2: a hard cut instead of a pan through two half faces
        x = s['shots'][0]; tc = s['caps'][1]['t0'] - 0.05
        s['shots'] = [dict(x, t1=tc, cam=[1.0, 1.03, .3, .45, .3, .45]), dict(x, t0=tc, cam=[1.03, 1.0, .68, .45, .68, .45])]

sfx = [[m(t), n, g] for t, n, g in E['sfx'] if A <= t < 425 and not (CUT0 <= t < CUT1)]
# v2 hook (Ryan 12-04 "l'accroche assez?"): open on the shock, Zenibako in tears at the tower whispering "...my money", then the story
OFF = 1.5
for s in out:
    s['t0'] += OFF; s['t1'] += OFF
    for x in s.get('shots', []):
        x['t0'] += OFF; x['t1'] += OFF
        if x.get('img') == '6-09': x['img'] = '6-19'; x['cam'] = [1.55, 1.65, .5, .55, .5, .55]   # no dark gears shot in the first seconds
    for c in s.get('caps', []):
        c['t0'] += OFF; c['t1'] += OFF
        if c.get('wt'): c['wt'] = [w + OFF for w in c['wt']]
sfx = [[t + OFF, n, g] for t, n, g in sfx] + [[0.02, 'stamp_thud', 0.22]]
dur = round(dur + OFF, 3)
out.insert(0, {'type': 'z1', 't0': 0.0, 't1': 1.36, 'img': '6-16', 'z': 1.0, 'cx': .62, 'cy': .45, 'audio': 'z_l6', 'caps': []})
json.dump({'dur': dur, 'segments': out, 'badge': [], 'sfx': sfx}, open('short_l6/edl_short.json', 'w'), indent=0)
print('dur', dur, 'segs', len(out), 'sfx', sfx)
for s in out: print(s['type'], s.get('id'), round(s['t0'], 2), round(s['t1'], 2), [(x.get('img'), round(x['t0'], 2)) for x in s.get('shots', [])])
