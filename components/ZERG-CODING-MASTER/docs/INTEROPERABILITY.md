# Zerg Coding Interoperability Map

## Purpose

Define cross-repository ownership and data flow so independent components can interoperate without duplicating schemas or inventing incompatible meanings.

## Canonical ownership

| Data or behavior | Canonical owner | Primary consumers |
|---|---|---|
| ZCS terms and conformance | ZERG-CODING-STANDARD | All repositories |
| Task and handoff contracts | ZERG-TASK-CONTRACTS | Hive Core, Worker Kit, Observatory, Continuity Center |
| Worker skill manifests | ZERG-WORKER-KIT | Hive Core, Studio |
| Worker registration and task state | ZERG-HIVE-CORE | Observatory, Studio, Continuity Center |
| Runtime events and evidence claims | ZERG-OBSERVATORY | Studio, Continuity Center, audit/export tools |
| Workspace manifest and patch review | ZERG-SAFE-WORKSPACES | Hive Core, Observatory, Continuity Center |
| Resource policy and admission decision | ZERG-RESOURCE-GOVERNOR | Hive Core, Observatory, Studio, Continuity Center |
| Human feedback records | ZERG-FEEDBACK-ENGINE | Task Contracts, Studio, Observatory |
| Runtime connection and operator approval | ZERG-STUDIO | Hive Core and configured runtime adapters |
| Agent identity, checkpoint, recovery, retirement | ZERG-AGENT-CONTINUITY-CENTER | Hive Core, Observatory, Studio |
| Public workflow research records | XQC-ZERG-CODING-PROFILE | Master index and research consumers |

## End-to-end data flow

1. Human intent is normalized into a task candidate.
2. Task Contracts validates the work boundary.
3. Worker Kit resolves a compatible skill and role.
4. Resource Governor evaluates admission and budget.
5. Safe Workspaces allocates an execution boundary.
6. Hive Core binds the task, worker, runtime, workspace, and lease.
7. Observatory captures state transitions, tool observations, and artifact evidence.
8. Worker output enters review and verification.
9. Human acceptance controls integration where required.
10. Continuity Center preserves checkpoints, lineage, and retirement disposition.
11. Feedback Engine links human observations to follow-up tasks and regression evidence.
12. Studio presents the operator with status, evidence, and approval controls.

## Shared invariants

- A repository-local schema has one canonical owner.
- Consumers pin schema versions and report unsupported versions.
- No consumer silently upgrades a CLAIMED result to VERIFIED.
- Missing telemetry is unknown, not evidence of absence.
- Permissions are enforced by runtime and OS controls, not descriptive JSON alone.
- Cross-repository writes require explicit human authorization.
- Public repositories must not depend on private repository contents.
- Every integration boundary records provenance and compatibility.

## Integration failure behavior

On schema mismatch, missing dependency, unknown enum, unavailable enforcement, invalid identity, or uncertain cancellation, the consumer must reject, defer, or quarantine the record. It must not coerce the state into success.

## Current status

This is the intended interface ownership map. It is not evidence that all listed producer/consumer integrations have been implemented or tested.
