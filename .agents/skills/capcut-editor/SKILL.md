---
name: capcut-editor
description: >-
  Scans or plays long-form source footage to find strong clips, classifies each
  clip's primary niche and optional tone modifier, sources verified local,
  CapCut-cached, and external (Pinterest/YouTube) B-roll assets, and builds full
  CapCut drafts from scratch following preferences/editing-style/ and
  preferences/polish-lessons/ while complying with campaign-brief.md.
---

# CapCut Editor (Long-Form Clip Finder + Full AI Edit)

Turn raw campaign or long-form footage into ready-to-polish **CapCut drafts** tailored to the clip's exact niche style and active campaign rules. *(For duplicating an already-finished clip 2–3x, use `capcut-recycler` instead.)*

## Inputs (read every run)

1. `campaigns/current-campaign/campaign-brief.md` — mandatory rules, restrictions, handles, hashtags, CTAs, disclosures, and audio licensing (always highest priority).
2. Optional `campaigns/current-campaign/viral-references/` & `viral-references.md` — use **only** when the user explicitly points to a special viral format/reference for the current campaign.
3. `preferences/editing-style/_global.md` + matching `<niche>.md`.
4. `preferences/polish-lessons/_global.md` + matching `<niche>.md`.
5. `preferences/asset-catalog.md` — verified local assets (`D:\Clipping\assets\`) and verified CapCut cached audio.
6. Source footage (local files in `footage/` or URL/path specified by the user).

## Steps

### 1. Find & Cut Strong Moments (Long-Form Footage)
- Inspect duration/resolution with `ffprobe`.
- For long-form videos, scan speech via `faster-whisper` word timestamps and/or sample visual frames to locate the highest-retention hooks, emotional turns, reveals, or punchlines.
- Trim rough cuts (preserving full context & clean sentence boundaries) into `outputs/rough-cuts/` when needed. Never modify or delete original source footage.

### 2. Classify Niche & Confirm Editing Style
Because some channels mix vibes (e.g., meme + entertainment + wholesome + sad story), classify **per clip/campaign**:
1. Select **1 Primary Niche** from `preferences/editing-style/`:
   `meme-entertainment`, `podcasts-interviews`, `gaming`, `live-streaming`, `creator-dedicated`, `in-real-life`, `toy-theme-page`, `sports-debate`, `aura-highlights-lifestyle`, `beauty-product`, `game-show-challenges`.
2. Add an optional **Tone Modifier** when helpful (e.g., `+ horror`, `+ wholesome`, `+ sad-story`, `+ brand-promo`, `+ asmr-unboxing`).
3. Confirm the selected niche + tone modifier with the user before building drafts (unless the user explicitly asked to proceed end-to-end without pausing).

### 3. Source Assets & Check Licensing
- **Local first:** Pick verified SFX, B-rolls, overlays, and iOS emoji PNGs from `preferences/asset-catalog.md`. Never invent filenames or put raw Unicode emojis inside CapCut text JSON.
- **BGM / CapCut library audio:**
  - Respect `campaign-brief.md` licensing rules (many files in `D:\Clipping\assets\bgm\` are commercial songs).
  - Automatically reuse verified **CapCut cached library tracks** indexed in `preferences/asset-catalog.md` when they fit the niche.
  - If a clip needs a new **uncached** CapCut library track, suggest exact search keywords/moods for the user to add manually in CapCut.
- **External B-roll & overlays (Pinterest / YouTube):**
  - For scene-specific stills or mentioned people/products, search **Pinterest.com**; for video B-roll, person clips, or overlay templates, search **YouTube**.
  - Check `campaign-brief.md` licensing & UGC credit rules **before** downloading.
  - Save campaign/clip-specific downloads to **`campaigns/current-campaign/broll/`** (auto-cleared on `/campaign-reset`). Never add files into `D:\Clipping\assets\` without explicit user approval.

### 4. Pre-Flight Safety & Build CapCut Draft
- **Check CapCut is closed:** `Get-Process CapCut -ErrorAction SilentlyContinue`. If running, do **not** kill it — ask the user to save and fully exit CapCut first.
- **One separate CapCut project folder per clip** (e.g., `<campaign> 1`, `<campaign> 2`) — never pack multiple clips into one multi-timeline CapCut project.
- **Never modify existing user drafts.**
- Apply the matching niche style's exact framing/bars, duration target, pacing/cuts, hook & subtitle typography, iOS emoji PNG alignment, color grade/filters, transitions, and SFX/BGM volumes.
- Keep `d["id"]` synced across `draft_content.json`, `template-2.tmp`, and `Timelines/<id>/`, and register cleanly in `root_meta_info.json` (after backing it up to scratch).
- Save a clean pre-polish snapshot to `outputs/recycle-snapshots/<draft-name>.pre-polish.json` so `polish-learner` can diff manual user tweaks later.

### 5. Verify & Hand Back
- Run a read-only verification script confirming:
  - Every referenced media/audio/emoji path exists on disk (`os.path.exists`).
  - Text style ranges cover `0..len(text)`.
  - `template-2.tmp` matches `draft_content.json`.
  - `root_meta_info.json` parses cleanly with the new draft registered.
- Summarize the draft name, chosen niche + tone modifier, key assets used, and any BGM/track suggestions for manual swapping.
- Remind the user to **visually inspect the draft in CapCut**, then run **`/polish-learner`** after polishing (or **`/upload-captions`** after exporting).
