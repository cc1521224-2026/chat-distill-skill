#!/usr/bin/env python3
"""Safely initialize chat-distill project files. Existing files are never overwritten."""
from __future__ import annotations
import argparse
from pathlib import Path
import sys

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_dir", nargs="?", default=".", help="Target project directory")
    parser.add_argument("--skill-dir", default=None, help="Installed chat-distill skill directory")
    args = parser.parse_args()

    project = Path(args.project_dir).expanduser().resolve()
    skill_dir = Path(args.skill_dir).expanduser().resolve() if args.skill_dir else Path(__file__).resolve().parents[1]
    templates = skill_dir / "templates"

    if not project.is_dir():
        print(f"ERROR: project directory does not exist: {project}", file=sys.stderr)
        return 2
    if not templates.is_dir():
        print(f"ERROR: templates directory not found: {templates}", file=sys.stderr)
        return 2

    for rel in ("chat_archive", "chat_archive/sessions", "chat_archive/execution"):
        (project / rel).mkdir(parents=True, exist_ok=True)

    mapping = {
        "chat_notes.md": "chat_notes.md",
        "HANDOFF.md": "HANDOFF.md",
        "chat_archive/INDEX.md": "archive-index.md",
    }
    created, preserved = [], []
    for target_rel, template_rel in mapping.items():
        target = project / target_rel
        if target.exists():
            preserved.append(target_rel)
            continue
        source = templates / template_rel
        if not source.is_file():
            print(f"ERROR: missing template: {source}", file=sys.stderr)
            return 2
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
        created.append(target_rel)

    print(f"Project: {project}")
    print("Created:")
    for item in created:
        print(f"  + {item}")
    print("Preserved:")
    for item in preserved:
        print(f"  = {item}")
    print("HANDOFF_EXPORT.md is created only after an explicit Export request.")
    print("Initialization completed. No existing file was overwritten.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
