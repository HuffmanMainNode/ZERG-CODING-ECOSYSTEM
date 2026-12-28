#!/usr/bin/env python3
"""Validate repository JSON and local Markdown links using only Python stdlib."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".venv", "node_modules", "dist", "build"}
LINK = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
errors: list[str] = []


def included(path: Path) -> bool:
    return not any(part in SKIP for part in path.relative_to(ROOT).parts)


for path in ROOT.rglob("*.json"):
    if not included(path):
        continue
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")

for path in ROOT.rglob("*.md"):
    if not included(path):
        continue
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        errors.append(f"{path.relative_to(ROOT)}: cannot read Markdown: {exc}")
        continue
    for match in LINK.finditer(content):
        target = match.group(1).strip().split()[0].strip("<>")
        if not target or target.startswith("#"):
            continue
        parsed = urlparse(target)
        if parsed.scheme or target.startswith("//"):
            continue
        local = unquote(parsed.path)
        if not local:
            continue
        candidate = (path.parent / local).resolve()
        try:
            candidate.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"{path.relative_to(ROOT)}: link escapes repository: {target}")
            continue
        if not candidate.exists():
            errors.append(f"{path.relative_to(ROOT)}: missing local target: {target}")

if errors:
    print("\n".join(errors))
    sys.exit(1)

print("Documentation and JSON validation passed.")
