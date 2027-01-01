---
name: upload-captions
description: >-
  Generates concise, hookable, campaign-compliant YouTube Shorts upload
  captions (<=100-char Titles + CTAs + shared Description block + Disclaimer)
  distributed cleanly across the user's accounts with similar clips separated.
  Use whenever the user asks for upload captions, titles, descriptions,
  hashtags, CTAs, or account distribution for finished clips.
---

# Upload Captions

Generate ready-to-paste, compliant YouTube Shorts upload captions in a clean, consistent format—dynamically tailored to the active campaign and current batch of clips.

## Inputs (read every run)

1. `campaigns/current-campaign/campaign-brief.md` — exact required handles, hashtags, CTAs, disclosure/disclaimer rules, and prohibited terms (always overrides defaults).
2. The current batch of finished/edited clips (names, durations, footage/angles, VO vs. non-VO, and on-screen hook text) from the conversation, CapCut drafts, or `outputs/recycle-snapshots/`.
3. Number of upload accounts requested by the user (if not stated, ask or default to listing sequential clips cleanly without guessing account numbers).

## Rules

- **Strictly ≤ 100 characters per `Title:`:** YouTube Shorts titles have a hard 100-character limit. Count characters carefully (prefer verifying with Python `len()`) and include required platform handle(s) + mandatory hashtag(s) inside the title whenever they fit cleanly.
- **Unique & complementary (not verbatim):** Make each `Title:` hookable and distinct from the clip's on-screen hook text. Never repeat identical titles across clips.
- **Smart multi-account separation:** When distributing across `N` accounts, balance clip counts evenly and keep **similar clips separated** (same source footage, same hook angle, same payoff beat, or same VO style should go to different accounts whenever possible).
- **Exact account consistency:** Every clip's `— Account X` label under `Captions:` MUST match its assignment under `Accounts:`.
- **Strict campaign compliance:** Include every required handle/tag/hashtag with exact spelling & casing, include any required disclosure/disclaimer in the shared Description block, fix all typos/grammar, and exclude **all** banned words, internal names, and competitor brands.
- **Keep it dynamic:** Never carry over handles, hashtags, character names, disclaimers, or clip names from a previous campaign. Pull everything fresh from `campaigns/current-campaign/campaign-brief.md`.

## Required Output Format

Always output directly in chat (and save to `outputs/captions/<campaign-slug>-captions.md`) using this exact clean structure:

```markdown
<Campaign Short Name>:

Paste in every Short's Description:
<required handles/mentions> <required hashtag(s)> <recommended hashtags> #shorts

<Optional short disclaimer notice if relevant to the campaign/content>

Accounts:

Account 1 - <clip name>, <clip name>
Account 2 - <clip name>, <clip name>
Account N - <clip name>, <clip name>


Captions:

<clip 1 name> — Account X
Title: <hookable title <=100 chars including required tag/hashtag>
CTA (Description): <short engaging CTA tailored to this clip>

<clip 2 name> — Account Y
Title: <hookable title <=100 chars including required tag/hashtag>
CTA (Description): <short engaging CTA tailored to this clip>
```

*(Optionally append a short `(<style note>)` like `(VO)` next to `— Account X` when helpful to distinguish clip formats.)*

## Steps

1. Read `campaigns/current-campaign/campaign-brief.md` (Sections 3, 4, 5, and 7).
2. Gather the exact list of finished clips, their source angles/hooks, and the target account count.
3. Assign clips across accounts so similar clips (footage, hook angle, or VO style) are separated.
4. Draft each clip's `Title:` (≤100 chars) and `CTA (Description):`, plus the shared Description block (with disclaimer if appropriate).
5. Verify with Python that every `Title:` is `<= 100` characters, contains required handles/hashtags, has zero banned words, and every `— Account X` matches `Accounts:`.
6. Save to `outputs/captions/<campaign-slug>-captions.md` and print the formatted output directly in chat.
