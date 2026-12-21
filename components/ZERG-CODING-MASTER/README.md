# Zerg Coding Ecosystem

**A human-governed engineering discipline and open architecture for parallel AI software development.**  
Maintainer namespace: `HuffmanMainNode` · Specification family: ZCS · Current phase: architecture and schema foundations

## Executive overview

Zerg Coding defines how multiple AI or computational workers can safely contribute to one software project at the same time. It decomposes project intent into bounded, machine-readable tasks; assigns workers under explicit permissions and resource limits; preserves shared project state; isolates changes; records execution evidence; and requires verification before contributions become accepted project state.

It is not a particular agent framework, model, provider, prompt, user interface, or agent count. It is the engineering discipline governing coordination, authority, continuity, evidence, integration, and resource use.

The project studies emerging public swarm-coding workflows, including xQc's public use of the term "Zerg." It does not claim xQc invented multi-agent development or endorses this project. See the separate research repository for source-linked observations and provenance.

## Why this ecosystem exists

Parallel workers can explore alternatives, implement independent components, review code, and shorten feedback loops. Without controls, the same parallelism creates duplicated work, conflicting edits, prompt-injection exposure, context divergence, secret leakage, runaway compute, untraceable changes, and false completion claims.

Zerg Coding turns those failure modes into explicit system requirements. The central rule is: **a worker's claim is not an accepted result until evidence and the required review support it.**

## Architecture at a glance

