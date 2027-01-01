---
name: polish-learner
description: >-
  Inspects a user-polished CapCut draft, compares it against the AI-generated
  pre-polish snapshot to extract exact editing and recycling improvements, and
  logs categorized lessons into preferences/polish-lessons/_global.md or the
  matching niche file (preferences/polish-lessons/<niche>.md). Use whenever the
  user polishes an AI-edited or recycled CapCut draft and wants the assistant
  to learn from their tweaks.
---

# Polish Learner

Learn the user's real editing and recycling taste over time by comparing AI-generated CapCut drafts (from `capcut-editor` or `capcut-recycler`) against the user's polished versions.

## Inputs
1. The polished CapCut draft folder: `%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft\<draft-name>\draft_content.json`.
2. The AI's pre-polish snapshot: `outputs/recycle-snapshots/<draft-name>.pre-polish.json` (if missing, compare against the original base draft or conversation history and note the baseline).
3. `preferences/polish-lessons/_global.md` + the matching niche file (`preferences/polish-lessons/<niche>.md`).
4. `campaigns/current-campaign/campaign-brief.md` — to identify campaign context and keep campaign-only rules out of reusable preferences.

## Steps

1. **Inspect & Diff (Read-Only)**
   - Read the polished `draft_content.json` (`BypassSandbox: true`, strictly read-only — never modify the draft).
   - Compare every track and material against the pre-polish snapshot:
     - **Framing & Bars:** video scale, position, flip, speed, trim offsets, black bars added/removed/repositioned.
     - **Text & Emojis:** wording, `font_size`, font family, `transform.x/y`, word highlight colors, strokes/shadows, and any iOS emoji PNG overlays (`EMOJI PACK IOS`).
     - **B-roll / Reactions / Overlays:** added/swapped files, scale, position, alpha/transform keyframes.
     - **Audio (SFX & BGM):** added/removed/swapped SFX, timing shifts, **volume adjustments**, and BGM volume/swap notes.
     - **Color Grading & Effects:** Adjust layer slider changes, HSL, filters, animations, transitions.
   - Also list **what the user kept unchanged** (confirmed wins to keep repeating).

2. **Categorize What Was Learned**
   Separate findings cleanly so style rules stay accurate across different niches:
   - **Global Defaults (`preferences/polish-lessons/_global.md`):** Rules that apply to almost any Short (e.g., SFX volume mixing baselines, iOS emoji PNG overlays instead of raw Unicode text emojis).
   - **Niche-Specific (`preferences/polish-lessons/<niche>.md`):** Rules tied strictly to the clip's niche (`meme-entertainment`, `podcasts-interviews`, `gaming`, `live-streaming`, `creator-dedicated`, `in-real-life`, `toy-theme-page`, `sports-debate`, `aura-highlights-lifestyle`, `beauty-product`, `game-show-challenges`). Create a new niche file if a brand-new niche appears.
   - **Campaign-Only Notes (Do NOT generalize):** Brand-specific assets, handles, or campaign hooks stay in `campaigns/current-campaign/`, not in reusable preferences.

3. **Update `preferences/polish-lessons/`**
   - Promote clear, repeatable preferences into **Global Defaults** (`_global.md`) or the matching niche file (`<niche>.md`), updating existing bullets if the user refined a previous preference.
   - Append a concise entry under **Polish Session Log** inside the matching `<niche>.md` with the date, draft name, campaign, tone modifier (if any), exact AI → User diffs, and confirmed unchanged items.
   - Keep entries concrete and measurable (exact scales, `y` positions, `font_size`, SFX volumes, asset paths) — never invent or guess reasons not supported by the diff.

4. **Summarize Back to the User**
   - Give a short, plain-English list of:
     1. Exact polish tweaks detected.
     2. Which rules were saved under `_global.md` vs. `<niche>.md`.
     3. What will automatically be applied differently on the next draft.
