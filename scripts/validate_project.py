#!/usr/bin/env python3
"""Check chat-distill project structure and file-size targets (not factual correctness)."""
from __future__ import annotations
import argparse
from pathlib import Path
import sys

LIMITS = {
    "chat_notes.md": 150,
    "HANDOFF.md": 80,
    "HANDOFF_EXPORT.md": 200,
    "current_step.md": 100,
    "step_result.md": 30,
}

def lines(path: Path) -> int:
    return len(path.read_text(encoding="utf-8").splitlines())

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_dir", nargs="?", default=".", help="Target project directory")
    args = parser.parse_args()
    project = Path(args.project_dir).expanduser().resolve()
    if not project.is_dir():
        print(f"ERROR: project directory does not exist: {project}", file=sys.stderr)
        return 2

    errors, warnings, checked = [], [], 0
    required = ("chat_notes.md", "HANDOFF.md", "chat_archive/INDEX.md")
    for rel in required:
        if not (project / rel).is_file():
            errors.append(f"Missing required file: {rel}")
        else:
            checked += 1

    for rel, limit in LIMITS.items():
        path = project / rel
        if path.is_file():
            count = lines(path)
            checked += 1
            if count > limit:
                warnings.append(f"{rel}: {count} lines (target <= {limit})")

    archive = project / "chat_archive"
    if archive.exists():
        for path in archive.rglob("*.md"):
            count = lines(path)
            checked += 1
            if path.name == "INDEX.md" and count > 100:
                warnings.append(f"{path.relative_to(project)}: {count} lines (target <= 100)")
            elif path.parent.name.isdigit() and path.parent.parent.name.isdigit() and count > 40:
                warnings.append(f"{path.relative_to(project)}: {count} lines (session target <= 40)")

    print(f"Project: {project}")
    print(f"Files checked: {checked}")
    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARNING: {item}")
    if not errors and not warnings:
        print("PASS: structure and size targets look good.")
    elif not errors:
        print("PASS WITH WARNINGS: review the items above.")
    else:
        print("FAIL: fix the errors above.")
    print("Note: structural checks do not verify that recorded claims are factually correct.")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