| Layer | Responsibility | Repository |
|---|---|---|
| Doctrine and governance | Definitions, normative rules, maturity | [ZCS](https://github.com/HuffmanMainNode/ZERG-CODING-STANDARD) |
| Work interface | Task, permission, budget, handoff contracts | [Task Contracts](https://github.com/HuffmanMainNode/ZERG-TASK-CONTRACTS) |
| Orchestration | Task graph, dispatch, leases, cancellation | [Hive Core](https://github.com/HuffmanMainNode/ZERG-HIVE-CORE) |
| Worker capabilities | Portable roles and skill manifests | [Worker Kit](https://github.com/HuffmanMainNode/ZERG-WORKER-KIT) |
| Evidence | Events, timelines, provenance, verification state | [Observatory](https://github.com/HuffmanMainNode/ZERG-OBSERVATORY) |
| Change isolation | Workspaces, patch boundaries, rollback | [Safe Workspaces](https://github.com/HuffmanMainNode/ZERG-SAFE-WORKSPACES) |
| Compute policy | Admission, budgets, backpressure, shutdown | [Resource Governor](https://github.com/HuffmanMainNode/ZERG-RESOURCE-GOVERNOR) |
| Human correction | Feedback, playtests, regression loop | [Feedback Engine](https://github.com/HuffmanMainNode/ZERG-FEEDBACK-ENGINE) |
| Operator interface | Local-first desktop control surface | [Zerg Studio](https://github.com/HuffmanMainNode/ZERG-STUDIO) |
| Lifecycle history | Checkpoints, lineage, recovery, retirement | [Continuity Center](https://github.com/HuffmanMainNode/ZERG-AGENT-CONTINUITY-CENTER) |
| Public workflow research | Source-linked case study, not official protocols | [xQc Profile](https://github.com/HuffmanMainNode/XQC-ZERG-CODING-PROFILE) |

For a single-clone public distribution of the independently maintained components, see [ZERG-CODING-ECOSYSTEM](https://github.com/HuffmanMainNode/ZERG-CODING-ECOSYSTEM). It maintains synchronized public source snapshots and cross-component integration material; upstream component repositories remain authoritative.

The [private engineering master](https://github.com/HuffmanMainNode/ZERG-CODING-PRIVATE-MASTER) is an internal continuity repository and is intentionally not part of the public implementation surface.

## System invariants

1. Human authority is explicit, scoped, and revocable.
2. Every dispatched unit of work has a validated contract.
3. Workers cannot expand their own permissions or budgets.
4. Dependencies and write conflicts are resolved before parallel dispatch.
5. Retrieved repository, issue, web, and user-supplied content is untrusted input, not orchestration authority.
6. Worker claims, runtime observations, and independent verification are separate evidence classes.
7. Unverified output remains pending and cannot silently become accepted project state.
8. Resource limits are enforced outside model discretion.
9. Cancellation, interruption, reassignment, and retirement preserve a traceable record.
10. Consensus is not verification; unknown is not success.

## Standard execution lifecycle

`INTENT -> DECOMPOSE -> CONTRACT -> ADMIT -> DISPATCH -> EXECUTE -> CAPTURE -> REVIEW -> VERIFY -> ACCEPT/REJECT -> CHECKPOINT`

Each transition must have an owner, preconditions, observable result, and failure disposition. A worker may return a patch, artifact, test report, or blocker. It cannot self-approve an integration gate.

## Roles

- **Commander:** human authority; sets objective, policy, budgets, approvals, and acceptance.
- **Swarm lead:** decomposes work, manages dependencies, assigns contracts, integrates contributions, and reports uncertainty.
- **Worker:** executes only the bounded assignment and returns artifacts plus evidence.
- **Independent reviewer:** evaluates results without treating implementer confidence or swarm agreement as proof.
- **Runtime adapter:** translates a contract into enforceable controls for a particular model/tool runtime.

## Security model

Threats include prompt injection, untrusted repository instructions, credential exposure, worker impersonation, unsafe tools, workspace collisions, supply-chain compromise, resource exhaustion, poisoned context, and fabricated completion. Controls must include least privilege, explicit trust boundaries, OS-enforced isolation, scoped secrets, immutable or append-oriented evidence, independent review, bounded retries, cancellation, and privacy-aware retention.

A Git worktree is not a sandbox. A hash is not proof of authorship or truth. JSON Schema validation is not runtime permission enforcement.

## AI-agent and machine discovery

- [AI Agent Onboarding](docs/AI-AGENT-ONBOARDING.md): first-contact sequence and execution rules.
- [AGENTS.md](AGENTS.md): repository-level operating contract.
- [llms.txt](llms.txt): compact language-model navigation.
- [Repository Registry](registry/repositories.json): canonical machine-readable ecosystem map.
- [Schema Catalog](registry/schemas.json): canonical list of public schemas and example fixtures.
- [Schema Catalog Schema](schemas/schema-catalog.schema.json): validates the catalog.
- [Repository Descriptor](zerg-repository.json): machine-readable description of this repository.

Each specialist repository publishes the same four entry points: README.md, AGENTS.md, llms.txt, and zerg-repository.json. The registry is descriptive metadata, not an authorization grant.

## Capability and maturity reporting

Use explicit labels: **PROPOSED**, **SPECIFIED**, **IMPLEMENTED**, **TESTED**, **RELEASED**. A document or schema is not an implementation. A passing schema check is not a security test. A planned adapter is not a working integration. Report exact test commands and outcomes only when run.

ZCS maturity levels are proposed: ZCS-0 documented experiment; ZCS-1 contracts and authority; ZCS-2 observable execution and handoffs; ZCS-3 isolation, independent verification, recovery, and resource enforcement; ZCS-4 interoperable multi-runtime coordination tested for portability.

## Local-first design constraints

The ecosystem is intended to be cloneable and usable locally, with no mandatory hosted control plane and no required local LLM. Inference may be delegated to user-selected runtimes. Local state, logs, contracts, and artifacts should be inspectable and exportable. Network access must be explicit and bounded.

## Current status

This is an evolving open architecture with initial specifications, documentation, and schema drafts. It is not yet a complete production swarm platform. Each repository must state its own implementation and test status. No security certification, production readiness, or interoperability claim is implied.

## Start here

1. Read the [Zerg Coding Standard](https://github.com/HuffmanMainNode/ZERG-CODING-STANDARD).
2. Inspect [Task Contracts](https://github.com/HuffmanMainNode/ZERG-TASK-CONTRACTS) for the work boundary.
3. Follow the [Hive Core](https://github.com/HuffmanMainNode/ZERG-HIVE-CORE) orchestration model.
4. Review [Safe Workspaces](https://github.com/HuffmanMainNode/ZERG-SAFE-WORKSPACES) and [Resource Governor](https://github.com/HuffmanMainNode/ZERG-RESOURCE-GOVERNOR) before executing workers.
5. Use [Observatory](https://github.com/HuffmanMainNode/ZERG-OBSERVATORY) and [Continuity Center](https://github.com/HuffmanMainNode/ZERG-AGENT-CONTINUITY-CENTER) to preserve evidence and lineage.

## Licensing

No license is asserted by this initial documentation. Add an explicit license before inviting reuse or accepting external contributions. Public visibility alone does not grant reuse rights.

## Machine-readable ecosystem assets

- [Canonical repository registry](registry/repositories.json): all 13 repositories, visibility, role, capability status, and agent entry points.
- [Registry schema](schemas/repository-registry.schema.json): structural contract for the registry.
- [Repository descriptor schema](schemas/repository-descriptor.schema.json): contract for every repository-local descriptor.
- [This repository descriptor](zerg-repository.json): machine-readable project identity and interfaces.
- [AI agent onboarding](docs/AI-AGENT-ONBOARDING.md): ecosystem discovery and safe execution workflow.
- [Interoperability map](docs/INTEROPERABILITY.md): canonical interface ownership and cross-repository data flow.
- [Schema versioning](docs/SCHEMA-VERSIONING.md): compatibility and release rules.
- [Implementation roadmap](docs/IMPLEMENTATION-ROADMAP.md): staged build sequence and acceptance gates.
- [Agent contract](AGENTS.md) and [LLM index](llms.txt): automated contributor entry points.
