# Kozen Flip

Code and recipe for the anime channel Kozen Flip ("Every Level of a Con Artist").

- `recipe.md` is the one page to follow: style, voice, coin, captions, Grok, QA, render.
- `lf01/bilan-lf01.md`: LF01 review (what worked, errors and causes, time per step, thumbnail method); its rules are recipe item 38.
- `level1/` holds Level 1 of LF01, the approved model:
  - `render3.py`: picture, with `LAYER=full|plate|overlay`.
  - `coin.py`: the LEVEL coin.
  - `mix.sh`: the sound mix.
  - `redo.py` and `rest.py`: re-render a frame range, or fill missing frames.
- `gemini-helpers.js`: console helpers for the Gemini chat, plus the Grok route.
- `tools/make_hd.py`: builds the HD channel banner.

Media (images, Grok clips, voices, renders) is not in git. It lives in `/mnt/project-files/kozen-flip/` and `/mnt/project-files/anime-test/level1v2/` (shared folder), and on the Legion in `Desktop\Kozen\level1v2`. Copy `Poppins-ExtraBold.ttf` and the `img/`, `grok/` and `audio/` folders next to the scripts before rendering. Renders run on the Legion only.
