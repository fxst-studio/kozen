# Level 1 v2 (2026-12-03)
- 22.4 s, 1920x1080, -14 LUFS. Rendered on the Legion (Desktop\Kozen\level1v2, render2.py + mix.sh).
- Voice: ElevenLabs Will (narrator/Kozen), Bill (Zenibako), eleven_v3, atempo 1.1. ~230 characters.
- Images: Gemini (chat "Ren Character Design", Ryan's account), v2_* open/closed mouth pairs; only the mouth zone is pasted.
- Grok (X Premium): hook = coin flip + cup shuffle (1376x640, 6 s); Zenibako shout (800x352, 4 s, first 1.5 s used). Side bars cropped.
- Checks: every image viewed; Grok clips at 6 fps. Rejected: none. Weak points: Zenibako clip low resolution (upscaled), Mokume shot 3 s of still image.
- Music: Epidemic "Unexpected Moments of Clarity" (licence covers Pepper Digs only; test use).

## v3 (2026-12-03 ~06:00Z): real Level 1 of LF01
- Zenibako: new Grok clip 1344x672 (grok_zeni_v3.mp4) from a FIXED Gemini image. QA caught a double monocle in the v2 Zenibako images (Gemini 10/11), fixed with Gemini edits (v3_zeni_open_fix / v3_zeni_closed_fix = indexes 15/16). Rejected: grok_zeni_hd.mp4 (double monocle).
- Mokume: Grok clip (grok_moku_v3.mp4, 0-4.5 s used): wrist lifted, ball glints, Kozen panics, push-in. No more 3 s frozen still. Camera drifts right at the end so the badge never covers Mokume.
- Coin: coin.py v3 (metal gradient, bevel, embossed text, glow, glint every 4 s, 4 px bob). Old version in _coin_v2.py.
- "Never under a cup" shot: slow push added (was 3.5 s still).
- render3.py: LAYER=full|plate|overlay; redo.py re-renders a frame range.
- Voice: Will kept (same settings). Loudness -14.2 LUFS.
