#!/usr/bin/env python3
"""Validate the Vault Loop prompt pack before release."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md",
    "PROMPT.md",
    "LICENSE",
    "skill/vault-loop/SKILL.md",
    "templates/automation-prompt.md",
    "templates/runbook.md",
    "templates/state.yaml",
    "templates/validation-checklist.md",
]

PRIVATE_PATTERNS = [
    r"C:\\Users\\",
    r"E:\\",
    r"wechat",
    r"微信",
    r"feishu",
    r"飞书",
    r"threadId",
    r"targetThreadId",
    r"gho_[A-Za-z0-9_]+",
]


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"missing required file: {rel}")

    skill_path = ROOT / "skill/vault-loop/SKILL.md"
    if skill_path.is_file():
        text = skill_path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("skill frontmatter is missing")
        if "name: vault-loop" not in text:
            errors.append("skill name must be vault-loop")
        if "description:" not in text:
            errors.append("skill description is missing")

    for path in ROOT.rglob("*"):
        if ".git" in path.parts or path.is_dir():
            continue
        if path.name == "validate_project.py":
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".ico"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern in PRIVATE_PATTERNS:
            if re.search(pattern, text, re.IGNORECASE):
                errors.append(f"private or source-specific pattern `{pattern}` found in {path.relative_to(ROOT)}")

    if errors:
        print("Vault Loop validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Vault Loop validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
