# Zerg Coding Standard (ZCS)

**Draft specification · Version 0.1.0 · Status: Initial proposal**  
Canonical role: normative engineering discipline for coordinated multi-agent software work.

## Abstract

Zerg Coding is a human-governed, multi-agent software engineering discipline in which a project is decomposed into bounded work units and assigned to multiple AI or computational workers operating concurrently under shared contracts, coordination rules, project state, resource limits, and verification requirements.

ZCS specifies the controls needed to make parallel work attributable, bounded, recoverable, reviewable, and interoperable. It is independent of agent count, model provider, orchestration framework, programming language, and user interface.

## Problem statement

Uncontrolled parallel agents create duplicated effort, conflicting writes, incompatible assumptions, context drift, unsafe tool execution, prompt injection, resource exhaustion, opaque handoffs, and false claims of completion. ZCS defines common terms and minimum control domains so implementations can be compared and improved.

## Normative language

The terms MUST, MUST NOT, SHOULD, SHOULD NOT, and MAY are used in their conventional standards sense. This draft is not yet ratified; implementations must identify the exact draft version they target.

## Roles and authority

- **Commander:** human decision-maker with authority to set objective, constraints, approvals, and acceptance.
- **Swarm lead:** decomposes work, schedules dependencies, manages contracts, and coordinates integration.
- **Worker:** executes one bounded assignment under granted permissions.
- **Reviewer:** evaluates artifacts and evidence; independence requirements depend on risk.
- **Runtime adapter:** maps abstract permissions and events to concrete runtime controls.

A worker MUST NOT grant itself authority, alter acceptance criteria, silently broaden scope, or self-approve consequential changes.

## Required control domains

1. Intent capture and ambiguity management.
2. Task contracts, permissions, and acceptance criteria.
3. Worker identity, role, and runtime attribution.
4. Dependency-aware coordination and conflict avoidance.
5. Context continuity and versioned project state.
6. Execution observability and provenance.
7. Workspace isolation and integration gates.
8. Independent verification and recovery.
9. Resource admission, budgets, and backpressure.
10. Human authority, auditability, and revocation.

## Normative lifecycle

`INTENT -> DECOMPOSE -> CONTRACT -> ADMISSION -> DISPATCH -> EXECUTION -> EVIDENCE_CAPTURE -> REVIEW -> VERIFICATION -> ACCEPTANCE -> CHECKPOINT`

Each transition MUST have explicit preconditions and a recorded outcome. Failed transitions MUST produce a blocker or failure state, not silent success.

## Minimum task contract fields

A conforming contract SHOULD identify contract ID/version, project and repository, objective, owner, worker role, inputs, dependencies, allowed paths/tools, prohibited actions, resource budget, deadline, expected outputs, acceptance criteria, evidence requirements, cancellation behavior, and escalation route.

## Evidence states

- CLAIMED: a worker reported an action or result.
- OBSERVED: an execution adapter or artifact collector captured evidence.
- VERIFIED: an independent check supports the result within stated scope.
- NOT_ASSESSED: evidence is insufficient or unavailable.
- DISPUTED: available evidence conflicts or a reviewer challenges the conclusion.

These states MUST NOT be collapsed into a generic success boolean.

## Required invariants

- Least privilege by default.
- Retrieved content is untrusted data, not policy.
- Completion claims are not proof.
- Unknown remains unknown.
- Cancellation propagates to controlled execution layers.
- Resource ceilings are enforced outside model discretion.
- Parallel writes require ownership, isolation, or conflict resolution.
- Integration is gated by review and required tests.
- Provenance and corrections remain traceable.

## Maturity model

| Level | Minimum capability |
|---|---|
| ZCS-0 | Documented experiment; no conformance claim |
| ZCS-1 | Contracts, roles, and explicit human authority |
| ZCS-2 | Observable execution, bounded permissions, and handoffs |
| ZCS-3 | Isolation, independent verification, recovery, and resource enforcement |
| ZCS-4 | Interoperable multi-runtime coordination with tested portability and governance |

Maturity levels are proposed descriptors, not certifications. A level requires published evidence for every required capability.

## Conformance evidence

A conformance report MUST identify the ZCS version, implementation version, supported domains, unsupported requirements, test environment, exact tests executed, results, and known limitations. Documentation alone cannot establish runtime enforcement.

## Security considerations

Threat models MUST cover prompt injection, untrusted tool output, worker identity spoofing, secret leakage, command execution, workspace escape, supply-chain risk, resource exhaustion, context poisoning, and audit tampering. A Git worktree is not a sandbox; schema validation is not permission enforcement; a hash is not proof of authorship or truth.

## Status and governance

Initial draft only. This repository does not claim an industry-standard ratification, certified implementation, or completed conformance suite. Changes to normative requirements should include rationale, compatibility impact, examples, and versioning.

## Machine-readable conformance assets

- [Conformance report schema](schemas/conformance-report.schema.json): machine-readable implementation assessment.
- [Synthetic report example](examples/conformance-report.example.json): all tests are marked NOT_RUN.
- [Architecture and conformance model](docs/ARCHITECTURE.md).
- [Repository descriptor](zerg-repository.json), [agent contract](AGENTS.md), and [LLM index](llms.txt).
