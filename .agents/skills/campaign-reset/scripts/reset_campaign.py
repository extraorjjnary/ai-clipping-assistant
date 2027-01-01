"""Safely clear finished campaign files and workflow-created subdirectories.

Removes campaign-specific files AND extra subdirectories (e.g., broll/clip-*,
__pycache__/, footage/<campaign>/, outputs/rough-cuts/<batch>/, preview/frame
folders, extra outputs/ subfolders) from:
  - campaigns/current-campaign/ (campaign-brief.md, viral-references.md,
    source-guidelines/, viral-references/, broll/)
  - footage/ (unless --keep-footage is passed)
  - outputs/ (unless --keep-outputs is passed)

Preserves only the clean empty starter folder structure and NEVER touches
preferences/, .agents/, AGENTS.md, README.md, campaigns/archive/, or external
CapCut drafts.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

REQUIRED_DIRS = [
    Path("campaigns/current-campaign/broll"),
    Path("campaigns/current-campaign/source-guidelines"),
    Path("campaigns/current-campaign/viral-references"),
    Path("footage"),
    Path("outputs/captions"),
    Path("outputs/recycle-snapshots"),
    Path("outputs/rough-cuts"),
]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Remove finished campaign files from campaigns/current-campaign/, "
            "footage/, and outputs/ while keeping preferences and folder structure intact."
        )
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview files that would be deleted without removing anything.",
    )
    parser.add_argument(
        "--keep-footage",
        action="store_true",
        help="Skip deleting files inside footage/.",
    )
    parser.add_argument(
        "--keep-outputs",
        action="store_true",
        help="Skip deleting files inside outputs/.",
    )
    parser.add_argument(
        "--project-root",
        default=".",
        help="Project root directory (default: current working directory).",
    )
    return parser.parse_args()


def get_target_roots(root: Path, keep_footage: bool, keep_outputs: bool) -> list[Path]:
    """Return top-level campaign directories eligible for cleanup."""
    target_dirs: list[Path] = [root / "campaigns" / "current-campaign"]
    if not keep_footage:
        target_dirs.append(root / "footage")
    if not keep_outputs:
        target_dirs.append(root / "outputs")
    return target_dirs


def get_preserved_dirs(root: Path) -> set[Path]:
    """Return absolute paths of starter directories that must remain after reset."""
    preserved: set[Path] = {(root / d).resolve() for d in REQUIRED_DIRS}
    preserved.add((root / "campaigns" / "current-campaign").resolve())
    preserved.add((root / "footage").resolve())
    preserved.add((root / "outputs").resolve())
    return preserved


def collect_target_files(root: Path, keep_footage: bool, keep_outputs: bool) -> list[Path]:
    """Collect all campaign-specific files eligible for cleanup."""
    files: list[Path] = []
    for d in get_target_roots(root, keep_footage, keep_outputs):
        if d.exists() and d.is_dir():
            for p in sorted(d.rglob("*"), key=lambda x: str(x).lower()):
                if p.is_file():
                    files.append(p)
    return files


def collect_extra_dirs(root: Path, keep_footage: bool, keep_outputs: bool) -> list[Path]:
    """Collect workflow-created subdirectories (deepest-first) not in starter dirs."""
    preserved = get_preserved_dirs(root)
    dirs: list[Path] = []
    for target in get_target_roots(root, keep_footage, keep_outputs):
        if target.exists() and target.is_dir():
            for p in target.rglob("*"):
                if p.is_dir() and p.resolve() not in preserved:
                    dirs.append(p)
    # Deepest paths first so children are removed before their parents
    dirs.sort(key=lambda x: (len(x.parts), str(x).lower()), reverse=True)
    return dirs


def main() -> int:
    args = parse_args()
    root = Path(args.project_root).resolve()

    if not (root / "AGENTS.md").exists():
        print(
            f"Error: {root} does not look like the AI-Clipping-Assistant root (AGENTS.md not found).",
            file=sys.stderr,
        )
        return 1

    files = collect_target_files(root, args.keep_footage, args.keep_outputs)
    extra_dirs = collect_extra_dirs(root, args.keep_footage, args.keep_outputs)
    mode = "[DRY RUN] " if args.dry_run else ""

    if not files and not extra_dirs:
        print(f"{mode}Workspace is already clean — 0 campaign files and 0 extra directories found.")
    else:
        if files:
            print(f"{mode}Found {len(files)} campaign file(s) to remove:")
            for f in files:
                rel = f.relative_to(root)
                print(f"  {mode}DELETE: {rel}")
                if not args.dry_run:
                    f.unlink()
        if extra_dirs:
            print(f"{mode}Found {len(extra_dirs)} extra campaign directory(ies) to remove:")
            for d in extra_dirs:
                rel = d.relative_to(root)
                print(f"  {mode}DELETE DIR: {rel}")
                if not args.dry_run:
                    d.rmdir()

    # Ensure standard empty starter directories exist
    for rel_dir in REQUIRED_DIRS:
        full_dir = root / rel_dir
        if not full_dir.exists():
            print(f"  {mode}ENSURE DIR: {rel_dir}")
            if not args.dry_run:
                full_dir.mkdir(parents=True, exist_ok=True)

    if args.dry_run:
        print("Dry run complete — no files or directories were deleted.")
    else:
        remaining_files = collect_target_files(root, args.keep_footage, args.keep_outputs)
        remaining_dirs = collect_extra_dirs(root, args.keep_footage, args.keep_outputs)
        print(
            f"Reset complete — deleted {len(files)} file(s) and {len(extra_dirs)} extra dir(s), "
            f"remaining_files={len(remaining_files)}, remaining_dirs={len(remaining_dirs)}."
        )
        if remaining_files or remaining_dirs:
            print("Warning: some items could not be removed:", file=sys.stderr)
            for r in remaining_files:
                print(f"  - FILE: {r.relative_to(root)}", file=sys.stderr)
            for r in remaining_dirs:
                print(f"  - DIR:  {r.relative_to(root)}", file=sys.stderr)
            return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
