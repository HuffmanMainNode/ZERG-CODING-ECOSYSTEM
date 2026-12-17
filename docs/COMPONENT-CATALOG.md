# Component Catalog

This catalog describes the public repositories included in the distribution manifest. Their upstream repositories remain authoritative for implementation, history, issues, and releases.

| Repository | Role | Primary concern |
|---|---|---|
| [ZERG-CODING-MASTER](https://github.com/HuffmanMainNode/ZERG-CODING-MASTER) | Governance and canonical index | Ecosystem registry, doctrine, architecture, roadmap |
| [ZERG-CODING-STANDARD](https://github.com/HuffmanMainNode/ZERG-CODING-STANDARD) | Normative specification | ZCS requirements, lifecycle, roles, conformance |
| [ZERG-TASK-CONTRACTS](https://github.com/HuffmanMainNode/ZERG-TASK-CONTRACTS) | Data contracts | Machine-readable tasks and handoffs |
| [ZERG-HIVE-CORE](https://github.com/HuffmanMainNode/ZERG-HIVE-CORE) | Orchestration architecture | Worker registry, task graph, scheduling, leases, recovery |
| [ZERG-WORKER-KIT](https://github.com/HuffmanMainNode/ZERG-WORKER-KIT) | Worker definitions | Portable role and skill manifests |
| [ZERG-OBSERVATORY](https://github.com/HuffmanMainNode/ZERG-OBSERVATORY) | Observability architecture | Events, provenance, evidence, execution timelines |
| [ZERG-SAFE-WORKSPACES](https://github.com/HuffmanMainNode/ZERG-SAFE-WORKSPACES) | Workspace safety | Isolation, ownership, patch review, rollback |
| [ZERG-RESOURCE-GOVERNOR](https://github.com/HuffmanMainNode/ZERG-RESOURCE-GOVERNOR) | Resource governance | Admission, concurrency, backpressure, resource ceilings |
| [ZERG-FEEDBACK-ENGINE](https://github.com/HuffmanMainNode/ZERG-FEEDBACK-ENGINE) | Feedback workflow | Human feedback, task conversion, regression loop |
| [ZERG-STUDIO](https://github.com/HuffmanMainNode/ZERG-STUDIO) | Operator interface | Local-first control surface and runtime connections |
| [ZERG-AGENT-CONTINUITY-CENTER](https://github.com/HuffmanMainNode/ZERG-AGENT-CONTINUITY-CENTER) | Agent lifecycle | Checkpoints, restoration, lineage, retirement |
| [XQC-ZERG-CODING-PROFILE](https://github.com/HuffmanMainNode/XQC-ZERG-CODING-PROFILE) | Research case study | Unofficial public-source workflow observations and proposals |

## Excluded

`ZERG-CODING-PRIVATE-MASTER` is intentionally excluded. It is not a public component, dependency, or distribution source.

## Status interpretation

The role descriptions explain intended responsibilities. They are not maturity ratings. Consult each upstream repository's capability status, source, tests, and release evidence before relying on a capability.
