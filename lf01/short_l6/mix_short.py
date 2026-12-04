# LF01 audio: voice from edl.json + 4 music beds (vidIQ, royalty-free) ducked under the voice + synthesized SFX -> mix.wav (-14 LUFS)
# Runs on the Legion: python3 mix_lf01.py   (needs voice_t/*.wav, music/*.mp3, ../level1v2/audio/*_t.wav)
import os, json, subprocess, wave, numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L1 = os.path.join(HERE, '..', 'level1v2'); SR = 44100
E = json.load(open(os.path.join(HERE, os.environ.get('EDL', 'short_l6/edl_short.json')))); VD = os.environ.get('VDIR', 'voice_short'); N = int((E['dur'] + 1) * SR)
def rd(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
voice = np.zeros(N, np.float32)
def put(buf, a, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(a)); buf[i:j] += a[:j - i] * g
for s in E['segments']:
    if s['type'] == 'vo': put(voice, rd(os.path.join(HERE, VD, s['id'] + '.wav')), s['t0'])
    elif s['type'] == 'z1':   # each level shouts its own line (recipe 27); loudness matched to the Level 1 shout
        ref = rd(os.path.join(L1, 'audio', 'z1_t.wav')); a = rd(os.path.join(HERE, 'voice_t', s['audio'] + '.wav')) if 'audio' in s else ref
        a = a * (np.sqrt(np.mean(ref ** 2)) / max(1e-6, np.sqrt(np.mean(a ** 2)))); put(voice, a, s['t0'])
    elif s['type'] == 'v3':
        for k, t in s['audio']: put(voice, rd(os.path.join(HERE, 'voice_fix', k + '_t.wav') if os.path.exists(os.path.join(HERE, 'voice_fix', k + '_t.wav')) else os.path.join(L1, 'audio', k + '_t.wav')), t)
# music sections by level-title times
T = {b[1]: b[0] for b in E['badge'] if b[2] == 'spin'}
BIG = E['dur'] + 1
cuts = [0, BIG + 3]
music = np.zeros(N, np.float32)
for k, name in enumerate(['b_heist']):
    m = rd(os.path.join(HERE, 'music', name + '.mp3')); a, b = int(cuts[k] * SR), int(cuts[k + 1] * SR) + 2 * SR
    b = min(b, N); L = b - a
    if L <= 2 * SR: continue
    seg = np.tile(m, L // len(m) + 1)[:L]
    f = np.ones(L, np.float32); fi = 2 * SR; f[:fi] = np.linspace(0, 1, fi) if k else 1; f[-fi:] = np.minimum(f[-fi:], np.linspace(1, 0, fi))
    music[a:b] += seg * f
# duck: envelope of voice
env = np.convolve(np.abs(voice), np.ones(SR // 10) / (SR // 10), 'same'); env = np.clip(env / 0.03, 0, 1)
_h = SR // 100; _e = env[:len(env) // _h * _h].reshape(-1, _h).max(1); _p = np.pad(_e, 30, mode='edge')
_e = np.lib.stride_tricks.sliding_window_view(_p, 61).max(1); env = np.repeat(_e, _h); env = np.pad(env, (0, N - len(env)), mode='edge')   # hold the duck through short gaps between sentences (no pumping)
env = np.convolve(env, np.ones(SR // 3) / (SR // 3), 'same')
gain = 2.0 * (0.11 - 0.065 * env)   # Short v2: music +6 dB (was 22 dB under the voice)   # 12-03 v4: like the references ('clearly audible but low'): ~22 dB under the voice, ~16 dB in real pauses
# v3 segment: same bed continues (v3 audio rebuilt without its old music)
mix = voice + music * gain
# SFX: whoosh + coin ring at every level card
rng = np.random.default_rng(1)
def whoosh(d=0.7):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32); t = np.linspace(0, 1, n)
    y = np.convolve(x, np.ones(30) / 30, 'same') * np.sin(np.pi * t) ** 2; return y * 0.5
def ring(d=1.2):
    n = int(d * SR); t = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * f * t) * a for f, a in [(2093, .5), (3136, .3), (4186, .2), (5274, .1)]) * np.exp(-t * 4)
    return (y * 0.35).astype(np.float32)
for b in E['badge']:
    if b[2] == 'spin': put(mix, whoosh(), b[0] - 0.1); put(mix, ring(), b[0] + 0.85)
    else: put(mix, ring(0.8) * 0.6, b[0] - 0.1)
# recipe 29: 3-5 quiet SFX per minute on visible actions (ElevenLabs sound effects in sfx/)
for t, name, g in E.get('sfx', []):
    put(mix, rd(os.path.join(HERE, 'sfx', name + '.mp3')), t, g)
out = os.path.join(HERE, 'short_l6', 'mix_raw.wav')
with wave.open(out, 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
import re
r = subprocess.run(['ffmpeg', '-i', out, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', r).group(0))
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', out, '-af', af, '-ar', '48000', '-ac', '2', os.path.join(HERE, 'short_l6', 'mix_short.wav')])
print('mix ok', E['dur'])
