# Source Synchronization

## Purpose

Keep this repository's public component snapshots aligned with their independent upstream repositories while preserving exact provenance.

## Source of truth

`manifest/components.json` is the explicit public allowlist. Only entries in its `components` array may be synchronized. The private master is an explicit exclusion and must never be added to the allowlist.

## Snapshot behavior

For each allowlisted component, the synchronizer:

1. validates the manifest and approved owner/repository naming;
2. clones the upstream using Git;
3. records the exact checked-out commit SHA;
4. copies repository contents to `components/<name>/`, excluding the `.git` directory;
5. updates the manifest with the pinned commit and UTC synchronization timestamp.

All upstreams are cloned successfully before the current snapshots are replaced. If any clone fails, synchronization stops rather than publishing a partial update.

The synchronizer does not execute upstream code, install dependencies, run component workflows, or push changes to upstream repositories.

## Run locally

Requirements: Python 3.11 or newer and Git available on PATH. No Python third-party packages are required.

```bash
python scripts/sync_components.py
```

Run from the repository root. Review the resulting diff before committing it.

## Automation

The GitHub Actions workflow supports manual dispatch and a weekly scheduled refresh. It uses the repository-scoped `GITHUB_TOKEN` to commit changes to this distribution repository only. It does not receive or require upstream write credentials.

## Reviewing a snapshot

For a component snapshot, inspect the matching entry in `manifest/components.json`, then compare its `pinned_commit` to the upstream GitHub commit. The snapshot is a source copy without the upstream Git history. Use the upstream repository for blame, branches, pull requests, tags, and full history.

## Failure policy

- A failed clone aborts the refresh.
- A non-public or inaccessible upstream aborts the refresh.
- A missing or malformed manifest aborts the refresh.
- Unknown or unapproved repository names abort the refresh.
- No fallback to private repositories, cached credentials, or guessed URLs is permitted.

## Limitations

The manifest records the upstream commit used for the snapshot, but it is not a cryptographic signature. A later enhancement may publish checksums or signed provenance attestations. Until then, verify upstream commit identities through GitHub and local Git.
