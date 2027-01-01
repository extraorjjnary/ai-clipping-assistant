# Global Editing Style Defaults (`_global.md`)

Shared YouTube Shorts rules that apply across every niche unless a specific niche file (`preferences/editing-style/<niche>.md`), the active campaign brief (`campaigns/current-campaign/campaign-brief.md`), or an explicit user prompt overrides them.

> **Priority Order (highest wins):**
> 1. Active `campaigns/current-campaign/campaign-brief.md` (mandatory rules, restrictions, disclosures, licensing)
> 2. Explicit user prompt / `viral-references/` format (when explicitly requested for that campaign)
> 3. Matching niche file (`preferences/editing-style/<niche>.md` + `preferences/polish-lessons/<niche>.md`)
> 4. Global defaults (`preferences/editing-style/_global.md` + `preferences/polish-lessons/_global.md`)

---

## 1. Platform & Format
- **Target platform:** YouTube Shorts only (unless the user explicitly asks for TikTok or Reels).
- **Canvas:** `1080x1920` (`9:16` vertical), `30 fps` default (`60 fps` for fast gaming gameplay).
- **Typical duration:** `10–20s` standard sweet spot (`10–15s` tight punchline/unboxing; `20–30s` story/podcast setup; `50–55s` only for high-retention IRL streamer narrative arcs like `@deagzzzshorts`).
- **Pacing:** Trim dead space aggressively; keep the viewer hooked within the first `0–2s`.

## 2. Mixed-Channel Classification Protocol
Because several channels mix vibes (e.g., `@vexora214` posts meme/entertainment, game-show, IRL, wholesome, and sad-story clips; `@emiruverse` blends creator-dedicated, gaming, and live-streaming), **always classify per clip/campaign**:
1. Pick **1 Primary Niche** file from `preferences/editing-style/` based on the clip's visuals, transcript, and active `campaign-brief.md`.
2. Add an optional **Tone Modifier** when helpful (e.g., `wholesome`, `sad-story`, `horror`, `meme`, `brand-promo`, `hype`).
3. Confirm the selected niche + tone modifier before building drafts unless the user explicitly told you to proceed end-to-end.

