"""Reusable archive automation for active campaign files and viral format references.

Moves active files out of campaigns/current-campaign/ into
campaigns/archive/<campaign-slug>/ and resets current-campaign/ cleanly for the
next campaign. Never touches preferences/, outputs/, or original footage.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

VIRAL_REFERENCES_TEMPLATE = """# Viral Format References

Log already-viral clips for the active campaign here so edits can borrow the winning format (hook rhythm, pacing, text style, reveal timing) without creating a duplicate.

> **Rule:** Model the *structure*, never copy a clip frame-for-frame. Swap hooks, visuals/angles, BGM, text wording, fonts, or mirroring so each upload stays distinct.

## Reference Entries

<!-- Copy this template for each viral example you want to model -->
### Reference 1
- **Link or Local File:**
- **Format Type:** (e.g., reaction reveal, street double-take, POV hook, text-story)
- **Duration:**
- **Opening Hook (first 1–3s):**
- **Pacing & Edit Style:** (cuts, zoom timing, captions, BGM vibe, SFX)
- **Why It Worked (Payoff):**
- **How to Adapt Without Duplicating:** (what to keep vs. what to change)
"""


def slugify(name: str) -> str:
    """Convert a campaign name into a safe, lowercase folder slug."""
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", name.strip().lower()).strip("-")
    return slug


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Archive active campaign guidelines, campaign-brief.md, and/or "
            "viral-references.md from current-campaign/ to archive/<campaign-slug>/ "
            "and reset current-campaign/ cleanly."
        )
    )
    parser.add_argument(
        "campaign_name",
        help='Name for the archive folder (e.g., "Terror on Tubi"). Converted to a safe slug.',
    )
    parser.add_argument(
        "--scope",
        default="all",
        choices=["all", "campaign", "viral-references"],
        help=(
            "What to archive: 'all' (campaign files + viral references + campaign-notes.md; "
            "skips broll/ unless --include-broll is set), 'campaign' (campaign-brief.md + "
            "source-guidelines + campaign-notes.md only), or 'viral-references' "
            "(viral-references.md and viral-references/ only). Default: all."
        ),
    )
    parser.add_argument(
        "--include-broll",
        action="store_true",
        help="Also archive campaigns/current-campaign/broll/ when --scope is 'all'.",
    )
    parser.add_argument(
        "--no-reset",
        action="store_true",
        help="Skip recreating starter files in current-campaign/ (useful when reset_campaign.py runs next).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview planned moves and resets without modifying any files.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Allow archiving into an existing archive/<slug>/ target (overwrites conflicting files).",
    )
    parser.add_argument(
        "--campaigns-root",
        default="campaigns",
        help="Root campaigns folder containing current-campaign/ and archive/ (default: campaigns).",
    )
    return parser.parse_args()


def collect_items(current_dir: Path, scope: str, include_broll: bool = False) -> list[Path]:
    """Return top-level files/folders inside current-campaign/ matching the scope."""
    if scope == "all":
        return [
            p
            for p in sorted(current_dir.iterdir(), key=lambda p: p.name.lower())
            if include_broll or p.name.lower() != "broll"
        ]

    items: list[Path] = []
    if scope == "campaign":
        for name in ("campaign-brief.md", "campaign-notes.md", "source-guidelines"):
            candidate = current_dir / name
            if candidate.exists():
                items.append(candidate)
    elif scope == "viral-references":
        for name in ("viral-references.md", "viral-references"):
            candidate = current_dir / name
            if candidate.exists():
                items.append(candidate)
    return items


def has_archivable_content(items: list[Path]) -> bool:
    """Check whether there is at least one file or non-empty directory to archive."""
    for item in items:
        if item.is_file():
            return True
        if item.is_dir() and any(item.iterdir()):
            return True
    return False


def reset_current(current_dir: Path, scope: str, dry_run: bool) -> list[str]:
    """Recreate clean starter files/folders in current-campaign/ for the archived scope."""
    actions: list[str] = []

    if scope in ("all", "campaign"):
        guidelines_dir = current_dir / "source-guidelines"
        brief_file = current_dir / "campaign-brief.md"
        actions.append(f"Ensure empty folder: {guidelines_dir}")
        actions.append(f"Reset empty file:    {brief_file}")
        if not dry_run:
            guidelines_dir.mkdir(parents=True, exist_ok=True)
            brief_file.write_text("", encoding="utf-8")

    if scope in ("all", "viral-references"):
        viral_file = current_dir / "viral-references.md"
        actions.append(f"Reset template file: {viral_file}")
        if not dry_run:
            viral_file.write_text(VIRAL_REFERENCES_TEMPLATE, encoding="utf-8")

    return actions


def main() -> int:
    args = parse_args()
    slug = slugify(args.campaign_name)
    if not slug:
        print("Error: campaign_name must contain letters or numbers.", file=sys.stderr)
        return 1

    campaigns_root = Path(args.campaigns_root)
    current_dir = campaigns_root / "current-campaign"
    archive_dir = campaigns_root / "archive" / slug

    if not current_dir.exists() or not current_dir.is_dir():
        print(f"Error: active campaign folder not found: {current_dir}", file=sys.stderr)
        return 1

    items = collect_items(current_dir, args.scope, args.include_broll)
    if not has_archivable_content(items):
        print(
            f"Nothing to archive in {current_dir} for scope '{args.scope}'.",
            file=sys.stderr,
        )
        return 1

    # Conflict check: never silently overwrite existing archive targets
    if args.scope == "all" and archive_dir.exists() and not args.force:
        print(
            f"Error: archive folder already exists: {archive_dir}\n"
            f"Use a unique name (e.g., '{slug}-2') or pass --force to overwrite.",
            file=sys.stderr,
        )
        return 1

    conflicts: list[Path] = []
    for item in items:
        dest = archive_dir / item.name
        if dest.exists() and not args.force:
            conflicts.append(dest)

    if conflicts:
        print("Error: archive target already exists:", file=sys.stderr)
        for dest in conflicts:
            print(f"  - {dest}", file=sys.stderr)
        print(
            f"Use a unique name (e.g., '{slug}-2') or pass --force to overwrite.",
            file=sys.stderr,
        )
        return 1

    mode_label = "[DRY RUN] " if args.dry_run else ""
    print(f"{mode_label}Scope: {args.scope} | Archive target: {archive_dir}")

    if not args.dry_run:
        archive_dir.mkdir(parents=True, exist_ok=True)

    for item in items:
        dest = archive_dir / item.name
        print(f"{mode_label}Move: {item} -> {dest}")
        if not args.dry_run:
            if dest.exists():
                if dest.is_dir():
                    shutil.rmtree(dest)
                else:
                    dest.unlink()
            shutil.move(str(item), str(dest))

    if not args.no_reset:
        reset_actions = reset_current(current_dir, args.scope, args.dry_run)
        for action in reset_actions:
            print(f"{mode_label}{action}")

    if args.dry_run:
        print("Dry run complete — no files were modified.")
    else:
        print(f"Archive complete: {archive_dir}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
