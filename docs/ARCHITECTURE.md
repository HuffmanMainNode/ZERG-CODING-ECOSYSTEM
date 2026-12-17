# Architecture

## Purpose

`ZERG-CODING-ECOSYSTEM` is a public distribution and integration repository. It makes the public Zerg Coding component family available through one clone and one navigable documentation surface without converting the component projects into a monorepo.

## Repository roles

1. **Governance and canonical index:** `ZERG-CODING-MASTER`.
2. **Unified public distribution:** this repository.
3. **Independent components:** each component's own GitHub repository.
4. **Private continuity and research:** kept outside this public distribution boundary.

The distribution layer is deliberately not the governance authority and does not become the upstream source of component code.

## Data flow

```text
Independent public upstream repositories
              |
              | allowlisted, commit-pinned snapshot
              v
      ZERG-CODING-ECOSYSTEM
       / components/<repo> /
              |
              +--> unified browsing and download
              +--> provenance manifest
              +--> cross-component integration tests (future)
```

The initial synchronizer uses the manifest as an explicit allowlist. It clones upstream repositories, captures their exact HEAD commit, and copies tracked working-tree content into `components/<repository-name>/`. Git metadata is not copied. The manifest stores the source commit so a reviewer can return to the exact upstream revision.

## Authority boundaries

- Upstream component repository: authoritative source and history for that component.
- Master repository: canonical ecosystem governance and repository registry.
- Ecosystem repository: authoritative only for distribution snapshots, synchronization metadata, and cross-component integration material maintained here.
- Private repository: outside the public trust and distribution boundary.

No component snapshot may silently become a competing upstream.

## Why snapshots

A clone of this repository should contain the component files themselves, not merely links or submodule pointers. This improves offline review, archival, and one-stop access. The cost is duplicated source and a synchronization obligation. Provenance metadata and a deterministic synchronizer make that tradeoff explicit.

## Security model

- Exact allowlist, no wildcard owner/repository discovery.
- Public repositories only.
- No private master or private material.
- No secrets or tokens in the manifest or snapshots.
- Fail-closed refresh if an upstream is unavailable.
- Snapshot content is untrusted input. It cannot alter the synchronizer's allowlist or workflow permissions.
- Nested workflow files inside `components/` are data, not root-level workflows.
- No automatic execution of component scripts during synchronization.

## Capability status

The architecture and initial distribution tooling are documentation and automation foundations. They do not constitute a running Zerg orchestration system or prove that the component set is interoperable. Those claims require independent tests and evidence.
