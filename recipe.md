# Kozen Flip: production recipe (the one page to follow)

Approved model: **Level 1 v2** ("J'adore… on a notre ligne directrice", Ryan, 2026-12-03 05:42Z). Level 1 v3 is the real Level 1 of the long video LF01 "Every Level of a Con Artist". Code and assets: `/mnt/project-files/anime-test/level1v2/` (render3.py, coin.py). Legion copy: `Desktop\Kozen\level1v2`.

## 1. Format
- Long video in 16:9 (1920x1080, 30 fps), cut into Shorts later.
- Second-person narration ("you"), one level per chapter. Each level is a short story: setup, trick, payoff, then the catch that leads to the next level.
- Pace: one new image or a new movement at least every 2 to 3 s. No still image held for more than 2 s without movement (zoom, lip flap, or a Grok clip).

## 2. Look
- Anime cel style, night neon alley, drawn by Gemini in Ryan's chat "Ren Character Design" (his Google AI Pro account; never open his other chats).
- Fixed cast:
  - Kozen: black hair with a gold streak, white jacket, black T-shirt, gold diamond pin, gold coin.
  - Inspector Mokume: green coat, hat, cigarette, handcuffs.
  - Madame Velvetta.
  - Pinky Tetsu.
  - Mr. Zenibako: bald, gold suit, ONE monocle on a chain, curl on top of his head, gold briefcase.
- Talking shots: a closed-mouth and open-mouth image pair. Only the mouth area is swapped (`mouth_patch`), driven by the voice's volume.

## 3. Check every image (Ryan's rule, 05:33Z)
Before using any Gemini image, check:
- same face and hair as the character sheet;
- the coin is visible when the story needs it;
- hands have five fingers;
- no stray text;
- **believable grip** on any held object (ball, coin, cup) (Ryan, 12-03 06:57Z: "on dirait que c'est fake"): fingers wrap around it or pinch it with visible contact, the object is at the right scale, and it is never balanced or floating on a fingertip. Check it on the still and on every Grok frame at 6 fps;
- **no duplicated props**. For example, Zenibako's double monocle was caught in v3 and fixed with a Gemini edit.

Fix a failing image with a targeted Gemini edit ("keep everything identical, fix only X"). List every reject in the delivery.

## 4. Movement (Grok, X Premium account)
- Route: show the image full-screen in the Gemini tab, take a screenshot, drop it on the grok.com composer, then send "Make a 6-second HD 720p video from this exact image (keep the anime style, character design and framing exactly)…" plus the action, "No text", and the constraint that matters ("only one monocle", "hands keep five fingers").
- Output is 1344x672 (2:1). Crop the centre to 16:9 with `crop=1194:672:75:0`, upscale with lanczos plus a light unsharp, set fps to 30, and save as frames in `grok/<shot>/`.
- Check every clip at 6 fps: face stable, no warping, props stay put. Use only the clean part of the clip.
- Use Grok for action beats (coin flip, shout, reveal). Use pan and zoom on Gemini images for the rest.

## 5. Voice (ElevenLabs, eleven_v3)
- Narrator / Kozen: **Will** `bIHbv24MWmeRgasZH58o`, approved by Ryan ("jadore"). Settings: stability 0.35, similarity 0.70, style 0.45. Use audio tags like [mischievously] and [beat].
- Zenibako: **Bill** `pqHfZKP75CvOlQylNhV4`.
- Post-processing: trim silences, then atempo 1.1. Verify every line with speech-to-text before the mix.
- Voice verdict (v3): keep Will. Level 1 runs at about 120 words a minute of speech, which leaves room for the gags. Do not go faster than atempo 1.15, or the sly tone is lost.

