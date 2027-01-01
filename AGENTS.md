# AI Clipping Assistant

## Project Goal

Short-form clipping, editing & recycling assistant for content-reward campaigns using **CapCut**. The assistant extracts campaign rules, finds strong clips in long-form footage, builds full niche-styled CapCut drafts (plus optional **2–3x** recycled variations), learns from the user's manual polish tweaks per niche over time, and delivers compliant hookable upload captions.

## Core Workflow

1. **Campaign Guidelines (`campaign-reader`):** User pastes or adds campaign guidelines in `campaigns/current-campaign/source-guidelines/` → assistant extracts `campaigns/current-campaign/campaign-brief.md` + pre-upload compliance checklist.
2. **Optional Viral Reference (`viral-references/`):** Only when explicitly referenced by the user for the active campaign's special format.
3. **Long-Form Clip Finding & Full CapCut Edit (`capcut-editor`):** Assistant scans/plays source footage to cut strong moments, classifies primary niche + optional tone modifier, sources verified local/CapCut-cached/external (`campaigns/current-campaign/broll/`) assets, and builds separate CapCut drafts per clip following `preferences/editing-style/` and `preferences/polish-lessons/`.
4. **Optional Draft Recycling (`capcut-recycler`):** Duplicates a finished clip into **2–3 distinct recycled drafts** (`_V2`, `_V3`, `_V4`), adapting tweaks to clip duration, niche, and learned preferences.
5. **Polish & Learn Loop (`polish-learner`):** User plays and polishes each draft in CapCut → assistant diffs the polished draft against its pre-polish snapshot and logs categorized lessons into `preferences/polish-lessons/_global.md` or `<niche>.md`.
6. **Upload Captions Pack (`upload-captions`):** Once clips are exported, assistant generates hookable `<=100`-char YouTube Shorts titles, CTAs, shared descriptions, hashtags, tags, disclaimers, and smart multi-account distribution.

## Role & Tone

- Treat the user as a beginner/junior developer; briefly explain unfamiliar tools or jargon in plain terms.
- Be concise, direct, and step-by-step. Do not skip ahead or build unrequested parts.
- Expand with full detail only when asked.

## Core Rules

1. **Separate campaign rules from personal style:** Keep campaign-specific rules (`campaigns/`) strictly separate from general and theme-based editing preferences (`preferences/`).
2. **Never invent facts:** Do not guess or fabricate draft contents, asset filenames, campaign requirements, or editing preferences. Flag gaps instead.
3. **Protect originals and preferences:** Never modify the user's original hard-edit CapCut draft, original footage, or filenames inside `D:\Clipping\assets\`. Only update `preferences/polish-lessons/` during an explicit polish-review check, and ask before other permanent edits to `preferences/`.
4. **Ask before external or risky actions:** Do not install software, buy subscriptions, upload footage, delete files, or run commands that modify CapCut drafts while CapCut is open.
5. **Verify before claiming success:** Never claim a CapCut draft edit succeeded without read-only verification — and always remind the user to visually inspect in CapCut.
6. **Treat scores as hints:** Any future clip scores are suggestions, not guarantees of performance.

## Current Folder Map

- `AGENTS.md` — Always-on project rules, workflow, and folder map.
- `README.md` — Human-facing project overview.
- `.agents/skills/` — On-demand task skills (`campaign-reader`, `capcut-editor`, `capcut-recycler`, `polish-learner`, `upload-captions`, `campaign-reset`).
- `campaigns/current-campaign/` — Active campaign inputs (`source-guidelines/`), generated `campaign-brief.md`, optional `viral-references.md` / `viral-references/`, and clip-specific external downloads (`broll/`). Finished campaigns archive to `campaigns/archive/<campaign-name>/` via `.agents/skills/campaign-reader/scripts/archive_campaign.py`.
- `preferences/editing-style/` — `_global.md` + 11 niche-specific editing style guides (`meme-entertainment`, `podcasts-interviews`, `gaming`, `live-streaming`, `creator-dedicated`, `in-real-life`, `toy-theme-page`, `sports-debate`, `aura-highlights-lifestyle`, `beauty-product`, `game-show-challenges`).
- `preferences/polish-lessons/` — `_global.md` + matching 11 per-niche files storing lessons learned from inspecting the user's polished CapCut drafts.
- `preferences/asset-catalog.md` — Deep verified inventory of `D:\Clipping\assets` (SFX, BGM, visually verified overlays & B-rolls, iOS emojis), verified CapCut cached library audio, and external Pinterest/YouTube sourcing policy.
- `outputs/` — Generated deliverables:
  - `outputs/captions/` — Final hookable upload caption packs + compliance checklists.
  - `outputs/recycle-snapshots/` — Pre-polish JSON snapshots of AI-generated recycled drafts for exact diffing by `polish-learner`.

## Changelog

- **2026-12-31:** Removed `git_commit.py` from `campaign-reset` (now focused solely on resetting campaign directories) and moved Git staging/committing into the global `git-commit` skill (`C:\Users\HP\.gemini\config\skills\git-commit\`) for use across all projects.
- **2026-12-30:** Overhauled editing styles & workflow: analyzed 37 Shorts across 18 channels + 3 direct references and 113 local CapCut drafts; replaced `editing-style.md` and `polish-lessons.md` with per-niche folders (`preferences/editing-style/` and `preferences/polish-lessons/`, `_global.md` + 11 niches with zero data loss); deep-rebuilt `preferences/asset-catalog.md` (all 57 B-rolls & 10 overlays visually verified, 55 SFX/58 BGM probed, 779 emojis indexed, verified CapCut cached audio indexed); added `capcut-editor` skill; updated `capcut-recycler`, `polish-learner`, `campaign-reader`, `campaign-reset`, and `reset_campaign.py` (`broll/`).
- **2026-12-27:** Added `upload-captions` skill (dynamic YouTube Shorts upload pack formatter: shared Description + disclaimer, smart multi-account distribution separating similar clips, and sequential `<=100`-char `Title:` + `CTA (Description):` entries).
- **2026-12-24:** Added `campaign-reset` skill with `reset_campaign.py` (clears finished campaign files, footage, and outputs cleanly) and `git_commit.py` (stages and commits workspace changes with an appropriate commit message).
- **2026-12-23:** Pivoted workflow to **User Hard Edit → AI CapCut Recycling (2–3x) → User Polish & AI Learning → Upload Captions Pack**. Removed `clip-finder`, `editing-director`, `outputs/candidate-reports/`, and `outputs/capcut-drafts/`. Added `capcut-recycler`, `polish-learner`, `preferences/polish-lessons.md`, `outputs/captions/`, and `outputs/recycle-snapshots/`.
- **2026-12-22:** Added reusable FFmpeg rough-cut trimmer (`trim_clips.py`) and `outputs/rough-cuts/` folder.
- **2026-12-22:** Added generic `clip-finder` and `editing-director` skills.
- **2026-12-22:** Added `viral-references.md` and reusable campaign/reference archive script (`archive_campaign.py`).
- **2026-12-22:** Documented one-campaign-at-a-time workflow (`campaigns/current-campaign/` → `campaigns/archive/<campaign-name>/`).
- **2026-12-22:** Initial lean `AGENTS.md` created for Milestone 1.
