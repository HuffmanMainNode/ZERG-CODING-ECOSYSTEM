#!/usr/bin/env python3
"""Synchronize allowlisted public Zerg Coding repositories as source snapshots.

Requires Python 3.11+ and Git. Uses only the Python standard library.
The script never writes to upstream repositories and never executes upstream code.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "manifest" / "components.json"
COMPONENTS_DIR = ROOT / "components"
APPROVED_OWNER = "HuffmanMainNode"
PRIVATE_REPOSITORY = "ZERG-CODING-PRIVATE-MASTER"
DISTRIBUTION_REPOSITORY = "ZERG-CODING-ECOSYSTEM"


def fail(message: str) -> "NoReturn":
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def run_git(*args: str, cwd: Path | None = None) -> str:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=cwd,
            check=True,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        fail("Git was not found on PATH.")
    except subprocess.CalledProcessError as exc:
        detail = (exc.stderr or exc.stdout or str(exc)).strip()
        fail(f"Git command failed: {' '.join(args)}\n{detail}")
    return result.stdout.strip()


def validate_manifest(data: object) -> list[dict]:
    if not isinstance(data, dict) or data.get("schema_version") != "1.0.0":
        fail("Manifest must be an object with schema_version 1.0.0.")
    entries = data.get("components")
    if not isinstance(entries, list) or not entries:
        fail("Manifest components must be a non-empty array.")

    seen: set[str] = set()
    for entry in entries:
        if not isinstance(entry, dict):
            fail("Every component entry must be an object.")
        name = entry.get("name")
        expected_url = f"https://github.com/{APPROVED_OWNER}/{name}.git"
        if not isinstance(name, str) or not name or name in seen:
            fail(f"Invalid or duplicate component name: {name!r}")
        if name in {PRIVATE_REPOSITORY, DISTRIBUTION_REPOSITORY}:
            fail(f"Forbidden repository in component allowlist: {name}")
        if entry.get("visibility") != "public":
            fail(f"Component is not explicitly public: {name}")
        if entry.get("include_in_distribution") is not True:
            fail(f"Component is not explicitly enabled for distribution: {name}")
        if entry.get("upstream_url") != expected_url:
            fail(f"Upstream URL does not match approved owner/name for {name}")
        seen.add(name)
    return entries


def main() -> int:
    if not MANIFEST_PATH.is_file():
        fail(f"Manifest not found: {MANIFEST_PATH}")
    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"Cannot read manifest: {exc}")

    entries = validate_manifest(manifest)
    staged: list[tuple[dict, Path, str]] = []

    # Clone every source first. Existing snapshots are untouched if any clone fails.
    with tempfile.TemporaryDirectory(prefix="zerg-ecosystem-sync-") as temp_name:
        temp_root = Path(temp_name)
        for entry in entries:
            name = entry["name"]
            clone_dir = temp_root / name
            print(f"Cloning {entry['upstream_url']}")
            run_git("clone", "--depth", "1", "--no-tags", entry["upstream_url"], str(clone_dir))
            commit = run_git("rev-parse", "HEAD", cwd=clone_dir)
            if len(commit) != 40 or any(c not in "0123456789abcdef" for c in commit.lower()):
                fail(f"Git returned an invalid commit SHA for {name}: {commit}")
            staged.append((entry, clone_dir, commit))

        COMPONENTS_DIR.mkdir(parents=True, exist_ok=True)
        for entry, clone_dir, commit in staged:
            name = entry["name"]
            destination = COMPONENTS_DIR / name
            replacement = temp_root / f"{name}-snapshot"
            shutil.copytree(
                clone_dir,
                replacement,
                ignore=shutil.ignore_patterns(".git"),
                symlinks=True,
            )
            if destination.exists():
                shutil.rmtree(destination)
            shutil.move(str(replacement), str(destination))
            entry["pinned_commit"] = commit
            entry["synchronized_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
            print(f"Updated components/{name} at {commit}")

    manifest["updated_at"] = datetime.now(timezone.utc).date().isoformat()
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Synchronized {len(staged)} public components.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
