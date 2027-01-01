---
name: capcut-recycler
description: >-
  Duplicates a user's finished hard-edit CapCut draft into 2-3 distinct recycled
  CapCut drafts using the active campaign brief, personal preferences, learned
  polish lessons, and verified assets, then produces compliant upload captions
  when recycling is complete. Use when recycling a CapCut draft or generating
  final upload captions for finished recycled clips.
---

# CapCut Recycler

Recycle the user's finished hard-edit CapCut draft into **2–3 distinct variations** directly inside CapCut, then deliver ready-to-paste compliant upload captions once all variations are complete.

## Inputs (read every run)
1. `campaigns/current-campaign/campaign-brief.md` — mandatory campaign rules, hook ideas, handles, hashtags, CTAs, and prohibited terms (always overrides preferences on conflicts).
2. `preferences/editing-style/_global.md` + matching `<niche>.md` — personal Shorts defaults and niche-specific rules.
3. `preferences/polish-lessons/_global.md` + matching `<niche>.md` — learned global and niche-specific tweaks from past polishes.
4. `preferences/asset-catalog.md` — verified filenames in `D:\Clipping\assets` (SFX, B-roll/reactions, overlays, iOS emojis) and verified CapCut cached audio. Never invent filenames.
5. Target CapCut draft folder under `%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft\<draft-name>\`.

> **Role note:** Use `capcut-recycler` as the **optional 2–3x variation mode** after a clip is finished (either your own hard edit or a draft created by `capcut-editor`). For creating full CapCut drafts from scratch or finding clips in long-form footage, use `capcut-editor`.

## Part A: Recycle a Finished Hard-Edit Draft (1 version at a time or 2–3x batch)

### 1. Pre-Flight Safety Checks
- **Check CapCut is closed:** Run `Get-Process CapCut -ErrorAction SilentlyContinue` (`BypassSandbox: true`). If any CapCut process is running, **do NOT kill it** — ask the user to save, fully exit CapCut (including system tray), and confirm before modifying anything.
- **Inspect the source draft (read-only):** Read `draft_content.json` and identify tracks/segments by **material path or type** (never by hardcoded track index). Note the clip's duration, theme/category, existing assets, and any campaign-brief rules (flag if multi-variation policy is unstated).
- **Never modify the original hard-edit draft.** Always use **one separate CapCut project folder per clip** (e.g., `<draft>_V2`, `<draft>_V3`, or sequential names like `terror 5`, `tubi mentality 2`) — never pack multiple clips into one multi-timeline CapCut project. Separate projects isolate crashes/autosaves, keep `polish-learner` diffs clean, and avoid CapCut multi-timeline ID mismatches.

### 2. Design Distinct Variations (Adapt to Duration & Theme)
Choose **at least 4–6 meaningful swaps** per recycled draft so each version avoids duplicate detection / 0-view jail, applying `preferences/polish-lessons/_global.md` and `preferences/polish-lessons/<niche>.md`:
- **Hook text & styling:** Fresh campaign-compliant hook wording, clean keyword color splits, black stroke (`0.08`), `font_size: 17` (or matching theme), positioned cleanly in the safe/bar zone.
- **iOS emoji PNG overlay:** If the hook uses an emoji, add a PNG from `D:\Clipping\assets\emoji\EMOJI PACK IOS\` on a video track above text (`scale ≈ 0.07`) instead of raw Unicode inside CapCut text JSON.
- **Framing & orientation:** Vary horizontal mirroring (`flip.horizontal`), scale (`~1.05–1.15`), subtle punch-in zoom, or black-bar thickness (`y ≈ ±0.88` vs `±0.94`) according to theme lessons (do not remove black bars on themes where captions rely on them).
- **Reaction / B-roll / overlay swaps:** Swap to unused verified files from `D:\Clipping\assets\b-rolls\` or `overlay\`, probing real `width`/`height` with `ffprobe` and scaling cleanly (`~1.10–1.30`) while preserving alpha fade keyframes.
- **SFX & BGM by niche:** For entertainment/meme drafts, swap SFX to unused verified files from `D:\Clipping\assets\sfx\`, probing real duration in microseconds (`duration_us`) with `ffprobe`, clamping `new_dur = min(file_dur, slot_dur)`, defaulting volume to **`0.20–0.38`**, and leaving BGM for the user to swap manually. For gaming / toy / non-entertainment drafts, reuse verified CapCut cached library BGM/SFX from `preferences/asset-catalog.md` (respecting `preferences/editing-style/<niche>.md` and `campaign-brief.md`).
- **Color grade shift:** Subtly vary the existing Adjust layer (e.g., warmer/brighter vs. cooler/moodier `shadow`, `temperature`, `vignetting`) without wrecking the look.

### 3. Back Up, Copy, Edit & Register
1. Back up `root_meta_info.json` to the conversation scratch folder (`root_meta_info.backup.json`).
2. Copy `<draft>` → `<draft>_V<n>` (or sequential campaign name) and remove `.locked` and `draft_content.json.bak` inside the copy only.
3. **Keep `d["id"]` synced with `Timelines/`:** Never randomize `d["id"]` without also updating `Timelines/project.json`, `timeline_layout.json`, and renaming the `Timelines/<id>/` folder. Safest approach: keep the copied folder's existing `d["id"]` and write identical `utf-8` (no BOM, `ensure_ascii=False`) bytes to:
   - `<draft>_V<n>\draft_content.json`
   - `<draft>_V<n>\template-2.tmp`
   - `<draft>_V<n>\Timelines\<id>\draft_content.json`, `template-2.tmp`, and `template.tmp`
4. Save a clean pre-polish snapshot to `outputs/recycle-snapshots/<draft>_V<n>.pre-polish.json` so `polish-learner` can diff the user's manual tweaks later.
5. Update `<draft>_V<n>\draft_meta_info.json` (new uppercase UUID `draft_id`, `draft_name`, `draft_fold_path`, timestamps, `tm_duration`) and prepend a matching entry at index `0` of `root_meta_info.json` (`all_draft_store` + update `draft_ids`).

### 4. Verify & Hand Back
- Run a read-only verification script confirming:
  - All modified fields, style ranges covering `0..len(text)`, and every new asset path exists on disk (`os.path.exists`).
  - `template-2.tmp` matches `draft_content.json`.
  - Original `<draft>\draft_content.json` is completely untouched (same `LastWriteTime` and byte length).
  - `root_meta_info.json` parses cleanly with the new entry registered.
- Summarize the exact changes made, remind the user to swap BGM manually and **visually check the draft in CapCut** (never claim visual success without user verification), and ask whether they want to polish it first (`polish-learner`) or move on to the next recycled version.

---

## Part B: Final Upload Captions & Compliance Pack (Once Recycling Is Done)
When all versions are finished and ready to export, invoke the **`upload-captions`** skill to generate `<=100`-char `Title:` entries, CTAs, shared Description + disclaimer, and multi-account distribution saved to `outputs/captions/<campaign-slug>-captions.md`.
