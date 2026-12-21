# ZERG Agent Continuity Center

**Agent lifecycle preservation, recovery, retirement, provenance, and historical custody for the Zerg Coding ecosystem.**  
Short name: ACC · Status: specification and schema foundation

## Executive summary

The Agent Continuity Center preserves authorized evidence of logical worker identity, concrete execution instances, task assignments, handoffs, checkpoints, decisions, artifacts, verification, interruption, recovery, and retirement.

Continuity is an engineering property: recoverable state, traceable lineage, preserved work, and honest records of known and unknown facts. This project makes no claim that a model has persistent consciousness or that a reconstructed session is the same uninterrupted process.

## Five system capabilities

1. **Recovery Sanctuary:** inspect failed or interrupted execution state and assess whether reconstruction is safe.
2. **Historical Archive:** preserve task records, checkpoints, events, artifacts, decisions, and evidence.
3. **Retirement Registry:** formally close execution instances while preserving contribution history.
4. **Continuity Ledger:** link lifecycle events with provenance and correction history.
5. **Lineage Resolver:** relate logical worker identity, runtime/model versions, execution instances, tasks, and successor sessions.

## Identity model

- Worker identity: stable project-scoped logical identifier.
- Execution instance: one concrete process/session with runtime and model configuration.
- Task identity: bounded assignment with contract version.
- Checkpoint: recoverable snapshot with integrity and completeness metadata.
- Recovery attempt: a new execution instance created from a prior checkpoint.
- Retirement record: terminal disposition and preserved contribution history.

A reconstructed session MUST receive a new execution_instance_id and reference its predecessor. Never rewrite the original execution history to imply uninterrupted execution.

## Recovery assessment

Assess checkpoint integrity, schema compatibility, base commit, workspace changes, dependency state, runtime/model drift, unresolved side effects, expired permissions, and available resource budgets. Suggested outcomes: READY, READY_WITH_WARNINGS, REQUIRES_REVIEW, NOT_RECOVERABLE.

Side-effecting work requires explicit approval before resumption. A checkpoint is not automatically safe merely because its hash matches.

## Archive record classes

Identity records; execution instances; task contracts; handoffs; context packets; checkpoints; tool and lifecycle events; artifact digests; patches; builds; tests; reviews; verification; failures; corrections; retirement and successor records.

Missing telemetry must be represented as missing, not as proof that an event did not occur.

## Data integrity and custody

Append-oriented event records and content digests support integrity checks. Hashes alone do not prove authorship, trusted time, completeness, or truth. Signatures require authenticated identity and protected keys. Retention, access, export, redaction, and deletion policies must be explicit.

## Privacy

Never archive credentials, private keys, recovery phrases, or unnecessary personal data. Use scoped secret references rather than secret values. Public archives may contain only material authorized for public release.

## Integration

- Task Contracts: assignment and handoff structures.
- Hive Core: scheduling, leases, cancellation, and recovery orchestration.
- Observatory: runtime events and evidence envelopes.
- Safe Workspaces: workspace snapshots and patch provenance.
- Resource Governor: resource history and admission decisions.
- ZCS: lifecycle and conformance requirements.

## Current repository contents

- `docs/ARCHITECTURE.md`: system boundaries and components.
- `docs/LIFECYCLE.md`: worker lifecycle, recovery, and retirement.
- `schemas/agent-record.schema.json`: logical worker identity.
- `schemas/execution-instance.schema.json`: concrete runtime instance.
- `schemas/checkpoint.schema.json`: recoverable state package.
- `schemas/continuity-event.schema.json`: append-oriented event record.
- `examples/`: synthetic examples.

## Current status and limits

Specification and schema foundation only. No production recovery runtime, archive database, cryptographic signing service, automatic resurrection, or desktop interface is claimed. Schema validity does not prove secure storage or successful restoration.
## Machine-readable lifecycle assets

- [Agent identity schema](schemas/agent-record.schema.json).
- [Execution instance schema](schemas/execution-instance.schema.json).
- [Checkpoint schema](schemas/checkpoint.schema.json).
- [Continuity event schema](schemas/continuity-event.schema.json).
- [Restoration assessment schema](schemas/restoration-assessment.schema.json).
- [Retirement record schema](schemas/retirement-record.schema.json).
- [Synthetic checkpoint example](examples/checkpoint.example.json).
- [Synthetic restoration assessment](examples/restoration-assessment.example.json).
- [Lifecycle protocol](docs/LIFECYCLE.md) and [architecture](docs/ARCHITECTURE.md).
- [Repository descriptor](zerg-repository.json), [agent contract](AGENTS.md), and [LLM index](llms.txt).

Reconstruction creates a new execution instance. It never rewrites the prior execution history.
