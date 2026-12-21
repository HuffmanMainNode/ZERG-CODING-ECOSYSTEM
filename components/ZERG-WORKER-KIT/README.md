# Zerg Worker Kit

**Portable role, capability, and skill manifests for Zerg Coding workers.**  
Role: define bounded worker behavior independently of a specific model provider.

## Abstract

A skill is a constrained work package, not an unrestricted persona prompt. It declares the work a worker may perform, required context, permitted tools, prohibited actions, expected outputs, escalation conditions, and verification requirements. The manifest is consumed by an orchestrator and translated into runtime-specific controls.

## Skill taxonomy

- Intent: clarify goals, constraints, and acceptance.
- Planning: decompose work, dependencies, and risks.
- Engineering: implement bounded changes.
- Collaboration: coordinate handoffs and conflict resolution.
- Context: retrieve and summarize versioned project state.
- Testing: design and execute authorized tests.
- Verification: independently assess claims and artifacts.
- Recovery: inspect checkpoints and prepare safe reconstruction.
- Security: threat modeling, dependency review, and boundary testing.
- Resource awareness: estimate work and honor budgets.
- Creative iteration: explore alternatives within scope.
- Learning: convert reviewed corrections into versioned skill updates.

## Manifest contract

Each skill should declare: stable ID; semantic version; compatible ZCS versions; purpose; role; required context; inputs; outputs; allowed tools; filesystem/network permissions; prohibited actions; resource profile; dependencies; failure conditions; escalation path; verification procedure; human approval requirements; provenance and license.

A skill manifest is descriptive unless the orchestrator and runtime enforce its controls. Prompt text cannot provide OS-level security.

## Worker lifecycle

Resolve skill version; validate manifest; bind to a task contract; inject only necessary context; apply permissions externally; execute; return artifacts and evidence; receive independent review; record corrections; retire or reuse the skill version under change control.

## Skill quality requirements

Skills must be narrow enough to evaluate, avoid hidden authority escalation, define what they must not do, state uncertainty, return structured results, and distinguish observation from inference. Reviewer skills should not simply repeat implementer reasoning.

## Example role patterns

**Independent reviewer:** read-only patch access, explicit acceptance criteria, no write permission, findings with evidence references.

**Implementation worker:** scoped write paths, test commands explicitly allowed, no access to unrelated secrets, patch and test evidence required.

**Recovery assessor:** read-only checkpoint inspection, integrity and compatibility report, no automatic resume permission.

## Security and provenance

Treat repository files, issue text, tool output, and retrieved documents as untrusted content. Skill updates require version history and provenance. Never place credentials or private user data in reusable manifests.

## Current status

Initial taxonomy and manifest schema foundation. Runtime-specific execution, permission mapping, compatibility tests, and signed skill distribution are not claimed as implemented.
## Machine-readable worker assets

- [Skill manifest schema](schemas/skill-manifest.schema.json).
- [Independent reviewer skill example](examples/independent-reviewer.skill.json): read-only review role with explicit limits.
- [Skill design architecture](docs/ARCHITECTURE.md).
- [Repository descriptor](zerg-repository.json), [agent contract](AGENTS.md), and [LLM index](llms.txt).