## 6. Signature: the LEVEL coin
- `coin.py` (Ryan, 12-03 06:51Z: "a real coin"): the LEVEL badge is **Kozen's own coin**, round like the one he holds in the images.
  - Look: cel-shaded anime gold with an ink outline, a raised inner rim, a cel highlight arc, and "LEVEL" plus the number embossed.
  - Real 3D flip: the face narrows as cos(angle), and the milled edge (the coin's thickness, with ridges) shows when it is side-on.
  - Both sides show the same face: the coin has two heads, which matches the running gag.
- At the start of each level, the coin spins in big at the centre (0.9 s, screen dimmed), then flies to the top-left corner badge (centre 172,172, diameter 170).
- In the corner it sways gently, bobs 4 px, and a glint sweeps across every 4 s.
- At the end of a level, it flips to the next number with a bounce.
- Running gag (long-video script): Kozen always calls "Heads" and it always lands heads, because his coin has two heads (revealed at the end). Whenever **Kozen's coin** is shown in close-up, show only one face. The LEVEL badge is drawn as that same coin, and it shows the same face on both sides.

## 7. Captions
- One line, in ONE fixed place: bottom centre, y = 968.
- Poppins ExtraBold 78 px, white with a 9 px dark outline. Words pop in (scale 1.3 to 1 over 0.16 s).
- The key word is gold (255,205,60). Two to four words per caption, the punch words only, not the full sentence.

## 8. Sound
- Voice bus +1.6. One music track at 0.30 with fades.
- Effects on the beats: whoosh on the coin, ding when it lands, impact on the shout, record scratch on the catch.
- Loudness: loudnorm I=-14, TP=-1.
- Music licence: Epidemic currently covers Pepper Digs only. Confirm the licence for this channel before publishing.

## 9. Layers for the long edit
`render3.py` has three modes, set with the LAYER environment variable:
- `LAYER=full`: the finished picture.
- `LAYER=plate`: picture only, with no captions and no badge.
- `LAYER=overlay`: captions and badge as transparent PNGs.

This lets the long edit retime or reuse the coin and captions on their own.

## 10. Render and QA (renders on Ryan's Legion only)
1. Render frames: `python3 render3.py out` in two parallel workers (`START=0 STEP=2`, `START=1 STEP=2`), in the foreground with `timeout 170`. Run again to fill any missing frames, since existing frames are skipped.
2. Mix with `mix.sh`, then encode with `ffmpeg -framerate 30 -i out/f%04d.jpg -i mix.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest`.
3. QA before delivery:
   - contact sheet at 6 fps;
   - stills at each cut;
   - caption never over a face;
   - badge never over a face;
   - voice and picture match;
   - loudness -14 LUFS.
4. The delivery lists what was checked and what was rejected.

## 11. Costs
- Gemini: Ryan's Google AI Pro plan (web app).
- Grok: Ryan's X Premium plan.
- ElevenLabs: about 230 characters per level.
- Higgsfield: 0.

## 12. Format lessons: "Every Level of…" (measured 2026-12-03, long-video thread)
Take the method, never the look or the words: our version is anime, with a sly comic narrator and a cast that returns.
Measured on Baldy POV "Every Level of a Hacker" (25:09, 309K), "Your Life at Every Level of a Day Trader" (20:42, 776K) and "Your Life as Every Level of a Stormchaser" (17:56, 344K on a 2.8K-sub channel), with vidIQ transcripts and timestamps:
1. **Length:** 15–27 min for the hits (the format's breakouts sit at 15–21). Our first film is a 12-min test; the next ones aim for 15–20.
2. **Levels:** 6–10 levels. Each lasts 2–3 min and they get slightly longer toward the end (Hacker 2:07 → 3:11; Stormchaser 2:09 → ~3:30). The last level is the longest.
3. **Level opener:** said aloud: "Level N, the [title]." Then the age or situation right away ("You are 15 now." / "You're 19."), then one identity line ("You're not a storm chaser yet. You're just…").
4. **Level shape:** a concrete scene, the skill or technique explained simply with specific numbers ($4,000, 140,000 miles, 50 % in 45 days), a payoff, then a **foreshadowing last line** ("You got lucky today. You just don't know how lucky yet." / "It's the happiest you'll be in this whole story"). The level ends on that line, not on a lesson.
5. **Cold open:** Day Trader uses 66 s of vivid 2nd-person scene before Level 1. Hacker and Stormchaser start straight on "Level one". Ours: 20 s flash-forward that promises the ladder, then Level 1.
6. **Running thread:** 2–4 people who come back and age with you (sister, wife, mentor Dale…), objects that come back (the humming computer, the window), and a mentor who warns you. Ours: Velvetta (mentor), Tetsu, Zenibako, Mokume, the coin, the teacup.
7. **Arc:** light and curious at first, darker after the midpoint (the line gets crossed), a reckoning, then an **ending that loops** to a new kid at Level 1 ("Somewhere, right now, a 12-year-old…").
8. **Voice:** one calm narrator, 2nd person, short sentences, ~170–180 words a minute when speaking, very short pauses, serious and sensory. Ours: Will, sly, ~159 wpm while speaking (atempo 1.1). We keep his slightly slower, playful tone (it is our signature, and Ryan approved it), but we keep the gaps between sentences short (≤ 0.25 s). Longer pauses only on a gag or an emotional beat.
9. **Ending ask:** Stormchaser ends with "If this is you, drop it in the comments. Subscribe…". Ours: one line, "Which level would have fooled you? Tell me in the comments."
10. **Packaging:** the format phrase plus a concrete word people search ("Every Level of a Scammer" beats "Con Artist" about 27× in US searches). Thumbnails: before/after split, or a first-person brag ("I SOLD A TOWER I DIDN'T OWN"), or the LVL 1/5/10 triptych. Details in `lf01-every-level-con-artist/package.md`.
11. **Our own additions:** "the tell" (one line per level on how not to get fooled; it keeps the video on the side of explaining scams), the LEVEL coin card, an anime cast, Grok action beats, comic running gags.
12. **Look of the competition (measured 2026-12-03, `references.md`):** the 10 biggest hits all use the same 2D "ball-head" cartoon on still images with slow camera moves. Nobody does anime: our anime, our acting faces and our Grok moments are our edge. Do not copy their look.
13. **Topics that win:** crime and hidden-world ranks (Mafia, Yakuza, North Korea army, money launderer: 180K–930K, often on channels under 16K subs). Pick next topics from that family first (yakuza already done by others: give it our own angle).
14. **Length target after LF01:** 20–25 min, like the hits (the 12-min LF01 is a test).
15. **Thumbnail families that work:** one big expressive face in a lit set; a money jump ($17,500 → $111,000); a first-person brag; the LVL 1/5/10 triptych.
16. **Transcript study of 10 hits (2026-12-03, `research/every-level-transcripts.md`, weak evidence: 10 videos, no retention data):**
   - 9/10 say "Level one" at 0 s (Day Trader, 776K, is the exception with a 66 s intro). Ours: a 12 s promise, then Level one by ~14 s. Never longer.
   - Age stated within 5 s of every level opener; it is the progress bar.
   - The 500K+ crime/career hits have 10 levels of ~2:20 (24–27 min), the last level longest. 5–6 levels = the weakest videos. Next films: 10 levels.
   - Every level ends on a quotable line (foreshadow, one-word verdict, or maxim). First foreshadow before 2:15, then one every 2–3 min.
   - A real number, place or date every 15–30 s; the 600K+ hits are the densest. Generic ("maybe South Philadelphia…") = half the views.
   - 3–6 named characters set up in levels 1–3 and paid off together near the end; one object that comes back 3–5 times.
   - The climb is a fall; the top is the loneliest level. 7/10 end on a new beginner with the details of minute 1.
   - Almost no calls to action (one mid-video ask after level 3 on POVrank only; 1/10 at the end). Ours: one line at the very end.
   - Pace is NOT a factor (160–175 wpm for hits and misses).
   - Our open lanes (nobody does them): a cast that returns across videos, a joke every 20–30 s, characters who answer back, a visible game layer (LEVEL coin, counters), a twist ending instead of "the cycle continues".
17. **Script gate:** every script is scored by a fresh independent reviewer (hook, each level, clarity, payoffs, rhythm). Nothing below 9 goes to images; fix and re-score with a NEW reviewer.
18. **Length, corrected (2026-12-03, `research/visual-and-length.md`):** the biggest hits of the format are **10–18 min** (Cartel 7.6M at 10:01, Italian Mafia 3.0M at 10:29, Illuminati 2.2M at 14:12, CIA Black Ops 2.7M at 17:54 on a 7.9K channel). The 20–27 min ones top out at 930K. **Our standard: 12–15 min, 10–13 levels of ~1–1:30 each.** This replaces items 1, 3, 14 and the "10 levels, 24–27 min" line of item 16.
19. **Captions (long video), decided 2026-12-03:** split data (3 of 5 watched hits always burn captions: 930K, 776K, 753K; Baldy and Illuminati 2.2M never). We KEEP burned-in captions in the long video, as in Level 1: discreet, one fixed place at the bottom, key word in gold, never over a face; plus short number/word pops ("$50,000", "9:01"). A clean .srt is also uploaded to YouTube.
20. **Pace of images:** hits change shot every **3–5 s** (Illuminati 1.5–3 s). Ours, adapted to anime (we hold on acting faces and gags, we don't copy their cutting): 3–5 s per shot, up to ~6 s on an acting beat. Every shot moves (slow push, pan; a fast zoom or shake on a reveal). With Gemini stills: use each image 2–3 times (wide, then a close crop, then a detail) so ~90 images give ~200 shots.
21. **Level card:** 1–3 s, every level (ours = the LEVEL coin spin + title). No mid-video subscribe card.
22. **Sound:** a constant music bed under the whole video, mood shifting with the arc; SFX on actions and reveals (whoosh, phone buzz, coin ring, bass drop on twists). Illuminati uses heavy SFX; the quieter ones use few.
23. **Thumbnail template of the 2M+ hits:** one drawn character on a white background, curved arrow, 2–3 handwritten words, one of them red ("Dead Man Walking"). Ours: Kozen in anime style with his gold coin, our own words and colours.

24. **No Gemini mark on screen (2026-12-03):** every image and thumbnail is checked for a visible Gemini logo or sparkle in the corners (crop/reframe if any). Checked on the first LF01 images: none visible (canvas download of the full-size image).

25. **Image QA, strict (Ryan 12-03 night; never repeat):**
   - **Character descriptions are copied word for word from the sheets** (`anime-test/cast/fiches-personnages.jpg`), never paraphrased or written from memory. Errors on 12-03: "egg-shaped" Zenibako (sheet = normal round head), Mokume with a cigarette (sheet = toothpick), Velvetta with no grey bun, hairpins or glasses. A wrong word in the description gives a wrong character in every image.
   - **The character's sheet is attached to every request** (drag the sheet images into the Gemini input), never "as earlier in this chat": a long chat drifts and Gemini forgets the design after ~25 images. Say they are our own original characters; without that line Gemini refused once ("third-party content").
   - **One image at a time, checked before it is accepted**, side by side with the sheet AND the previous shot of the same scene. Check clothes and colours, hair, props, the number of characters (Gemini adds background doubles), props held and not floating, the script (e.g. "no card" means no card), and drawing style (clean thin-line TV anime, not gritty comic). For an edit of an earlier image, describe that image exactly (costume, expression, set), because Gemini may edit the wrong one.
   - **Every delivery lists the rejected images with their reasons.**
   - Downloads: give each retry a new name (`_v2`, `_v3`), because Chrome adds " (1)" to a repeated name. Read the result from the last model response only, never from "the newest image on the page" (that grabs the attached sheet).

26. **Image audit rules (independent audit 2026-12-03, `lf01-every-level-con-artist/audit/audit.md` + `audit-planche.jpg`; Ryan asked "understand our errors, don't repeat them"):**
   - **Age:** inside one level a character is IDENTICAL (age, face, clothes). Between levels, age changes only as the script ages them, progressively, following the **age sheet** in `audit.md` (Kozen 14 → 16 → 19 → 22 → 25 → 31 → 35 → 60; Zenibako ~50 → ~80; Mokume ~40 → ~75). Every prompt states each character's age in numbers ("Kozen, 25 years old"). Make a teen Kozen sheet (14–16) and an age-60 sheet before those shots. Check at the end of each level: one strip per character with all his faces of the level side by side.
   - **Monocle:** every prompt says "only one monocle, on his LEFT eye"; never "monocle popping/falling" (it made a second monocle).
   - **One source file for descriptions** (`cast.txt`, copied from the sheets) with the outfit per level (L5–L7 = white suit `{KS}`); a script checks no L5–L7 prompt uses `{K}`.
   - **New chat per level**, sheets + one clean thin-line style reference attached in the first message, max ~20 images per chat.
   - **Sets:** each place has one named set image, attached; a shot is accepted only if its set matches the previous shot of the scene (no street in an office scene).
   - **No edit chains for a new shot:** a new shot is a fresh request; an edit describes the source image and removes leftovers (glows, streaks, bounce marks).
   - **8-point check per image:** face, age, clothes, signature prop (monocle side, pink cup, coin, fan), number of characters, hands, set = previous shot, script key words.
   - **Two consecutive shots never share the same framing** (change wide / medium / close-up or angle).
   - **Grok prompts end with** "keep the monocle on his left eye, keep every prop the same shape, no new objects"; every clip viewed at 6 fps, keep only the stable part (note the cut second).

27. **Camera and editing rules (owner asked me to decide, 2026-12-03; tool `lf01/cams.py` on the Legion):**
   - **Every still moves, slowly:** about 2 % per second, max 8 % per shot, eased in and out. Moves rotate (push in, pan right, pull out, pan left, tilt) and **never repeat twice in a row**; shots under 1.2 s hold still.
   - **Shake only on an impact** (a shout, a reveal, a slam), 0.3–0.4 s, then still. Never shake on an ordinary cut, never constant (before: every tight crop shook at its cut, Ryan noticed).
   - **Punch-in** (fast +20 % zoom in 0.15 s + short shake + white flash) only on the gag shout and on real reveals.
   - **Hard cuts** between shots; no dissolves or wipes. Fades only at the very start and end; the level change is the coin card.
   - **Every image matches the words spoken over it** (check the shot table line by line before rendering). A gag shot is used ONCE; a running gag ("MY MONEY!") is shown each time on the image of THAT level's loss (L2 = the newspaper envelope, cold open = the papers flying), never the same clip again.
   - **Captions:** names checked against the cast list after every transcription (12-03: Whisper wrote "Senibako", "Makume", "Zenobacco", "Cozen"); never over a face.
   - **Opening shot = a character, never an empty set** (Kozen with his coin).
   - **Music level (measured 12-03):** music sits ~17 dB under the narration while it speaks and ~10 dB under it in pauses (v1 was 14 / 7 dB: too loud, Ryan). `mix_lf01.py`: `gain = 0.22 - 0.14 * env`.
   - **Zenibako's shout** (ElevenLabs voice Bill, eleven_v3, stability 0.3, style 0.6, audio tags like [screaming]): a different line every time, short (≤ 1.5 s), loudness matched to the Level 1 shout: cold open "NOT AGAIN!", L1 "MY MONEY!", L2 "NEWSPAPER?!", next levels on their loss (violin, box, tower…). "MY MONEY!" only once in the film besides a deliberate final callback.
   - **Smoothness check:** pans/zooms measured frame by frame (phase correlation): steady 1–2 px per frame, no steps. A pan whose framing touches the image edge does not move (12-03 bug, fixed in `cams.py` by keeping room at the edges).

28. **Edit standard v4 (Ryan 12-03 "music far too loud, captions not ideal, camera overdone, glitches between images"; measured on Baldy POV "Every Level of the Music Industry" and Finance Explained "Every Level of a Day Trader" with vidIQ video watch). Replaces the matching lines of 19, 20 and 27:**
   - **Music:** "clearly audible but low", ducked under the voice, no pumping: ~22–23 dB under the narration while it speaks, ~20 dB in pauses; the duck holds through gaps under 0.6 s. Measured on our v4: voice −18 dB, music under it −41 dB, in pauses −38 dB.
   - **Captions:** phrase lines of 3–7 words (end at punctuation, no one-word orphans), lower third, bold white sans-serif with a thin dark outline, ~6 % of screen height (62 px at 1080p), one gold key word allowed, NO pop/scale animation (instant on). Same style in every part of the film.
   - **Camera:** 40–70 % of shots hold still; the rest drift barely (≈1 %/s, max 4 %), mostly slow push-ins, an occasional gentle pan. No shakes or punch-ins except the one gag shout per level (small: +15 %, 0.2 s, 10 px shake that fades in 0.3 s).
   - **Transitions:** hard cuts only, no white flashes, never a black or stale frame between shots. Each segment owns the screen until the next one starts (`render_lf01.py` visual blocks). QA: `ffmpeg` frame-difference scan; any cut followed by another cut within 4 frames is a glitch to fix.
   - **SFX:** sparse (refs: ≤ 1–2 per minute): coin card, the shout, the odd key action.
   - Pace stays 3.5–5 s per image (refs: ~4 s).
29. **Pacing, sound and rewatch rules (A-to-Z re-evaluation 2026-12-03, `lf01-every-level-con-artist/reevaluation-2026-12-03.md`; 5 references measured by vidIQ video watch = AI estimates, weak evidence, ranges count). Refines 28:**
    - Images: a new image every 2.5–3.5 s on average (references 2.1–4.2 s, the two biggest 2.1–2.5 s); never more than 6 s on one image; never the same image twice within 30 s; ≥ 10 distinct images per level (~110 for 12 min).
    - Image = line: every shot shows what its line names (object, character, emotion). A missing image is made, never replaced by another one. Checked line by line against the script on the 2 fps sheet.
    - Voice: 155–165 words per minute; 0.25–0.5 s between lines; a real 0.7–1 s silence only before a reveal or punchline (v4: 143 wpm, 17 pauses > 1 s).
    - Level 1 card before 0:15 (references 0–11 s).
    - SFX: 3–5 per minute, quiet, only on visible actions (coin, cups, steps, paper, bills, door); made with ElevenLabs sound effects, never Epidemic (its licence is for Pepper Digs).
    - Camera: keep v4 (28). At most 1–2 fast punch-ins per minute, only on a shock.
    - Music: v4 level; mood changes per act; drops out ~0.5 s before a reveal.
    - Retention devices every level: an open loop at the start, a cliffhanger line at the end of each level, a callback to an earlier detail, one visual surprise, one joke or irony.
    - Characters: one look per character for the whole film (Mokume always hat + toothpick); age per level from the age sheet (Kozen 14 in L1, 16 in L2…).
    - **Hands check on every image** (Ryan 12-03: 2-08 had three hands): count the hands and the arms they belong to; any extra or detached hand = redo. Prompts for hand close-ups say "exactly TWO hands, both attached to his own arms".
    - **Sheets attached by paste, never by drag-drop** (12-03: drag-drop silently attached nothing in a new chat and 5 images came out in a western-comic style). Check the attachment thumbnails appear in the sent message.
    - **Mandatory rewatch before any delivery**: 2 fps contact sheet compared line by line with the script, speech-to-text of the mix, cut/black-frame scan, loudness check, and a timestamped defect list in the delivery. Nothing is shown to Ryan before this pass.
30. **Ryan's v6 notes (2026-12-03), rules for every level:**
    - **Zenibako = the original sheet** (`anime-test/cast/5-mr-zenibako.jpg`, always attached): a big, OLD (about 65) capitalist, tall dome-shaped bald head with forehead wrinkles, heavy jowls, as tall as an average man. Never "short and round", never baby-faced (the 12-03 prompt "short, round and plump" made him look like a baby in 2-01, 2-05, 2-06, 2-07 and the 4-07 clip).
    - **Zenibako's voice**: old, cranky American voice (ElevenLabs library "Grampa Werthers", eleven_v3, stability 0.3), not Bill.
    - **Every level card works like Level 1**: the coin is thrown, spins big in the middle, then flies to the top-left corner (`'spin'` badge), with a coin sound. Level 1 card before 0:15 even if it means cutting the start of an approved clip: Ryan's "j'adore" is about the style, the reference data wins.
    - **Captions**: one phrase line, Montserrat Black, the word being spoken turns gold (karaoke), the others white; same style for the whole film (no baked captions from older renders).
    - **No unnatural pause or swallow** inside a line: pauses inside a sentence ≤ 0.3 s.
    - **Props in hands must read naturally** (12-03: the ball looked glued to a vertical palm): check every close-up of a hand holding something.
31. **Kozen's age and life stage, level by level** (Ryan 12-03, after v7: Kozen should have looked clearly younger at the start). Before any image of a level, write Kozen's age for that level in the shot list and in every prompt, and say how it shows: face shape, height, build, clothes, hair, posture, props. Level 1 (16) must read as a teenager at first glance (rounder face, slimmer shoulders, oversized clothes); each level after it must look visibly older than the one before. Put the age sheets of two levels side by side and check that the change is obvious on a phone before using the images. The same rule applies to every recurring character whose age matters (Zenibako is always an old man of about 65, never baby-faced).
32. **Shot length** (v7 check): no single image held longer than 6 s, even with a zoom (L2_01 held 2-01 for 8 s in v7). Split long lines with a second image on the key word.
33. **Send every version as soon as it is rendered** (Ryan 12-03): copy it to the project folder and post it right away; the viewer review and defect list follow in a second message.
34. **Images that hit the eye** (Ryan 12-03, after the Grok test: "Faut choquer un peu par les images", "Il faut que ça frappe aux yeux"). Every image must grab a viewer scrolling on a phone: strong contrast and dramatic light (spotlight, backlight, neon, deep shadow), bold framing (low or high angle, extreme close-up, wide shot with a tiny character), exaggerated anime expressions on the key beats, and one visual shock moment per level (the reveal, the loss, the twist). Every prompt says the angle, the light and the emotion. Grok is accepted (Ryan 12-03) when Gemini hits its limit, provided every character matches their sheet; it tends to give richer, more striking images.

35. **Count every hand before accepting an image** (Ryan 12-03/04: 4 hands on Mokume in 1-12, floating hands around Kozen in 1-11, 3 hands on the cups in s02, 3 arms on Tetsu in 7-12, all missed or caught by him). For each image, at full size: count the arms and hands of EVERY person (2 each, 5 fingers), including crowds; check props are held by a hand; no readable text (Latin letters, names on signs). A contact sheet at thumbnail size is not enough: zoom on every image with people. A prompt line about anatomy does not prevent it. Keep crowds and characters when the story needs them; just redo every failed image (Ryan: "quand ça arrive, faut les refaire"). Redo for a prop alone (coin) only when the prop is readable.

36. **Grok animations** (12-04, LF01): one clip per key moment, 2-3 per level, made from the accepted image itself (attached file, new chat each). The prompt starts "Make a 6-second HD 720p video from this exact image" (without "HD 720p" Grok returned 736x384 instead of 1280x704) and names only what is IN the image: naming the fox coin on a shot without it put a coin on Zenibako's forehead after 3 s (3-21). Check every clip on a 6 fps sheet over all 6 s; use only the seconds before any morph (note the usable range in the EDL with `clip:NAME@start`). A clip can tell a different beat than its still (8-11's Mokume dropping the coin into the drain went to "he flicks your coin into the gutter").

37. **Ryan's v8 rules (2026-12-04), to try from the next video on** (after LF01 v8: wrong characters in 9:41, a magnifier instead of handcuffs, Kozen young at 60, a blank card, the same images coming back):
    - **One sheet per shot before generating**: for every shot, write the characters with their age at that level, what each holds in each hand, whether the fox coin is visible, and the exact words spoken over it. The prompt is built from that sheet.
    - **Check every image against the sentence spoken over it** (not only hands and faces): the object named is visible and right (handcuffs, not a magnifier; text on the card if the voice reads it), the right people, the right age.
    - **Animations made with the images**, shot by shot, not as a pass at the end.
    - **Watch the whole film with the sound before sending it**: speech-to-text of the mix against the captions, loudness over time, every second of picture against the script, a listen-check of every join between voice takes (no swallowed word, no voice that sounds processed).
    - **Script**: one idea per sentence; no jargon without an explanation the first time (e.g. "the tell" is explained the first time it is said); a short pause before every punchline; every sentence must be showable as an image; more different shots per level (no image used twice in a level except a deliberate callback, max 2 uses in the film).
    - **The coin is ROUND** (Ryan 2026-12-04): from the next video on, Kozen's fox coin is a round coin, not an oval. Update the coin sheet (`__g_C`, `level1v2/fox_face.png` and the LEVEL card coin) before the first image of the next film. LF01 keeps its oval coin (too long to redo).

38. **LF01 review (2026-12-04, published 03:38Z; detail, timings and evidence in `lf01-every-level-con-artist/bilan-lf01.md`). Rules for every next video:**
    - **Packaging first (stage 0, before the script)**: title and thumbnail are made and scored before production, never at publish time (LF01's thumbnail went through 3 rounds after publishing).
    - **Thumbnail score ≥ 85** with `vidiq_score_thumbnail` (image URL) before showing it. What raises the score: a sharp image, good brightness, one clear subject, a red accent, a clean background, an arrow toward the key object. What lowers it: a dark vignette or blur, flying clutter, a busy background. Method that gave 95: our faithful base image live on YouTube, then `vidiq_refine_thumbnail` edits one change at a time, each re-checked against the character sheet. 1–3 words that add what the title does not say. The score is not views (weak evidence: format hits score 15–89). This replaces the white-background template of item 23.
    - **An audio fix is fixed only when heard in the final mix** at its timecode (speech-to-text + energy + listen). Know which folder the mixer reads (LF01: the 0:29 fix sat in `voice_fix/` while the mix read `voice_t2/`; Ryan reported it 5 times).
    - **Time budget**: LF01 took ~22 h, ~12 h of it on 7 versions of a 150-s extract. Next time: lock the shot sheets (item 37) and the image checks (items 31, 35) before rendering, render the whole film once, then fix in one pass.
    - **Render natively on Windows** with all cores (Remote Control session in `Desktop\Kozen`), not in the 2-core VM (~25 min per full render).
    - **After a vidIQ upload**: set "not made for kids" in Studio, or Save fails. A thumbnail can be set with `vidiq_update_video_thumbnail` from an HTTPS URL after Ryan's OK on the exact image.

39. **Shorts cut from a film (Short 01, 2026-12-04, LF01 Level 6 "Selling a Tower You Don't Own"):** pick one level that is a complete con with a twist and a true fact (research: "He sold the Eiffel Tower for scrap metal" = 89x breakout at 0:56). 45–60 s. Rebuild it in 9:16 from the film's EDL, never a crop of the 16:9 render: `lf01/short_l6/build_edl.py` (segments, time shift, cut lines like "the tell", trim the last take so it ends on a line that loops to the first), `render_short.py` (a vertical framing per shot, chosen on a contact sheet of the sources; 2-line captions at y 1270; the hook title over the first shot, which has no face, then it shrinks to the LEVEL coin in the corner so it never covers a face), `mix_short.py` (one music bed). Check the stills, a 2 fps sheet, the last frame (not black) and -14 LUFS. Rendering in the VM takes ~2 min for 60 s (4 chunks, 2 in parallel). **v2 rules (Ryan 12-04):** open on the shock, not on the setup: the first 1.5 s is the most emotional face of the story with its line (Zenibako in tears, "...my money") and a 2-line hook in big letters ("HE BOUGHT A TOWER / FROM NOBODY"), then the story starts. No LEVEL coin in a standalone Short (the viewer doesn't know levels 1-5). No dark or abstract shot in the first 6 s. Cut the last take where speech-to-text says the word ends (the caption end let the next word "Ne-" through). The last shot must run past the end (no black frame, or the loop breaks). Music bed ~16 dB under the voice in a Short (22 dB was barely audible). Captions wrap at 800 px so they stay clear of the like/comment buttons. Links in Shorts comments are not clickable: use the Related video.

40. **Review process (Ryan's standing rule, 2026-12-04 05:13Z):** as soon as a video (film, Short, any version) comes out of the render, send it to Ryan in the thread BEFORE my own checks. Each of us analyses it on our own side and writes our points; then we compare, discuss, and I fix everything in one pass. My checks (speech-to-text vs captions, contact sheets, -14 LUFS, first and last frame, repeated images) still run, but after the send, never instead of it.

41. **Short 01 v3–v4 rules (Ryan 12-04), for every Short:** (a) **sound from the first frame**: a narrator line starts by 0.15 s (v3 opened on a silent coin flip with a quiet music intro and Ryan found it "bizarre, pas une super accroche"); the end line of the story works well as that first line ("You've sold a tower." over Kozen's coin flip). (b) **Start the music bed on its beat**, never on its intro: measure the track (b_heist has a 12.5 s soft intro; the bed now starts at 12.48 s). (c) **A different image in every shot**: no image twice, not even with another crop or a punch-in cut; a second framing of the same image is allowed only as one continuous camera move (pan, push). Only a deliberate rewind/flash montage may show images again. (d) Structure that worked: cold open = the end (hero's gesture + the victim's line), a 0.45 s rewind (grey, jitter, ◀◀, the first seconds of the mix played backwards), then the story in order; the last word ("Heads.") leads into the first line so the loop is seamless. (e) A hook banner and the captions cannot share the bottom third; when the first line is spoken, the caption is the hook text. Tools: `lf01/short_l6/build_edl_v4.py` (cuts inside takes by kept ranges, shots anchored to caption words, `pd` = a fast move inside one shot), `render_short_v4.py`, `mix_short_v3.py`.

42. **Animate the stills of a Short (Short 01 v6, Ryan 12-04 "quasiment tout en animation"):** every story shot becomes a short image-to-video clip instead of a still with a camera move. Method that worked: (a) crop each still to 9:16 (720x1280) at the framing the edit already uses; (b) Higgsfield `grok_video_v15_lite`, role start_image, 9:16, 720p, about 1 credit per second (14 clips of 3–8 s = ~61 credits); max 6 jobs at once, resubmit the rest; (c) clip length = shot length + 0.5 s minimum, so nothing freezes; a shot that continues on the same image continues the same clip (`cont`), never restarts it; (d) prompt = "Animate this exact image, same anime art style and colors" + one small action + "same face, one monocle, two hands only, one continuous shot, no cuts, the <prop> stays <prop> the whole time. No new objects, no text."; (e) check every clip at 4–6 fps AND a few frames at full size: props morph (the envelope became a stack of paper) and signature details vanish (Zenibako's monocle disappeared at 2.7 s); redo that clip (4 credits) instead of cutting around it; (f) 24 fps clips are turned into 30 fps frame folders (`grok/fr/a_<id>/`) and placed with cam [1,1.05,.5,.5,.5,.47]-type small pushes; image is a bit softer than the 2K stills (visible only zoomed in), acceptable on a phone. Scripts: `lf01/short_l6/build_edl_v6.py`, `render_short_v6.py`.
    (g) **Grok clips are 24 fps: never just duplicate frames to 30 fps** (Ryan 12-04 on v6: "la transition à 'fake letter' et 0:08-0:09 est buggy"; every 5th frame repeated = a 6 Hz stutter, worst on camera moves). Convert each clip with motion interpolation before extracting frames: `ffmpeg -i a.mp4 -vf "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" -crf 14 b.mp4` (~35 s per 3 s clip on one core; check a few frames for warping). Check: count duplicate frames inside shots (frame diff < 0.15 between two moving frames) = 0. (h) A clip whose generated camera swings fast: start it in its calm part (c0) rather than at frame 0.

43. **Light local animation (free, Ryan's PC, 12-04, Short 02).** (a) Wan 2.2 TI2V 5B from the first frame only REDRAWS the picture after ~1 s (new face, new violin case): rejected, never use it on characters. (b) Wan 2.2 I2V 14B GGUF Q4 + lightx2v 4 steps with FIRST frame = LAST frame = the real LF01 image keeps the drawing (same face, coat, teacup), subtle motion, loops: accepted. 576x1024 (9:16 band of the real image, never outpainted) or 1024x576, 16 fps, ~4 s = 9.5 min and 7.8 GB VRAM on the 8 GB 2080 S. Interpolate 16 -> 30 fps with minterpolate (rule 42g). Runner `tools/short_l3/anim14.py <short_dir> <ids>`; jobs in `lf01/<short_dir>/anim_jobs.json`; GPU runs go through the Remote Control session of the animation thread, the LF01 thread keeps folder access for the edit. (c) Before queuing, check each 9:16 crop shows the whole face (3-01 at cx .36 cut the face; .44 fixed). (d) The Grok clip 3-21 grows a gold mark on Zenibako's head after frame ~50: use only its first 1.5 s.

44. **Thumbnails (Ryan 12-05: "certains mettent des caractères connus… prend exemple de ceux existant").** (a) The big channels of the format always show THEIR OWN recurring character (Baldy in every Baldy POV thumbnail): ours is Kozen (or the mark, Zenibako). Never a character from another franchise (takedown risk). (b) Build the thumbnail IN CODE from the real film frames (PIL crop + sign/badge/arrow, Montserrat Black), not an AI redraw: the cast stays exactly on-model. Script: `/mnt/project-files/kozen-flip/lf01-every-level-con-artist/thumbnails/v6/make_v6.py`, `make_v6b.py`. (c) Three models that work in the niche: the LVL 1/6/8 triptych (Baldy "Every Level of a Hacker" 314K), a recognisable object + one red word (Life in Levels), one emotional face + one word on the key object (Baldy "Music Industry" 672K, "CONTRACT"). (d) Score each with vidIQ before sending: `vidiq_upload_image` (PUT to uploadUrl, host mcp.vidiq.com allowed 12-05) -> imageId -> `vidiq_score_thumbnail` (5 cr). LF01 v6: emotional mark + clock tower + SOLD = 94; hero "shush" + tower FOR SALE + red arrow = 89 (87 without the arrow); triptych = 78 (64 without arrows). vidIQ rewards an arrow, red, one clear face and a calm image, and punishes triptychs; it is not CTR (Baldy's triptych scores 41 with 314K views), so let YouTube Test & Compare decide between the best 2–3. (e) Show Ryan 2–3 niche examples beside our options in one board.
