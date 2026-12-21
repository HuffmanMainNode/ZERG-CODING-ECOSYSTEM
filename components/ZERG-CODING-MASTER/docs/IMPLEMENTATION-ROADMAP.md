# Implementation Roadmap

**Roadmap status:** proposed sequence; no phase is complete merely because it is documented.

## Build strategy

Build the smallest verifiable local system first. Do not begin with a large autonomous swarm or desktop shell. The first executable milestone should validate contracts, produce deterministic state transitions, preserve evidence, and reject unsafe inputs.

## Phase 0: Specification and data-contract stabilization

**Repositories:** ZERG-CODING-STANDARD, ZERG-TASK-CONTRACTS, ZERG-WORKER-KIT, ZERG-AGENT-CONTINUITY-CENTER.

Deliverables:
- versioned schemas and synthetic positive/negative fixtures;
- schema compatibility policy;
- canonical field semantics and enumerations;
- cross-repository ownership map;
- documented trust boundaries and threat model.

Acceptance:
- schemas validate under a Draft 2020-12 validator;
- every example validates against its declared schema;
- invalid, unknown-version, and permission-escalation fixtures are rejected;
- all public interfaces have version and compatibility notes.

## Phase 1: Contract validator and local command-line tooling

**Primary repository:** ZERG-TASK-CONTRACTS.

Deliverables:
- local validator for task and handoff contracts;
- semantic checks for deadlines, dependencies, path scopes, budgets, and required acceptance criteria;
- deterministic machine-readable validation output;
- no network requirement for core validation.

Acceptance:
- positive and negative fixture suite;
- deterministic results for identical inputs;
- clear field-path errors;
- no execution of contract-provided commands during validation.

## Phase 2: Evidence ledger

**Primary repository:** ZERG-OBSERVATORY.

Deliverables:
- local append-oriented event store;
- event envelope validation;
- event correlation and task timeline export;
- explicit evidence states and privacy classification.

Acceptance:
- duplicate event ingestion is idempotent;
- event ordering uncertainty is represented;
- malformed events are quarantined;
- missing telemetry is not represented as proof of absence;
- export preserves schema versions and source references.

## Phase 3: Workspace boundary

**Primary repository:** ZERG-SAFE-WORKSPACES.

Deliverables:
- per-task workspace allocation;
- changed-file manifest and patch export;
- path/symlink validation;
- secret scanning hook;
- explicit isolation capability report.

Acceptance:
- protected paths cannot be modified through supported enforcement;
- path traversal and symlink escape tests fail closed;
- patch scope is checked before integration;
- worktree-only mode is labeled as version-control separation, not sandboxing;
- external side effects are separately recorded.

## Phase 4: Resource admission

**Primary repository:** ZERG-RESOURCE-GOVERNOR.

Deliverables:
- local concurrency and process limits;
- budget policy evaluation;
- retry/backoff controller;
- cancellation and graceful shutdown;
- usage records with source and uncertainty.

Acceptance:
- configured hard limits are enforced by runtime/OS controls;
- unavailable metrics remain unavailable;
- retry storms are bounded;
- shutdown stops new dispatch and records termination certainty.

## Phase 5: Hive orchestration

**Primary repository:** ZERG-HIVE-CORE.

Deliverables:
- task graph and dependency scheduler;
- worker/runtime registry;
- contract-bound dispatch and expiring leases;
- bounded retries, cancellation, and recovery coordination;
- adapters to Observatory, Safe Workspaces, and Resource Governor.

Acceptance:
- no dispatch without contract, identity, workspace, and resource admission;
- duplicate dispatch does not create untracked side effects;
- worker claims do not auto-accept results;
- cancellation races and adapter loss have explicit states.

## Phase 6: Continuity archive

**Primary repository:** ZERG-AGENT-CONTINUITY-CENTER.

Deliverables:
- local archive index;
- checkpoint manifest and integrity verification;
- execution lineage and retirement registry;
- recovery assessment and reconstruction as a new execution instance;
- export and retention controls.

Acceptance:
- checkpoint corruption is detected;
- incompatible runtime/schema versions require review;
- recovery never overwrites prior execution history;
- side-effecting work requires approval before resumption;
- retirement preserves artifacts and unresolved work.

## Phase 7: Feedback and operator interface

**Repositories:** ZERG-FEEDBACK-ENGINE, ZERG-STUDIO.

Deliverables:
- feedback records linked to build/commit and task contracts;
- local operator surface for status, approvals, evidence, budgets, and recovery;
- explicit runtime/network connections;
- local export and offline project inspection.

Acceptance:
- observation and interpretation remain separate;
- media capture is consent-based and privacy-minimized;
- consequential actions require visible operator approval;
- no mandatory hosted backend or local LLM is required.

## Release gates

Every release candidate must publish exact source commit, version, supported platforms, dependencies, build instructions, test commands and results, known limitations, security boundaries, and a reproducible artifact or source package.

## Non-goals for the first executable milestone

- autonomous self-expanding permissions;
- unrestricted shell access;
- hidden background agents;
- automatic publication or deployment;
- blockchain/token-based compute incentives;
- claims of sentient or persistent model identity;
- production security certification without independent assessment.
