# Zerg Studio

**Local-first desktop command center for human-governed multi-agent software engineering.**  
Role: the operator interface connecting project intent, orchestration, workers, evidence, budgets, and approval.

## Product definition

Zerg Studio is the human control surface for the Zerg Coding ecosystem. It connects existing AI runtimes to local orchestration and governance components. It is not a model provider, hosted SaaS product, or autonomous authority. A hosted backend must not be required for core local workflows.

## Operator workflows

- Create/open a local project and inspect its repository state.
- Connect user-selected model and agent runtimes.
- Capture intent and produce reviewable task decomposition.
- Inspect contracts, permissions, dependencies, and resource budgets.
- Start, pause, redirect, cancel, or terminate work within explicit controls.
- View worker state, task graph, leases, blockers, and runtime health.
- Inspect diffs, tool evidence, tests, and verification status.
- Approve or reject integration candidates.
- Record feedback and link it to tasks.
- Create, inspect, export, and restore checkpoints.
- Review agent lineage and retirement records.

## System boundaries

Studio is a client and policy presentation layer. Hive Core owns orchestration state; Task Contracts define work boundaries; Safe Workspaces handles isolation; Resource Governor handles admission; Observatory records events; Continuity Center preserves lineage and recovery history. Studio must not silently duplicate or override those authorities.

## Local-first requirements

- No mandatory hosted control plane.
- No mandatory local LLM; inference is delegated to user-selected runtimes.
- Local project and event data are inspectable and exportable.
- Network connections are explicit, scoped, and visible.
- Credentials are stored using platform-appropriate secure storage, not in project files.
- Offline-capable functions should remain available where external inference is not required.

## Hardware-conscious design

The client should remain usable on modest hardware. Avoid bundling a local model or heavyweight always-on services by default. Use bounded event buffers, incremental indexing, lazy views, and explicit resource controls. Do not require high-memory local inference.

## Packaging targets

Windows installer and portable package; macOS DMG; Linux AppImage. Packaging targets are planned, not current releases.

## Security requirements

Human approval for consequential actions; least-privilege runtime connections; clear trust boundaries; visible tool and network activity; safe cancellation; patch review; secret redaction; exportable audit history; no hidden execution after termination request.

## Current status

Product architecture proposal. No installable application, signed package, runtime connector, or release is claimed. Each UI feature must be tied to a working interface and tested acceptance criteria before being marked implemented.
## Machine-readable operator assets

- [Runtime connection schema](schemas/runtime-connection.schema.json).
- [Operator approval schema](schemas/operator-approval.schema.json).
- [Runtime connection example](examples/runtime-connection.example.json).
- [Operator approval example](examples/operator-approval.example.json).
- [Architecture](docs/ARCHITECTURE.md), [repository descriptor](zerg-repository.json), [agent contract](AGENTS.md), and [LLM index](llms.txt).
