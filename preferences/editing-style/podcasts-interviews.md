# Editing Style: Podcasts / Interviews (`podcasts-interviews.md`)

**Reference Channels:** `@MicCheckCuts214` (*Read The Room Podcast* — `UaCWcNFUt4Q`, `iry154IV6kA`, `3jI_-QLqsnU`), Direct Short #2 (`ft6m7fAmor0`, Speed on *Aspire with Emma Grede*), Direct Short #3 (`_phjn4bI6RY`, Clix on *Read The Room*).
**Matched Local CapCut Drafts:** `kitsch 1–3 edit` (podcast + brand-promo), `howard 1–4` (long-form political/business interview).

---

## 1. Scope & Tone Modifiers
Used for podcast soundbites, creator/celebrity interviews, business talks, and storytelling clips.
- **`+ brand-promo` modifier:** Keep logos/products 100% uncropped & un-mirrored; optionally add `edge-tts` (`en-US-AndrewNeural`) intro + `Green Screen Circle with Arrow` callout (see `beauty-product.md`).
- **`+ lore-montage` modifier (`ft6m7fAmor0`):** Act 1 dialogue + B-roll (`0–11s`), Act 2 pure emotional music/proof montage (`12–21s`) of the person/goal mentioned.
- **`+ raw-minimalist` modifier (`_phjn4bI6RY`):** Single continuous talking-head shot (`15s`), zero B-roll, relying on a strong age/money/contrarian hook + subtle music swell.

## 2. Framing & Visual Polish
Choose one of 3 verified layouts:
1. **White-Bar Single-Cam (`UaCWcNFUt4Q`) or Black-Bar Single-Cam (`_phjn4bI6RY`, `ft6m7fAmor0`):** Centered `16:9` / `1:1` video framed by solid white (`y ≈ ±0.90–0.92`) or black bars (`y ≈ ±0.92–0.945`). Never mirror when podcast signage, brand names, or lower-thirds appear.
2. **50/50 Vertical Split-Screen (`iry154IV6kA`, `3jI_-QLqsnU`):** Slim **white top bar** + top speaker cam + bottom **reaction cam OR continuous context IRL/B-roll footage**.
3. **Full-Screen Interview (`howard 1–4`):** Clean `1.1x` vertical crop with subtle lower-third guest identifier (`Howard Lutnick | US Commerce Secretary`, `fs: 7.5, scale: 0.76, y: -0.58`).
- **Color Grade:** Natural, clean, slightly sharpened studio look (`4K` + `8K` filters). Avoid harsh teal/orange or over-contrast grading on indoor podcasts.

## 3. Pacing & Structure
- **Ideal duration:** `15–22s` for punchy soundbites (`60–80s` only for high-authority long-form interview clips like `howard 1–4`).
- **Visual refresh:** Either let continuous 2-cam / context split-screen carry the clip, OR interrupt single-cam monologues with brief (`0.6–1.5s`) cutaway B-roll / meme stills on nouns and punchlines (`0:10`, `0:14`), plus occasional `1.85x–2.32x` reaction punch-in zooms.

## 4. Hooks, Subtitles & Emojis
- **Top Hook:**
  - *White top bar:* Bold condensed **black text** (1 line clean, or 2 lines with blue/yellow/red keyword accents + iOS emoji).
  - *Black top bar:* Bold white text with multi-color keyword accents (red/cyan/yellow/purple/green) + iOS emoji (`fs: 16–17`, `scale: 0.78–0.80`, `y ≈ 0.715–0.745`).
- **Subtitles:**
  - *Split-screen layout:* Centered directly on the **50/50 seam**, 1-word bold sans-serif alternating white/cyan/yellow with thick black outline.
  - *Single-cam layout:* Lower-center (`y ≈ -0.44` AI Whisper, `y ≈ 0.0` manual CapCut auto-captions), 1-word pop captions (or understated clean white on minimalist clips).

## 5. B-Roll, Overlays & External Sourcing
- **External B-Roll (key podcast strength!):** When a speaker mentions a specific person, company, stat, or event, fetch accurate still photos via **Pinterest** or relevant video clips via **YouTube** into `campaigns/current-campaign/broll/` (check `campaign-brief.md` licensing first).
- **Local meme cutaways:** `download_1.jpg` / `312f213a2468d74a.jpg` (`Stonks`), `★ NEWTON 🍎 ★.jpg`, `Einstein.jpg`, `question mark.jpg`, `i see you.jpg`, `pointing.jpg`, `wow speed.jpg`, `nig awkward face.jpg`.
- **Callout overlay:** `Green Screen Circle with Arrow` for pointing at products/signage during intros.

## 6. Audio, SFX & BGM
- **BGM:** Low-volume chill ambient hip-hop, lo-fi synth, or rising motivational track tucked cleanly under studio dialogue (`vol: 0.18–0.30`; up to `0.41–0.50` only during outro montages).
- **SFX:** Keep minimal on serious/interview clips (`camera-flash`, `fast-swish`, subtle `snap`). On comedic podcast cuts: `awkward-moment.mp3` (`1.0`), `vine-boom.mp3` (`0.24–0.26`), `wow anime.mp3` (`0.45–0.55`), `absolute-cinema-meme.mp3` (`0.41`), `cash-register-sound-fx.mp3` (`0.55`).
- **Optional AI Narrator Intro:** `edge-tts` male voice (`en-US-AndrewNeural`, `vol: 1.0`) over muted opening `0–3.5s` when context is needed.

## 7. Do's & Don'ts
- **Do:** Keep speaker faces, podcast signage, and guest names crisp and uncropped.
- **Do:** Use bottom-half continuous context footage (50/50 split) whenever a podcast tells a story about another clip/person.
- **Don't:** Over-edit serious business/interview clips with loud goofy meme SFX.
