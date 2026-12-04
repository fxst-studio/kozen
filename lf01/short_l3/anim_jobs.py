# Light local animation for Short 02: crop the REAL LF01 image (no outpainting, no new pixels), write Wan inputs + jobs.json.
# P = 9:16 band of the 1376x768 original centred on cx -> 704x1280 ; L = whole image -> 1280x704 (the edit pans inside it).
import json
from PIL import Image
STYLE = ("2D Japanese anime, hand-drawn cel animation, exactly the same drawing, art style, colors and lighting as the first frame. "
         "Very subtle, slow, natural motion only. Same faces and same characters throughout. One continuous shot, static camera, no text. ")
J = [  # id, mode, cx, seconds, motion
 ('3-18', 'P', .55, 4.0, 'The tired man in dark sunglasses and a patched brown coat stands in the cafe doorway and breathes slowly, his coat sways a little, rain falls outside the window behind him.'),
 ('3-01', 'P', .36, 3.0, 'The big man in sunglasses lifts the spoon of soup slowly to his mouth, steam rises gently from the bowl.'),
 ('3-11', 'P', .50, 2.0, 'The man in sunglasses sits on the stool and shifts awkwardly, his shoulders sink, people in the cafe move softly in the background.'),
 ('3-12', 'P', .51, 2.3, 'The young man in the white jacket leans against the wall outside the cafe at night and watches, his hair moves in the wind, rain falls and neon lights shimmer on the wet street.'),
 ('3-02', 'L', .5, 5.0, 'The bald old man in the gold suit with one monocle holds out a bread roll, steam rises from the bread, the sad man in sunglasses lowers his head slowly, rain runs down the window.'),
 ('3-03', 'P', .42, 5.0, 'The young man with glasses and a patterned scarf holds up a white card and smiles, the ends of his scarf sway gently, warm cafe light.'),
 ('3-17', 'L', .5, 3.4, 'The young man in the white jacket slides the white business card across the counter, the bald old man in the gold suit with one monocle raises his eyebrows, rain on the window.'),
 ('3-15', 'L', .5, 2.4, 'The man in the brown coat slowly takes the violin from the bald old man in the gold suit, rain falls outside.'),
 ('3-05', 'P', .42, 2.4, 'The bald old man with one monocle looks at the white card and slowly grins, his mustache lifts, rain falls outside the window.'),
 ('3-06', 'L', .5, 2.3, 'The bald old man in the gold suit with one monocle hands a thick stack of dollar bills to the man in sunglasses, a tear rolls down the man\'s cheek.'),
 ('3-20', 'L', .5, 2.2, 'The bald old man with one monocle holds the old telephone receiver to his ear and waits, smiling, holding a white card, rain on the window.'),
 ('3-07', 'P', .50, 2.0, 'Rain pours on an empty glass phone booth on a neon-lit street at night, the phone hangs inside, neon signs flicker, puddles ripple.'),
 ('3-08', 'P', .50, 2.6, 'The bald old man in the gold suit with one monocle stares in panic with his mouth open, clutching the old violin, his mustache trembles, sunset sky outside.'),
 ('3-22', 'L', .5, 4.5, 'The young man in the white jacket and patterned scarf walks in the rain at night and smiles, his hair and scarf move in the wind, neon lights reflect on the wet street.'),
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
    out.save(f'short_l3/anim_in/{i}.png')
    n = int(round(sec * 24)) + 1; n += (-(n - 1)) % 4
    jobs.append({'id': i, 'mode': mode, 'w': out.width, 'h': out.height, 'frames': n, 'seed': 4300 + len(jobs), 'prompt': STYLE + motion})
json.dump(jobs, open('short_l3/anim_jobs.json', 'w'), indent=1)
print(len(jobs), sum(j['frames'] for j in jobs))
# preview sheet of the inputs
th = 400; row = Image.new('RGB', (1, 1)); tiles = []
for j in jobs:
    t = Image.open(f"short_l3/anim_in/{j['id']}.png"); t = t.resize((round(t.width * th / t.height), th)); tiles.append(t)
Wt = 1900; x = y = 0; rows = [[]]
for t in tiles:
    if x + t.width > Wt: rows.append([]); x = 0
    rows[-1].append(t); x += t.width + 6
sh = Image.new('RGB', (Wt, len(rows) * (th + 6)), (20, 20, 20))
for r, rr in enumerate(rows):
    x = 0
    for t in rr: sh.paste(t, (x, r * (th + 6))); x += t.width + 6
sh.save('short_l3/anim_in_sheet.jpg', quality=80)
