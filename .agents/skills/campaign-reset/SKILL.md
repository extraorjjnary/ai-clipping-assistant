---
name: campaign-reset
description: >-
  Refreshes the project directory after finishing a campaign's clips. Always asks
  first whether the campaign is a one-time campaign (default — permanently
  deletes active files and cannot be undone) or should be archived first (saves
  guidelines, brief, viral references, and optional campaign-notes.md into
  campaigns/archive/<slug>/), then cleanly resets campaigns/current-campaign/,
  footage/, and outputs/ while keeping preferences and folder structure intact.
---

# Campaign Reset

Cleanly finish a campaign so the project is ready for the next one with fresh empty campaign directories.

## What Gets Cleared vs. Kept

- **Cleared (files AND workflow-created subdirectories removed; only empty starter folders preserved):**
  - `campaigns/current-campaign/` (`campaign-brief.md`, `campaign-notes.md`, `viral-references.md`, `source-guidelines/*`, `viral-references/*`, `broll/*`, plus any nested folders like `broll/clip-*` or `__pycache__/`)
  - `footage/` (raw campaign footage and nested subfolders — pass `--keep-footage` if the user wants to keep it)
  - `outputs/` (edit plans, `captions/*`, `recycle-snapshots/*`, `rough-cuts/*`, plus any nested folders like `rough-cuts/<batch>/`, preview/frame folders, `hook-overlays/`, `__pycache__/` — pass `--keep-outputs` if the user wants to keep outputs)
- **Archived (only if the user chooses Archive):**
  - `campaigns/archive/<campaign-slug>/` receives `campaign-brief.md`, `source-guidelines/`, `viral-references.md`, `viral-references/`, and optional `campaign-notes.md`.
  - Heavy `broll/` files and `footage/` are **not** archived by default (pass `--include-broll` only if explicitly requested).
  - Global `preferences/` are **never** duplicated into the archive — they stay live and keep improving across all campaigns.
- **Never Touched:**
  - `preferences/` (`editing-style/`, `polish-lessons/`, `asset-catalog.md`)
  - `.agents/`, `AGENTS.md`, `README.md`, existing folders in `campaigns/archive/`
  - Any CapCut drafts outside this project directory

## Steps

1. **Always Ask First (Default: One-Time Campaign)**
   When the user invokes `campaign-reset`, **always pause and ask** before deleting or archiving (use `ask_question` with the recommended default first, or ask concisely in chat if extra details like campaign name are needed):
   - **(Recommended / Default) One-time campaign — delete forever (cannot be undone):** Permanently clears `campaigns/current-campaign/`, `footage/`, and `outputs/` with no archive saved.
   - **Archive first, then reset:** Saves `campaign-brief.md`, `source-guidelines/`, `viral-references.md`/`viral-references/`, and optional `campaign-notes.md` to `campaigns/archive/<campaign-slug>/`, then clears and resets the workspace.

2. **If Archive Is Chosen**
   - Confirm the **campaign name** (used for the `campaigns/archive/<slug>/` folder).
   - Offer to save a tiny optional **`campaign-notes.md`** inside `campaigns/current-campaign/` before archiving (skip if the user doesn't want one). Keep it brief:
     ```markdown
     # Campaign Notes: <Campaign Name>

     - **Niche / Style Used:** (e.g., `gaming`, `meme-entertainment`, tone modifier)
     - **Campaign-Specific Polish Quirks:** (one-off tweaks unique to this campaign)
     - **Winning Hook / Title Angles:** (what worked well if it returns)
     ```
   - Run the archive script with `--no-reset` so `reset_campaign.py` handles the final cleanup cleanly:
     ```powershell
     .\.venv\Scripts\python.exe .agents\skills\campaign-reader\scripts\archive_campaign.py "<campaign-name>" --no-reset
     ```
     - Add `--dry-run` if the user wants to preview first.
     - Add `--include-broll` only if the user explicitly asks to keep `broll/` in the archive.
   - If the archive folder already exists, stop and ask whether to use a unique name (e.g., `<slug>-2`) or pass `--force` to overwrite.

3. **Clear & Reset Finished Campaign Files**
   Run:
   ```powershell
   .\.venv\Scripts\python.exe .agents\skills\campaign-reset\scripts\reset_campaign.py
   ```
   - Optional flags if the user asks: `--dry-run` (preview only), `--keep-footage`, `--keep-outputs`.
   - Removes all files **and** extra workflow-created subdirectories inside `campaigns/current-campaign/`, `footage/`, and `outputs/` (bottom-up), while keeping only the clean empty starter directories (`broll/`, `source-guidelines/`, `viral-references/`, `footage/`, `outputs/captions/`, `outputs/recycle-snapshots/`, `outputs/rough-cuts/`).

4. **Verify & Summarize**
   - If archived, confirm the archive path (`campaigns/archive/<slug>/`) and whether `campaign-notes.md` was saved.
   - Confirm how many files and extra directories were deleted (`remaining_files=0, remaining_dirs=0`) and that `campaigns/current-campaign/`, `footage/`, and `outputs/` are fresh and ready for the next campaign.
