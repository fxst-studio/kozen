# LF01 "Every Level of a Scammer": review for the next video (2026-12-04)

Published 2026-12-04 03:38Z, https://www.youtube.com/watch?v=Pnvg1Hpz0cE (10:32, 8 levels). The rules taken from this review are in `recipe.md` item 38. This file holds the detail and the evidence.

## 1. What worked (keep it)
- **Style**: Level 1 v2 as the guiding line (anime cel look, Gemini + Grok images). Ryan: "j'adore".
- **Voices**: Will as narrator (sly, slower, playful) and "Grampa Werthers" for Zenibako.
- **Signature**: the LEVEL coin card (coin tossed, then it flies to the corner) and the fox-head coin (heads on both sides at L8).
- **Captions**: Montserrat Black, the spoken word turns gold, one fixed place at the bottom.
- **Grok clips**: made from the accepted image itself, 2–3 per level, each checked at 6 fps. Use only the seconds before any morph.
- **Script gate**: an independent reviewer scored the script, which was rewritten until it scored 9 or more. Every fact is in `sources.md`.
- **Description in the Baldy POV style**: a 2-line hook, a punchline, "The sources the marks never got to see:" followed by 11 sources, then the chapters and "Narration uses an AI voice."
- **Studio settings**: AI use = Yes (Made with AI label) and audience = not made for kids.
- **Thumbnail scored 95 in the end** (see 3e).

## 2. Time per step (UTC, from file times and the thread)
| Step | From → to | Time | Note |
|---|---|---|---|
| Format research + script v1 → v2.3 | 12-03 05:42 → 06:28 | ~45 min | then fixes until the final script.md at 16:29 |
| Voice (raw → tightened takes t2) | 12-03 05:52 → 21:02 | ~3–4 h of work, spread out | 113 lines, 3 passes |
| Extract intro + L1 + L2 (150 s), v1 → v7c | 12-03 08:25 → 20:07 | **~12 h** | 7 versions for 2.5 min of film: the biggest time sink |
| Images L3–L8 (Grok chain) + redos | 12-03 ~20:30 → 12-04 ~01:00 | ~4.5 h | boards per level sent to Ryan |
| Grok animations | 12-03 ~21:00 → 12-04 ~01:00 | in parallel | Grok quota 98 % used at the end |
| Full edit + render v8 | → 12-04 01:37 | ~25 min per full render | Cowork VM, only 2 cores |
| v9 (fixes) → v10 (k5 voice fix only) | 01:37 → 03:37 | 2 h | |
| Packaging (description, 3 thumbnail rounds, profile, banner) | 03:00 → 04:10 | ~1 h, **after** publishing | the thumbnail was not ready at publish time |
| **Total** | approved style → published | **~22 h** | about 80 % on images and versions of the extract |

## 3. Errors, causes, and the fix for next time
a) **The "swallow" at 0:29 ("Inspector Mokume lifts your hand")**: Ryan reported it 5 times, first on 12-03 at 18:23Z. It was fixed only in v10, 9 hours later.
   - Cause: the fixed take was written to `voice_fix/`, but `mix_lf01.py` reads the 'vo' lines from `VDIR` (`voice_t2/`), so the fix never reached the film. A whoosh effect on "lifts" made it worse.
   - Fix: after any audio fix, check that timecode in the final mix, not in the take: speech-to-text plus the energy curve, then a listen. Never say "fixed" before that. Keep one source folder per line, and know which folder the mixer reads.

b) **Hands and arms**: Mokume had 4 hands (1-12), there were floating hands around Kozen (1-11), 3 hands on the cups (s02), and Tetsu had 3 arms (7-12). In the published film, Tetsu still has two hands on the same side at 1:40 (2-06).
   - Cause: images were checked as small contact sheets. Ryan found them, not me.
   - Fix: recipe 35 (count at full size, every person).

c) **Ages**:
   - Kozen looked the same at 16 and 18 (extract v7), and looked young at 60 (v8).
   - Zenibako looked like a baby in 3-06.
   - Kozen at 31–35 came out tanned in Grok images.
   - Cause: the age was not written in each prompt and shot.
   - Fix: recipe 31 and 37 (one sheet per shot with ages, and the skin tone checked against the sheet).

