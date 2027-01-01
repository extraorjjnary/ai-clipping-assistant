---
name: campaign-reader
description: >-
  Reads campaign guideline files or pasted text, extracts mandatory campaign
  rules and restrictions, flags gaps or conflicts, and writes a structured
  campaign brief with a pre-upload compliance checklist. Use when starting a new
  campaign, adding or updating source guidelines, or creating/refreshing
  campaign-brief.md.
---

# Campaign Reader

Turn raw campaign guidelines into a reliable, campaign-only brief and pre-upload compliance checklist.

## Inputs

- All guideline files in `campaigns/current-campaign/source-guidelines/` (PDF, DOCX, TXT, or Markdown).
- Any campaign guideline text pasted or link directly by the user in chat.
- The user selects campaigns manually and works one campaign at a time.

## Steps

1. **Check for an active or archived campaign match & read all source guidelines**
   - If `campaigns/current-campaign/` already has files from a finished campaign (including `campaign-brief.md`, `source-guidelines/`, or `viral-references.md`), explain and ask the user for approval before archiving them with the helper script—never silently overwrite old campaign files:
     - Preview first (no changes):
       ```powershell
       .\.venv\Scripts\python.exe .agents\skills\campaign-reader\scripts\archive_campaign.py "<campaign-name>" --dry-run
       ```
     - Archive active campaign files (skips heavy `broll/` unless `--include-broll` is set) and reset `current-campaign/`:
       ```powershell
       .\.venv\Scripts\python.exe .agents\skills\campaign-reader\scripts\archive_campaign.py "<campaign-name>"
       ```
     - Archive only `viral-references.md` (or only `campaign`): add `--scope viral-references` or `--scope campaign`.
   - **Check `campaigns/archive/` for a familiar returning campaign:**
     - If an archive folder name matches or looks similar to the new campaign, **never automatically restore** the saved brief, references, or notes.
     - Always notify the user of the matching archive (and mention if `campaign-notes.md` exists) and ask for approval before choosing one of:
       1. **Restore as a starting point** — copy the archived `campaign-brief.md` / `viral-references.md` / `campaign-notes.md` into `campaigns/current-campaign/`, then compare against the new source guidelines so revised rules are updated (never assume old rules are unchanged).
       2. **Read from scratch** — ignore the archived brief and extract a fresh `campaign-brief.md` strictly from the new guidelines.
   - List and read every file in `campaigns/current-campaign/source-guidelines/` plus any pasted text.
   - If a file format (such as `.docx`) cannot be read directly with available tools, tell the user and ask whether to convert it to PDF/TXT, paste the text, or install a reader—do not guess its contents or install tools without approval.

2. **Extract mandatory campaign details**
   Pull only what is explicitly stated in the source material:
   - **Campaign objectives** (goal, target audience, reward/qualification criteria)
   - **Content requirements** (topics, required moments/clips, length, aspect ratio, audio/caption requirements)
   - **Target platforms** (e.g., TikTok, Reels, Shorts)
   - **Required hashtags, tags/mentions, and CTAs** (exact spelling/casing)
   - **Caption and naming rules** (post captions, file names, watermarks/credits)
   - **Prohibited content and restrictions** (banned topics, music/copyright limits, disclosure rules, disqualification triggers)

3. **Flag gaps, ambiguities, and conflicts**
   - Never invent or assume missing rules.
   - Record every missing, vague, or contradictory requirement so the user can verify it before clipping.

4. **Write `campaigns/current-campaign/campaign-brief.md`**
   Use this structure and keep it concise:

   ```markdown
   # Campaign Brief: <Campaign Name>

   **Sources Read:** <list filenames / pasted text>

   ## 1. Objectives & Qualification

   - ...

   ## 2. Content Requirements

   - ...

   ## 3. Platforms, Hashtags, Tags & CTAs

   - **Platforms:** ...
   - **Required Hashtags:** ...
   - **Required Tags / Mentions:** ...
   - **Required CTAs:** ...

   ## 4. Caption & Naming Rules

   - ...

   ## 5. Prohibited Content & Restrictions

   - ...

   ## 6. Missing, Vague, or Conflicting Rules

   - [ ] <Describe gap or conflict and where it appeared>

   ## 7. Pre-Upload Compliance Checklist

   - [ ] <One concrete yes/no check per mandatory rule>
   ```

5. **Enforce strict boundaries**
   - Keep general and niche editing preferences (`preferences/editing-style/`) completely out of `campaign-brief.md`.
   - Do not modify files in `source-guidelines/` or `preferences/`.

6. **Verify and summarize**
   - Double-check that every bullet in `campaign-brief.md` comes directly from the sources read.
   - Give the user a short summary of the brief and highlight any flagged gaps or conflicts.
