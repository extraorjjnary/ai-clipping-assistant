# AI Clipping Assistant

A CapCut clipping, editing, recycling, and campaign-compliance assistant for YouTube Shorts content-reward campaigns.

## How the Workflow Works

1. **Campaign Guidelines (`campaign-reader`)**
   - Drop or paste a campaign's rules into `campaigns/current-campaign/source-guidelines/`. The assistant builds `campaigns/current-campaign/campaign-brief.md` with mandatory rules, hook ideas, banned terms, and a pre-upload checklist.
2. **Optional Viral Reference (`viral-references/`)**
   - Only applied when you explicitly point to a special editing format or reference clip for the campaign.
3. **Long-Form Clip Finding & Full CapCut Edit (`capcut-editor`)**
   - Scans/plays source footage to cut strong moments, classifies primary niche + optional tone modifier, sources verified local, CapCut-cached, or external (`campaigns/current-campaign/broll/`) assets, and builds separate CapCut drafts per clip using `preferences/editing-style/` and `preferences/polish-lessons/`.
4. **Optional 2–3x Recycling (`capcut-recycler`)**
   - Close CapCut and duplicate a finished draft into **2–3 distinct recycled drafts** (`_V2`, `_V3`, `_V4`) without touching your original draft.
5. **Polish & Learn (`polish-learner`)**
   - Play each draft in CapCut, polish anything that needs tweaking, and invoke `/polish-learner`. It diffs your tweaks and logs them into `preferences/polish-lessons/_global.md` or `<niche>.md`.
6. **Upload Captions Pack (`upload-captions`)**
   - After exporting, generate hookable `<=100`-char YouTube Shorts titles, CTAs, shared descriptions, hashtags, tags, disclaimers, and smart multi-account distribution (saved to `outputs/captions/`).

## Key Folders

- `.agents/skills/` — Active skills (`campaign-reader`, `capcut-editor`, `capcut-recycler`, `polish-learner`, `upload-captions`, `campaign-reset`).
- `campaigns/current-campaign/` — Active campaign brief, `source-guidelines/`, optional `viral-references/`, and clip-specific external B-roll (`broll/`).
- `campaigns/archive/` — Completed campaigns moved here via `campaign-reader`.
- `footage/` — Drop raw long-form source footage here (contents are gitignored).
- `preferences/` — Niche editing styles (`editing-style/`), per-niche learned polish rules (`polish-lessons/`), and deep verified asset catalog (`asset-catalog.md`).
- `outputs/` — Final upload caption packs (`captions/`), rough cuts (`rough-cuts/`), and pre-polish draft snapshots (`recycle-snapshots/`).

## Setup & Requirements

Before using this workflow on a new machine, install the following:

1. **AI Assistant (supporting `AGENTS.md` and `.agents/skills/`)**
   - Open this repository folder as your workspace (for example, in Antigravity) so the rules and skills load automatically.
2. **CapCut Desktop**
   - Required to open, preview, polish, and export the generated drafts.
3. **Python (3.10+ recommended; built with 3.12)**
   - Install from python.org (on Windows, check **Add Python to PATH**).
4. **FFmpeg & FFprobe**
   - Required for probing, trimming, and inspecting video/audio files.
   - Windows quick install: `winget install Gyan.FFmpeg`
5. **Create a Python virtual environment & install packages**
   Run inside the project folder:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install faster-whisper yt-dlp edge-tts
   ```
   - `faster-whisper` — transcribes footage for clip finding and captions
   - `yt-dlp` — downloads external YouTube/reference B-roll clips
   - `edge-tts` — optional text-to-speech voiceovers
6. **Set up your own local assets**
   - Personal media files (SFX, BGM, overlays, B-roll, emojis) are **not** included in this repo. Create your own local assets folder and update `preferences/asset-catalog.md` (or ask your AI assistant to scan and rebuild it for your folder).

### Starting Directory Structure

The starter folders are already included in this repo (tracked via empty `.gitkeep` files, while real campaign files and videos stay gitignored):

```text
campaigns/
  archive/
  current-campaign/
    broll/
    source-guidelines/
    viral-references/
footage/
outputs/
  captions/
  recycle-snapshots/
  rough-cuts/
```
