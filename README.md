# Zerg Coding Ecosystem

**One unified distribution point for independently maintained Zerg Coding repositories.**

The Zerg Coding Ecosystem repository brings the public Zerg Coding project family together in one place for discovery, review, download, and cross-component integration. It does not replace the component repositories or absorb their ownership.

- **Unified access:** the public component repositories are cataloged for source snapshot collection under `components/`.
- **Independent development:** each component remains independently reviewable and maintainable in its original GitHub repository.
- **Traceable provenance:** the component manifest records the upstream repository, synchronized commit, and synchronization time.
- **Human-governed integration:** synchronization is explicit, inspectable, and does not grant components authority over one another.
- **Public-only distribution:** private repositories and private research are excluded from this repository and every distribution workflow.

## Start here

1. Read [the architecture](docs/ARCHITECTURE.md) to understand the repository boundaries.
2. Browse [the component catalog](docs/COMPONENT-CATALOG.md).
3. Inspect [the component manifest](manifest/components.json) for upstream URLs and pinned revisions.
4. Review [the synchronization process](docs/SYNCHRONIZATION.md) before running or trusting a refresh.
5. Read [the integration model](docs/INTEGRATION.md) before treating component snapshots as a working integrated system.

## What this repository is

This repository is the **unified public distribution and integration layer** for Zerg Coding. It is designed to make the public project family available from one clone, while retaining each component's original repository as its authoritative development and review location.

The `components/` directory is the destination for synchronized source snapshots. The initial repository contains its instructions; the first synchronization run will populate the component directories. Snapshots are copies for convenience, not new upstreams. Each populated snapshot must identify the upstream URL and exact commit from which it was collected in `manifest/components.json`.

## What this repository is not

- It is not a replacement for `ZERG-CODING-MASTER`, which remains the ecosystem's governance and canonical registry repository.
- It is not a monorepo migration. Component repositories retain their independent histories, issue trackers, pull requests, releases, and review processes.
- It is not proof that all components are implemented or interoperable. Documentation, schemas, prototypes, and tested runtime capabilities must remain clearly distinguished.
- It is not a public mirror of private repositories. No private repository, private source, secret, credential, or private continuity material belongs here.

## Public component family

| Component | Responsibility | Upstream |
|---|---|---|
| ZERG-CODING-MASTER | Canonical index, governance, architecture, roadmap | [Repository](https://github.com/HuffmanMainNode/ZERG-CODING-MASTER) |
| ZERG-CODING-STANDARD | Zerg Coding Standard (ZCS) specification | [Repository](https://github.com/HuffmanMainNode/ZERG-CODING-STANDARD) |
| ZERG-TASK-CONTRACTS | Task and handoff contracts | [Repository](https://github.com/HuffmanMainNode/ZERG-TASK-CONTRACTS) |
| ZERG-HIVE-CORE | Orchestration and coordination architecture | [Repository](https://github.com/HuffmanMainNode/ZERG-HIVE-CORE) |
| ZERG-WORKER-KIT | Worker roles and skill manifests | [Repository](https://github.com/HuffmanMainNode/ZERG-WORKER-KIT) |
| ZERG-OBSERVATORY | Execution observability and evidence ledger | [Repository](https://github.com/HuffmanMainNode/ZERG-OBSERVATORY) |
| ZERG-SAFE-WORKSPACES | Workspace isolation and change control | [Repository](https://github.com/HuffmanMainNode/ZERG-SAFE-WORKSPACES) |
| ZERG-RESOURCE-GOVERNOR | Resource admission and backpressure | [Repository](https://github.com/HuffmanMainNode/ZERG-RESOURCE-GOVERNOR) |
| ZERG-FEEDBACK-ENGINE | Human feedback and regression workflow | [Repository](https://github.com/HuffmanMainNode/ZERG-FEEDBACK-ENGINE) |
| ZERG-STUDIO | Local-first operator control surface | [Repository](https://github.com/HuffmanMainNode/ZERG-STUDIO) |
| ZERG-AGENT-CONTINUITY-CENTER | Agent lifecycle, continuity, recovery, retirement | [Repository](https://github.com/HuffmanMainNode/ZERG-AGENT-CONTINUITY-CENTER) |
| XQC-ZERG-CODING-PROFILE | Unofficial public-source workflow research | [Repository](https://github.com/HuffmanMainNode/XQC-ZERG-CODING-PROFILE) |

The private engineering repository is intentionally not listed as a component or distribution dependency.

## Repository structure

```text
.
├── components/                 # Synchronized public source snapshots
├── docs/
│   ├── ARCHITECTURE.md
│   ├── COMPONENT-CATALOG.md
│   ├── INTEGRATION.md
│   └── SYNCHRONIZATION.md
├── manifest/
│   └── components.json         # Upstream URLs, roles, and pinned revisions
├── scripts/
│   └── sync_components.py      # Reproducible snapshot synchronizer
├── .github/workflows/
│   └── sync-components.yml     # Manual and scheduled synchronization
├── AGENTS.md
├── llms.txt
└── zerg-repository.json
```

## Synchronization and trust

A synchronization refresh copies the tracked contents of each allowlisted public upstream repository into this repository and records the upstream commit SHA. It does not push changes upstream, open pull requests, modify issues, or alter component repositories.

Reviewers should compare the recorded upstream commit with the component's own Git history. A snapshot is a convenience distribution artifact; the upstream repository remains authoritative.

Synchronization must fail closed if an upstream cannot be fetched or if the public allowlist cannot be read. It must never fall back to private repositories, guessed URLs, or unpinned local content. See [Synchronization](docs/SYNCHRONIZATION.md).

## Capability status

This repository begins as a distribution and documentation foundation. A source snapshot being present does not establish that its component is executable, secure, production-ready, or conformant. Cross-component integration claims require repeatable tests and published evidence.

## Contributing

Submit component-specific changes to the relevant upstream repository. Submit ecosystem-wide distribution, synchronization, manifest, or integration changes here. Cross-repository changes should be coordinated through explicit issues or pull requests and reviewed independently in each affected repository.

## License

No license is declared by this repository at this stage. Public visibility alone does not grant permission to reuse, modify, or redistribute code. Review the licensing status of each upstream component independently before reuse. A future ecosystem-wide licensing decision requires maintainer approval and must not silently override component-level licenses.

## Related resources

- [Zerg Coding Master](https://github.com/HuffmanMainNode/ZERG-CODING-MASTER)
- [Zerg Coding Standard](https://github.com/HuffmanMainNode/ZERG-CODING-STANDARD)
- [Zerg Coding Ecosystem documentation](docs/ARCHITECTURE.md)
