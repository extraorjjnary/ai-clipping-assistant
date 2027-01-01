# Polish Lessons: Meme / Entertainment (`meme-entertainment.md`)

*(Migrated from original Category A: Horror / Comedy POV & Viral Meme-Caption Shorts.)*
*Examples: street prank/POV reveals, horror-comedy skits, sudden reveal + run-away clips.*

---

## Learned Rules

- **Keep top & bottom black framing bars by default (`y ≈ ±0.92`):**
  - Do not remove bars on this theme. Default to **black bars (`黑`)** at `y ≈ ±0.92` (`scale: 1.0`) on original builds.
  - When recycling 2–3x, vary vertical bar offset between versions (e.g., `y ≈ ±0.88`, `±0.92`, `±0.94`) and only swap black → white bars (`白`) if an explicit high-contrast anti-duplicate recycle variant is needed:
    - Black bar cache: `C:/Users/HP/AppData/Local/CapCut/User Data/Cache/onlineMaterial/6b7bf75572a539075789f521ec30fec3.image`
    - White bar cache: `C:/Users/HP/AppData/Local/CapCut/User Data/Cache/onlineMaterial/4330735498df7bd4bf7a0108d26ea505.image`
- **Action-comedy skit pacing & visual punchlines:**
  - **Clean spoiler hook → `in:Swoosh` cut-in:** Keep the `~2.4–2.6s` spoiler hook clean (no `in` animation at `0.0s`), and place `in:Swoosh (0.7s, res_id: 7274915008939561473)` on segment `[1]` with `sfx/transition/universfield-swoosh-015-383769.mp3` (`vol: 0.70–1.0`) **pre-rolled `0.35–0.50s` before the cut** (or pair the cut directly with `sfx/awkward-moment.mp3` at `vol: 1.0`).
  - **Local `bgm/entertainment/` BGM + tension riser during setup:** Always use local `D:\Clipping\assets\bgm\entertainment\` tracks (e.g., `One piece mother sea.mp4`, `The Legend of Zelda Ocarina of Time Title Theme [Koji Kondo].mp3`, `the-saxophones-getting-louder.mp3`, `TSMPO.m4a`, `47281011d486b5453b5df3405b3974b2.mov` at `vol: 0.25–0.40`, or `~0.55` for quiet `.mov` audio) instead of CapCut cached library BGM. Pair with `sfx/popular-riser.mp3` (`vol: 0.85`, trimmed to end cleanly on the swoosh or `awkward-moment.mp3` finish). Boost main dialogue footage volume to **`1.45–1.60`**.
  - **Climax hit zoom + feathered red flash (or meme punchline cutaway):** On the main comedic hit/impact beat, keyframe an aggressive zoom-in (`1.16x → 2.30–2.90x`, optionally replacing the climax beat with a zoomed meme still like `1f334fee7778c81a6fd35a693987ba2a.jpg`), layer `overlay/lv_0_20261207034935.mp4` (red flash) aligned to the peak impact moment with either a feathered rounded Rectangle mask (`scale: ~0.54`, `w: 0.29–0.35, h: 0.32–0.43, feather: 0.21–0.36, roundCorner: 0.34–0.47`, peak alpha `0.52`) or full-frame low peak alpha (`0.34` over meme stills), and stack action-specific SFX + `vine-boom.mp3` (`vol: 0.26`).
  - **Mid-clip & outro reaction buttons with 3-point alpha fade:** Pair mid-clip comedic reactions (`download (33).jpg`, `absolute_sara.jpg`, `spider man.jpg`) with `vine-boom.mp3` (`0.26–0.57`) and a 3-point `KFTypeAlpha` curve (`0.28–0.50 → 0.64–0.96 → 0.0`). End on a `0.5–1.0s` outro reaction still (`5244796fec46e7e8c6759fc6eb34024b.jpg`, `dog shock.jpg`, `cat pointed.jpg`, `nig awkward face.jpg`) scaled `1.44x/1.37y` with high peak opacity (`0.85–0.96` via 3-point alpha fade, or `y: -0.27` if face sits high) paired with a punchy comedic button SFX (`faaah.mp3` `0.34`, `evil-cat-laugh.mp3` `1.0`, `capcut-explosion-sound.mp3` `0.22`).
- **Match reaction stills & SFX to horror/uncanny tone:** Prefer darker/uncanny reaction stills (`darkest.jpg`, `dark.jpg`, `darky.jpg`, `dog shock.jpg`) and horror/suspense SFX (`scary/horrormememusic.mp3`, `vine-boom.mp3`, `dun-dun-dun-sound-effect-brass_8nFBccR.mp3`) over overly goofy reaction stills/voices (`bald reaction.jpg`, `brother-ewwwwwww.mp3`).
- **Punctuate the exit / payoff beat with SFX:** For reveal → run-away endings (last `2–3s`), keep a comedic exit SFX (e.g., `yelling-chicken-aaahhhh.mp3` at `vol ~0.25` or `take-off` SFX).
- **Confirmed wins (keep doing on this theme):**
  - Alternating **horizontal mirror (`1.1x`)** on one version and **un-mirrored punch-in zoom (`1.05x → 1.16x`)** on another.
  - Distinct color grades across versions: original (`shadow -0.50, temp -0.07`), warmer/brighter (`shadow -0.35, temp +0.05`), and cooler/moodier horror (`shadow -0.45, temp -0.14, vignette 0.30`).
  - Keeping Montserrat font + bold keyword color splits + `y ≈ 0.725–0.73` top-bar placement.

---

## Polish Session Log

### 2026-12-31 — Drafts `granny 6`, `granny 7`, `granny 8`, `granny 9`, `granny 10` (`XSHOT V4 Clipping - Christmas` | Action-Comedy Skit Batch 2)
- **Repeated polish tweaks across 3–5 drafts (AI → User):**
  1. **Removed `8K` filter (5/5 drafts):** Kept **only `Hollywood Dusk` + `4K`** (`val: 1.0`) across all 5 drafts.
  2. **Added `camera-flash-sound-effect.mp3` on key mid-clip reveals/transitions (4/5 drafts):** `granny 6` (`0.462`), `granny 7` (`0.642`), `granny 8` (`0.408`), `granny 10` (`1.0`).
  3. **Tighter pacing / trimmed runtime (4/5 drafts):** `granny 7` (`21.45s → 20.70s`), `granny 8` (`25.15s → 22.20s`), `granny 9` (`27.65s → 21.30s`), `granny 10` (`27.90s → 22.77s`). Sweet spot for longer skits: **`~20.7–22.8s`**.
  4. **Varied segment `[1]` `in` animations (4/5 drafts):** Swapped `Swoosh` out for variety — `Unfold (0.7s)` (`granny 6`), `Swoosh (0.7s)` (`granny 7`), `Drop down (0.83s)` (`granny 9`), `Side Slide (0.6s)` (`granny 10`).
  5. **Swapped out `face-with-tears-of-joy_1f602.png` on hooks (3/5 drafts):** Replaced with `cry main.png` (`granny 7`, `granny 10`) or dropped to leave `fire_1f525.png` solo (`granny 8`).
  6. **Dynamic subtitles compacted/edited (5/5 drafts):** `granny 6` (`56 → 9` chunks, `scale: 0.829`), `granny 7` (`67 → 8`, `scale: 0.876`), `granny 8` (`59 → 11`, `scale: 0.839`), `granny 9` (`71 → 56`), `granny 10` (`92 → 70`), keeping dead-center `x: 0.0, y: 0.0` `Poffen.otf`.
  7. **Scene-specific meme/SFX polish:**
     - `granny 6`: Swapped outro → `exit.jpg` (`1.394x`), nudged red flash (`x: -0.292, y: -0.044`, peak `0.49`), boosted `popular-riser` (`1.0`) & `target-acquired-lock` (`0.792`), lowered BGM (`0.30 → 0.216`).
     - `granny 7`: Boosted Track 0 dialogue (`1.50 → 2.129`), added 2× `clean-machine-gun-burst.mp3` (`0.326`) + 2× red flash, boosted `cod-hitmarker` (`0.629`), lowered `law-and-order-dun-dun` (`0.90 → 0.255`), swapped outro → `4292562139847143.jpg` (`Fade In 0.18s / Fade Out 0.15s`).
     - `granny 8`: Boosted BGM (`0.28 → 0.442`), added `fbi.jpg`, `Einstein.jpg`, `soldier.jpg`, `BOOM` (`0.216`), `Crystal of Faded Childhood` (`1.0`).
     - `granny 9`: Swapped outro → `44079103a2a31cdb1e07bbc42c1a4171.jpg` (`Son 😭`), added `vine-boom` (`0.26`) on `side_eye_reaction_pic_meme.jpg`, lowered `law-and-order-dun-dun` (`0.90 → 0.408`).
     - `granny 10`: Lowered red flash peak (`0.52 → 0.22`, full-frame `1.0`), shifted `faaah` (`20.6s`).
- **Validated unchanged across ALL 5 drafts (100% wins):** Black bars (`y: ±0.92`, `scale: 1.0`), `Hollywood Dusk` + `4K` (`val: 1.0`), Montserrat hook text (`size: 18, scale: 0.78, y: 0.730`, zero wording edits), `popular-riser`, `swoosh-015` pre-roll (`0.75`), `vine-boom` (`0.26`), `faaah` (`0.34`), `awkward-crickets` (`0.55`), `target-acquired-lock` (`0.85`).

### 2026-12-31 — Drafts `granny 2`, `granny 3`, `granny 4`, `granny 5` (`XSHOT V4 Clipping - Christmas` | Action-Comedy Skit Batch)
- **Repeated polish tweaks across 2–4 drafts (AI → User):**
  1. **Local `bgm/entertainment/` BGM replaced CapCut library BGM (4/4 drafts):**
     - `granny 2`: Added `The Legend of Zelda Ocarina of Time Title Theme [Koji Kondo].mp3` (`vol: 0.255`) full-length; converted `dark-souls-boss.mp3` into a `6.0s` boss sting (`4.03–10.03s`, `vol: 0.24 → 0.931`, `0.5s` fade-out).
     - `granny 3`: Replaced CapCut cached BGM → `the-saxophones-getting-louder.mp3` (`vol: 0.255`).
     - `granny 4`: Replaced CapCut cached BGM → `TSMPO.m4a` (`vol: 0.397`).
     - `granny 5`: Replaced CapCut cached BGM → `47281011d486b5453b5df3405b3974b2.mov` (`vol: 0.554`).
  2. **Main footage dialogue volume boosted (3/4 drafts):** Raised Track 0 volume from `1.0` → **`1.593`** (`granny 2`, also unmuted climax seg `[3]`), **`1.446`** (`granny 3`), **`1.624`** (`granny 5`).
  3. **`swoosh-015` pre-rolled earlier before `in:Swoosh` cut (3/4 drafts):** Shifted `0.33–0.57s` earlier (`granny 2`: `2.40s → 2.033s`, `vol: 0.70 → 1.0`; `granny 3`: `2.60s → 2.033s`; `granny 5`: `2.25s → 2.067s`). In `granny 4`, swapped `swoosh-015` for `awkward-moment.mp3` (`2.40s`, `vol: 1.0`).
  4. **3-point `KFTypeAlpha` fade curves on reaction B-rolls (3/4 drafts):**
     - `granny 3`: Added `download (33).jpg` (`11.33–11.90s`, `scale: 1.553`, `KFTypeAlpha: 0.28 → 0.64 → 0.0`) + second `vine-boom.mp3` (`0.26`); shifted outro `nig awkward face.jpg` (`y: -0.269`, `0.67s`).
     - `granny 4`: Added `absolute_sara.jpg` (`9.03–9.67s`, `scale: 1.134`, `KFTypeAlpha: 0.50 → 0.96 → 0.0`) + `vine-boom.mp3` (`0.571`); extended outro `cat pointed.jpg` (`0.8s → 1.0s`, `KFTypeAlpha: 0.50 → 0.96 → 0.0`) + `evil-cat-laugh.mp3` (`1.0`).
     - `granny 5`: Swapped `Damn.jpg` → `spider man.jpg` (`8.87–9.87s`, `1.44x/1.37y`, `KFTypeAlpha: 0.34 → 0.79 → 0.0`); boosted outro `5244796fec46e7e8c6759fc6eb34024b.jpg` alpha `0.51 → 0.93`.
  5. **Iconic/comedic SFX boosted to `0.78–1.0` + `0.3–0.5s` fade-outs on mid-clip stings (3/4 drafts):** Boosted `dark-souls-boss` (`0.931`, `0.5s` fade-out) + added `gta-v-death-sound-effect-102.mp3` (`1.0`, `0.3s` fade-out) in `granny 2`; boosted `cartoon-running` (`0.34 → 1.0`) & `mission-failed-mw2` (`0.34 → 0.775`, `0.33s` fade-out) in `granny 4`; boosted `fbi-open-up` (`0.30 → 1.0`) & `awkward-moment` (`0.85 → 1.0`) in `granny 5`.
  6. **Red flash overlay (`lv_0_20261207034935.mp4`) timing/intensity polish (3/4 drafts):** `granny 2` moved to `7.80s` (`scale: 0.537`, `pos: (0.0, 0.105)`, tighter mask `w: 0.293, h: 0.321, feather: 0.21, roundCorner: 0.47, y: 0.322`); `granny 4` shifted `+0.43s` to `12.433s`; `granny 5` lowered peak alpha `0.52 → 0.34` over a zoomed climax meme still (`1f334fee7778c81a6fd35a693987ba2a.jpg`, `scale: 0.85 → 1.72`).
  7. **Hook emoji `x` fine-tuned to line-2 width (2/4 drafts):** `granny 3` nudged `x: 0.690 → 0.668` (shorter line 2); `granny 4` nudged `x: 0.690 → 0.771` (wider line 2).
  8. **Subtitle cleanup (2/4 drafts):** `granny 2` stripped trailing periods (`.`) on 4 words; `granny 5` removed the 1 word overlapping the climax meme cutaway.
- **Validated unchanged across ALL 4 drafts (100% wins):** `Hollywood Dusk` + `4K` + `8K` filter stack (`val: 1.0`), black bars (`黑`, `y: ±0.92`, `scale: 1.0`), Montserrat hook text (`size: 18`, `scale: 0.78`, `y: 0.730`, white/gold/red color splits, `0.08` black stroke, zero wording changes), emoji choices & scale (`0.068x/0.064y`), centered 1-word-per-line `彩色弹动-2` dynamic subtitles (`Poffen.otf`, `size: 15`, `scale: 0.882`, `pos: (0.0, 0.0)`), spoiler-hook → `in:Swoosh` → climax-zoom → outro-button structure, and core SFX baselines (`vine-boom` `0.26`, `cod-hitmarker` `0.28`, `shotgun-pump-reload` `0.28`, `popular-riser` `0.85`, `record-scratch-clean` `0.35`, `awkward-crickets` `0.55`, `sad-trombone-fail` `0.32`, `faaah` `0.34`, `i-got-this-sound` `0.30`).

### 2026-12-31 — Draft `XSHOT Granny 1` (`XSHOT V4 Clipping - Christmas` | Action-Comedy Skit)
- **Polished changes made by user (AI → User):**
  1. **Filters stack (`Tracks 2–4`):** Kept `4K` (`7426678351957332497`, `val: 1.0`) and added **`Hollywood Dusk`** (`7696754195558386945`, `val: 1.0`) + **`8K`** (`7480476382338813239`, `val: 1.0`) across the full `15.50s` timeline.
  2. **Opening animation moved to story cut-in:** Removed `in:Unfold (0.5s)` from the `0.0–2.4s` spoiler hook; added `in:Swoosh (0.7s, 7274915008939561473)` onto segment `[1]` (`2.4–3.4s`) synced with `swoosh-015`.
  3. **Climax action insert + keyframed zoom + red flash (`5.0–7.3s`):** Inserted muted (`vol: 0.0`) action beat (`src=15.733s+1.367s`) + dramatic keyframed zoom (`src=17.1s+0.933s`, `1.16x → 2.90x/2.77y` with pan), layered with `overlay/lv_0_20261207034935.mp4` (`6.533–7.300s`, feathered rounded Rectangle mask, alpha `0.0 → 0.52 → 0.0`), and reframed segment `[7]` (`10.3–12.2s`, `x: -0.080, y: -0.355`) for better centering.
  4. **Hook text & emoji:** Removed quotes around `warning`, increased `font_size: 16 → 18`, nudged `y: 0.725 → 0.730`; swapped `face-with-tears-of-joy_1f602.png` → **`skull_1f480.png`** (`scale: 0.068x/0.064y`, `x: 0.690, y: 0.680`).
  5. **Centered 1-word-per-line dynamic subtitles (`Tracks 9–10`):** Replaced the 3 static lower-third (`y: -0.44`) callouts with 7 full-dialogue CapCut dynamic caption segments (`彩色弹动-2`, `res_id: 7542716463203896592`, caption anim `7362061652197380625`), dead center (`x: 0.0, y: 0.0`, `scale: 0.882`), `Poffen.otf` (`size: 15`, white fill, `0.133` black stroke, drop shadow, per-word ms timings — including `"huh"`).
  6. **Reaction B-rolls (`Track 1`):** Scaled `415246028167018569.jpg` up `1.18 → 1.44x/1.37y` (shifted `0.18s` later to `8.033–8.833s`), and added **`5244796fec46e7e8c6759fc6eb34024b.jpg`** (`14.700–15.500s`, `1.44x/1.37y`, alpha `0.0 → 0.51 → 0.0`) as a `+0.5s` outro button.
  7. **BGM & scene-matched SFX (`Tracks 11–15`):** Swapped CapCut `toy box` BGM → **`bgm/entertainment/One piece mother sea.mp4`** (`vol: 0.326`); replaced `Finger snap` with `sfx/popular-riser.mp3` (`0.0–4.7s`, `vol: 1.0`) + `sfx/awkward-moment.mp3` (`2.4–3.9s`, `vol: 1.0`); added action-matched SFX `pump-shotgun-fortnite-loud.mp3` (`5.467s`, `vol: 0.122`), `reload-gun-sound_CpHCnmK.mp3` (`6.067s`, `vol: 0.289`), and `roblox-death-sound_1_nogvyuq.mp3` (`6.367s`, `vol: 1.0`).
- **Validated unchanged (User kept):** `2.40s` spoiler hook (`src=13.2s+2.4s`), black bars (`黑`, `y: ±0.92`, `scale: 1.0`), `4K` filter, Montserrat hook font + white/gold/red color split + `0.08` black stroke, `415246028167018569.jpg` reaction still, `swoosh-015` (`vol: 0.70`), `vine-boom.mp3` (`vol: 0.26`), `huh-cat-meme.mp3` (`vol: 0.32`), and `faaah.mp3` (`vol: 0.34`).

### 2026-12-23 — Draft `terror 5` (`Terror on Tubi` | Horror / Comedy POV)
- **Polished changes made by user (AI → User):**
  1. **Opening animation & intro SFX:** Swapped `in:Unfold (0.5s)` → `in:Swoosh (0.7s)` and swapped intro SFX `awkward-moment.mp3` → `transition/snap-sound-effect.mp3` (`0–2.47s`).
  2. **BebasNeue hook sizing:** Reduced `font_size` `16 → 14` (at `scale: 1.058`) and nudged `y: 0.725 → 0.736`; removed `christmas-tree_1f384.png` overlay so the full-width 2-line hook stayed clean.
  3. **BGM:** Manually swapped to `snaptik_7492423769798085893_v3.mp4` (`vol: 0.29`, full `11.70s`).
- **Validated unchanged (User kept — high accuracy!):** `11.70s` extended duration, horizontal mirror + `1.1x` scale, slimmer black bars (`±0.935`), BOTH reaction stills (`darkest.jpg` `1.20x` & `dog shock.jpg` `1.15x`), ALL 4 swapped SFX AND exact soft volumes (`0.35`, `0.32`, `0.25`, `0.22`), hook wording & blue/green/red/white colors.

### 2026-12-23 — Draft `1223_V3` (`Terror on Tubi` | Horror / Comedy POV)
- **Polished changes made by user (AI → User):**
  1. **Duration reduced (`11.30s → 10.33s`):** Trimmed `~0.97s` off the start of `IMG_0356.MOV` (`src.start: 2.97s → 3.93s`) and shifted all synced overlays/SFX earlier by `~0.97s`.
  2. **Black bars → White bars (`白`):** Replaced both black bars with white bars (`4330735498df7bd4bf7a0108d26ea505.image`) at `y ≈ ±0.92`.
  3. **Opening animation:** Swapped `in:Unfold (0.5s)` → `in:Swoosh (0.7s)`.
  4. **Hook text & emoji spacing:** Reduced `font_size` `17 → 16` for the longer 53-char hook; nudged `skull_1f480.png` smaller & further right (`scale: 0.071 → 0.063`, `x: 0.67 → 0.794`).
  5. **Horror-matched reaction stills:** Swapped `Damn.jpg` & `bald reaction.jpg` → `darkest.jpg` & `51932201949067041.jpg` (kept scales `1.22x` / `1.15x` & fade keyframes).
  6. **SFX flow & softer mix:** Replaced intro/reveal SFX with `Finger snap` (`0–3.03s`), `vine-boom.mp3` (`3.03s`, `vol: 0.22`), `scary/horrormememusic.mp3` (`3.63s`, `vol: 0.37`), moved `dun-dun-dun-sound-effect-brass_8nFBccR.mp3` (`6.93s`, `vol: 0.19`), and lowered `yelling-chicken-aaahhhh.mp3` (`7.73s`, `vol: 0.45 → 0.25`).
  7. **BGM:** Manually swapped to `The Legend of Zelda Ocarina of Time Title Theme [Koji Kondo].mp3` (`vol: 0.29`).
- **Validated unchanged (User kept):** Un-mirrored + punch-in zoom (`1.05x → 1.16x`), cooler/moodier horror color grade (`shadow -0.45, temp -0.14, vignette 0.30`), slim bar position (`±0.92`), hook wording & yellow/red/white colors + stroke, `y: 0.725`, `skull_1f480.png`, reaction image scales (`1.22x` / `1.15x`), and `yelling-chicken-aaahhhh.mp3` exit beat.

### 2026-12-23 — Draft `1223_V2` (`Terror on Tubi` | Horror / Comedy POV)
- **Polished changes made by user (AI → User):**
  1. **Black bars:** Restored top & bottom black bars, moved slimmer toward edges (`y: -0.939` / `+0.936` vs. `1223`'s `±0.881`).
  2. **Emoji overlay:** Added `D:/Clipping/assets/emoji/EMOJI PACK IOS/loudly-crying-face_1f62d.png` (`scale: 0.071`, `x: 0.656, y: 0.683`, full duration).
  3. **Hook text:** Increased `font_size` `15 → 17` and moved higher (`y: 0.664 → 0.729`).
  4. **Reaction image:** Scaled `THE ROCK🤨.jpg` up `1.0 → 1.10`.
  5. **SFX volume mix:** Lowered `shocked-sound-effect.mp3` (`0.86 → 0.40`) and `get out.mp3` (`0.73 → 0.32`).
  6. **Exit SFX:** Added `take-off_2YqCEjc.mp3` at `8.70s–11.30s` (`vol: 0.67`).
  7. **BGM:** Manually swapped to `0e090df2709a5c1eee5accde312162a1.mp4` (`vol: 0.33`).
- **Validated unchanged (User kept):** Horizontal mirror + `1.1x` scale, warmer/brighter color grade (`shadow -0.35`, `temp +0.05`), hook text wording & red/green/white colors + black stroke, Montserrat font, swapped reaction images & timings, swapped SFX choices & timings.