d) **Buildings and towers**: no religious symbol (no cross, no mosque look). This is Ryan's rule from 12-03. It applies to the tower and every building in the background.

e) **Thumbnails with low scores**:
   - The scores in the vidIQ Studio extension were 46 (white background with "10,000 VICTIMS") and 40 and 60 (v4: a dark Gemini scene with a black vignette). Ryan's own upload scored 75.
   - The final versions were made with vidIQ edits of the thumbnail that was live on YouTube: **95** ("10,000 VICTIMS" with a clean, sharp Eiffel Tower) and **89** ("SOLD!" with an arrow to the tower). Files: `thumbnails/v5/`.
   - Causes:
     - We made them last, after the film.
     - We copied a family of hit thumbnails (white background) without measuring.
     - Our dark vignette and blur lowered the sharpness and brightness.
     - Flying money made the image busy.
     - No score was taken before showing them to Ryan.
   - What the scorer rewards (12 thumbnails of the format measured on 12-04):
     - Rewards: sharpness (the biggest weight), good brightness, balanced intensity, a red accent, and one clear subject.
     - Penalties: a busy image (grey-level entropy at or above ~7.6), clutter or too much empty space, no arrow or visual cue, low energy.
   - **Weak evidence: the score is not views.** The format's hits score between 15 and 89. Goldman Sachs Banker has 372K views and scores 15; Baldy's Hacker has 311K views and scores 41.

f) **Checking process before sending**: Ryan asked at 01:46Z on 12-04, "did you watch it as a viewer?".
   - Fix: watch the whole film with sound before sending (recipe 37).
   - Ryan's process since 12-04: send the film as soon as it is rendered, then we each watch it and compare our notes.

g) **Arrow cut off on the white thumbnail**: redrawing it with PIL left notches.
   - Fix: draw at 4× size with a round brush, then scale down.

h) **"The tell"**: this jargon opens 7 lessons and is never explained. It stays in LF01. Next time, explain it the first time it is said, or drop it (recipe 37).

i) **Render**:
   - LF01 was rendered in the Cowork VM: 2 cores, ~25 min for 26 chunks of 25 s, and background jobs die when the call ends.
   - Next video: render natively on Windows with all cores (Remote Control session in `Desktop\Kozen`, Git Bash). Check Pillow first. Stage the files the cloud needs before starting, because Remote Control turns the folder access off.

j) **Upload**:
   - The made-for-kids question was left unanswered after the vidIQ upload, so Save failed in Studio. Set it after every vidIQ upload.
   - No tool here can pick a local file for Studio. A thumbnail can be set with `vidiq_update_video_thumbnail` from an HTTPS URL, after Ryan's OK on the exact image.

## 4. Thumbnail method for the next video (to apply at stage 0, before the script)
1. Make the base image from our own art: the main character big and faithful to his sheet, his prop readable, and a clean, sharp, bright set that tells the topic (the place or the object of the title). No vignette, no blur, no flying clutter.
2. Get it hosted so vidIQ can read it.
   - What worked: the thumbnail live on YouTube (`i.ytimg.com/vi/<id>/maxresdefault.jpg`) as the source of `vidiq_refine_thumbnail` (22 credits per edit).
   - To test: the same source on the video while it is unlisted or scheduled.
3. Score each version with `vidiq_score_thumbnail` (image = its URL, 5 credits).
   - Target ≥ 85, and each improvement point is fixed or answered.
   - Change one thing at a time.
   - Check the character against his sheet after each edit (face, hair streak, clothes, pin, round coin).
4. Text: 1–3 words that add something the title does not say ("10,000 VICTIMS" beats "SOLD!", which repeats "Selling a Tower"). One red word, a thick outline, and an arrow toward the key object.
5. Keep 2 versions for the Studio A/B test.

## 5. Left open on LF01
- Tetsu's two hands at 1:40 (`lf01_2-06.png`).
- "The tell" in 7 lessons (cut it and pad the end, no new voice).
- The A/B test in Studio.
- Shorts cut from the film.
