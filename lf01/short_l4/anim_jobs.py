# Light local animation for Short 03 (copy of short_l3/anim_jobs.py): crop the REAL LF01 image (no outpainting, no new pixels), write Wan inputs + jobs.json.
# P = 9:16 band of the 1376x768 original centred on cx -> 704x1280 ; L = whole image -> 1280x704 (the edit pans inside it).
import json
from PIL import Image
STYLE = ("2D Japanese anime, hand-drawn cel animation, exactly the same drawing, art style, colors and lighting as the first frame. "
         "Very subtle, slow, natural motion only. Same faces and same characters throughout. One continuous shot, static camera, no text. ")
J = [  # id, mode, cx, seconds, motion
 ('4-01', 'P', .64, 3.2, 'Warm sunlight comes through the window, dust particles float slowly in the light above the mahogany box with brass dials on the red velvet cloth, the curtain sways gently.'),
 ('4-10', 'L', .5, 2.0, 'A green dollar bill slowly slides into the brass slot of the mahogany box, warm light gleams on the brass knob.'),
 ('4-12', 'P', .74, 2.0, 'The clock hands spin fast in a blur, time racing by, the lamp light flickers softly.'),
 ('4-02', 'L', .5, 4.0, 'The old woman in purple fur slowly fans herself with a black fan and smiles, the young man in the white suit listens and smiles, warm lamp light flickers.'),
 ('4-03', 'L', .5, 4.1, 'The bald old man in the gold suit with one monocle pushes a green dollar bill into the slot of the wooden box, the young man in the white jacket watches with arms crossed and smiles.'),
 ('4-05', 'P', .68, 3.9, 'Inside the cut-away mahogany box the brass gears turn slowly next to hidden stacks of dollar bills, sunlight from the window, dust floats.'),
 ('4-06', 'L', .5, 4.5, 'The bald old man in the gold suit with one monocle and the young man in the white suit shake hands firmly, golden light, the open briefcase full of cash in front of them.'),
 ('4-16', 'P', .62, 2.0, 'Inside the empty wooden box lies a stack of blank white paper, dust floats slowly in a beam of light, the brass gears are still.'),
 ('4-13', 'P', .27, 5.0, 'A man in a long coat and bowler hat walks slowly away down a wet cobblestone street carrying a wooden box, sepia golden light, an old 1920s car is parked.'),
 ('4-14', 'P', .50, 4.8, 'Two hands slowly lift the lid of the wooden box, inside lies a handwritten note on red velvet, warm lamp light.'),
]
jobs = []
for i, mode, cx, sec, motion in J:
    im = Image.open(f'img/lf01_{i}.png').convert('RGB'); W, H = im.size
    if mode == 'P':
        bw = round(H * 704 / 1280); x0 = min(max(round(cx * W - bw / 2), 0), W - bw)
        out = im.crop((x0, 0, x0 + bw, H)).resize((704, 1280), Image.LANCZOS)
    else:
        s = 1280 / W; im2 = im.resize((1280, round(H * s)), Image.LANCZOS); t = (im2.height - 704) // 2
        out = im2.crop((0, t, 1280, t + 704))
    out.save(f'short_l4/anim_in/{i}.png')
    n = int(round(sec * 24)) + 1; n += (-(n - 1)) % 4
    jobs.append({'id': i, 'mode': mode, 'w': out.width, 'h': out.height, 'frames': n, 'seed': 4400 + len(jobs), 'prompt': STYLE + motion})
json.dump(jobs, open('short_l4/anim_jobs.json', 'w'), indent=1)
print(len(jobs), sum(j['frames'] for j in jobs))
# preview sheet of the inputs
th = 400; row = Image.new('RGB', (1, 1)); tiles = []
for j in jobs:
    t = Image.open(f"short_l4/anim_in/{j['id']}.png"); t = t.resize((round(t.width * th / t.height), th)); tiles.append(t)
Wt = 1900; x = y = 0; rows = [[]]
for t in tiles:
    if x + t.width > Wt: rows.append([]); x = 0
    rows[-1].append(t); x += t.width + 6
sh = Image.new('RGB', (Wt, len(rows) * (th + 6)), (20, 20, 20))
for r, rr in enumerate(rows):
    x = 0
    for t in rr: sh.paste(t, (x, r * (th + 6))); x += t.width + 6
sh.save('short_l4/anim_in_sheet.jpg', quality=80)