## 3. Typography & iOS Emoji Rules
- **No raw Unicode emojis inside CapCut text JSON.** Always overlay a verified PNG from `D:\Clipping\assets\emoji\EMOJI PACK IOS\` on a video track above the text (or omit the emoji when a 2-line `BebasNeue` hook already fills the width cleanly).
- **Hook text:** Bold sans-serif (`Montserrat` or condensed `BebasNeue`) with multi-color semantic keyword highlights (White base + Yellow / Cyan / Red / Green / Pink highlights) and a clean black outline stroke (`width: 0.06–0.08`, no stroke on pure black bars when using `BebasNeue`).
  - `Montserrat` (`scale ≈ 0.78`): `font_size: 17` for `~40–45` chars; `font_size: 16` for `~50+` chars.
  - `BebasNeue` (`scale ≈ 1.06`): `font_size: 14` for `~45–55` char 2-line hooks (`y ≈ 0.735`).
- **Spoken-dialogue subtitles:**
  - **AI / Whisper selective captions (in draft JSON):** Lower-center safe zone (`y ≈ -0.44`), smaller UI-friendly size (`font_size: 9.5–11.5`, `scale: 0.72–0.82`), short/wrapped 1–2 word chunks (never a wide line crowding mobile edges), `0.06–0.08` black stroke, and highlight only key spoken beats.
  - **Manual CapCut Auto Captions (user in CapCut):** Centered (`y ≈ 0.0`) with the `Color Bounce` template.
- **Framing bar cache paths (verified local CapCut onlineMaterial):**
  - Black bar (`黑`): `C:/Users/HP/AppData/Local/CapCut/User Data/Cache/onlineMaterial/6b7bf75572a539075789f521ec30fec3.image`
  - White bar (`白`): `C:/Users/HP/AppData/Local/CapCut/User Data/Cache/onlineMaterial/4330735498df7bd4bf7a0108d26ea505.image`

## 4. Audio, Assets & External Sourcing Policy
- **Local asset library (`D:\Clipping\assets\`):** Verified inventory in `preferences/asset-catalog.md`. Never rename or move files in `D:\Clipping\assets\` (doing so breaks older CapCut draft links).
- **Verified CapCut cached audio:** Reuse tracks indexed in `preferences/asset-catalog.md` (with `music_id`, cached path, duration, and typical volume). When a clip needs a new **uncached** track from CapCut's library, suggest exact search terms/moods for the user to add inside CapCut.
- **BGM licensing guardrail:** Many files in `D:\Clipping\assets\bgm\` are commercial songs. Always check `campaign-brief.md` before using them; prefer CapCut's licensed library or no-copyright tracks when unsure.
- **SFX volume baseline:** Start meme/entertainment SFX subtle (`0.20–0.38`) so dialogue stays crisp; boost risers, flashes, snaps, and gaming/stadium SFX (`0.55–1.0+`) when cutting through loud source audio (check each niche file for exact ranges).
- **External B-roll & overlays (Pinterest / YouTube):**
  - When local assets don't match a specific scene or mentioned person, source **Pinterest** stills or **YouTube** B-roll/overlay templates.
  - Always check `campaign-brief.md` licensing first.
  - Save campaign/clip-specific downloads into `campaigns/current-campaign/broll/` (auto-cleared on `/campaign-reset`). Only add reusable staples to `D:\Clipping\assets\` with explicit user approval.

## 5. CapCut Draft Safety & Anti-Duplicate Standards
- **One separate CapCut project folder per clip** (never pack multiple clips into a single multi-timeline CapCut project).
- **CapCut must be closed** (`Get-Process CapCut -ErrorAction SilentlyContinue`) before writing or registering any draft.
- **Never modify existing/original user drafts.** Write new drafts cleanly, keep `d["id"]` synced across `draft_content.json`, `template-2.tmp`, and `Timelines/<id>/`, save a pre-polish snapshot to `outputs/recycle-snapshots/<draft>.pre-polish.json`, and register in `root_meta_info.json`.
- **Anti-duplicate recycling swaps (when creating 2–3x variations):** Vary total duration (`±0.5–1.0s`), swap opening `in` animation (`Unfold` ↔ `Swoosh`), swap hook wording/colors/emoji, swap black ↔ white bar (on barred niches), mirror/scale (only when no text/logos break), swap reaction stills/SFX, and shift color grade subtly.

## 6. Available Niche Style Files
- `meme-entertainment.md` — Meme, comedy, horror-comedy, viral POV, reaction Shorts
- `podcasts-interviews.md` — Podcast & interview clips (single-cam, 50/50 split-screen, brand/narrator intros)
- `gaming.md` — Pure gameplay, game reviews, debut trailers, high-skill montages
- `live-streaming.md` — Live-streamer gaming/variety moments (facecam + game split-screen)
- `creator-dedicated.md` — Dedicated fan/clipping pages for one creator or group (e.g., CORE Boys, TJR, Emiru, Coco Jones)
- `in-real-life.md` — IRL streamers, street encounters, wholesome/sad-story moments
- `toy-theme-page.md` — Toy unboxing, blind boxes, miniature dolls, tactile ASMR reveals
- `sports-debate.md` — Boxing/UFC/sports debate topics, athlete news, promo cuts
- `aura-highlights-lifestyle.md` — Mindset, founder aura, mentality montages, luxury lifestyle edits
- `beauty-product.md` — Beauty/self-care/brand-promo product showcases
- `game-show-challenges.md` — Competition shows (`Beast Games`), food/studio challenges (`Bad Taste`), & blind-dating lineup shows
