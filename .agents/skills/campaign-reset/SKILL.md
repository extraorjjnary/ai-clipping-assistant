---
name: campaign-reset
description: >-
  Refreshes the project directory after finishing a campaign's clips by safely
  clearing finished campaign files (campaigns/current-campaign/, campaign-brief,
  footage/, and outputs/) while keeping preferences and folder structure intact.
  Use when a campaign is finished/exported and the user wants a clean workspace
  for the next campaign.
---

# Campaign Reset

Cleanly reset finished campaign files so the project is ready for the next campaign with fresh empty campaign directories.

## What Gets Cleared vs. Kept

- **Cleared (files AND workflow-created subdirectories removed; only empty starter folders preserved):**
  - `campaigns/current-campaign/` (`campaign-brief.md`, `viral-references.md`, `source-guidelines/*`, `viral-references/*`, `broll/*`, plus any nested folders like `broll/clip-*` or `__pycache__/`)
  - `footage/` (raw campaign footage and nested subfolders — pass `--keep-footage` if the user wants to keep it)
  - `outputs/` (edit plans, `captions/*`, `recycle-snapshots/*`, `rough-cuts/*`, plus any nested folders like `rough-cuts/<batch>/`, preview/frame folders, `hook-overlays/`, `__pycache__/` — pass `--keep-outputs` if the user wants to keep outputs)
- **Never Touched:**
  - `preferences/` (`editing-style/`, `polish-lessons/`, `asset-catalog.md`)
  - `.agents/`, `AGENTS.md`, `README.md`, `campaigns/archive/`
  - Any CapCut drafts outside this project directory

## Steps

When the user invokes `/campaign-reset`, **execute the reset directly** (no dry-run or extra confirmation needed unless the user explicitly asks to preview or keep specific files).

1. **Clear Finished Campaign Files**
   Run immediately:
   ```powershell
   .\.venv\Scripts\python.exe .agents\skills\campaign-reset\scripts\reset_campaign.py
   ```
   - Optional flags if the user asks: `--dry-run` (preview only), `--keep-footage`, `--keep-outputs`.
   - Removes all files **and** extra workflow-created subdirectories inside `campaigns/current-campaign/`, `footage/`, and `outputs/` (bottom-up), while keeping only the clean empty starter directories (`broll/`, `source-guidelines/`, `viral-references/`, `footage/`, `outputs/captions/`, `outputs/recycle-snapshots/`, `outputs/rough-cuts/`).
   - If the user explicitly asks to archive instead of delete, run `.agents\skills\campaign-reader\scripts\archive_campaign.py "<campaign-name>"` first.

2. **Verify & Summarize**
   - Confirm how many files and extra directories were deleted (`remaining_files=0, remaining_dirs=0`) and that `campaigns/current-campaign/` (`broll/`, `source-guidelines/`, `viral-references/`), `footage/`, and `outputs/` are fresh and ready for the next campaign.
