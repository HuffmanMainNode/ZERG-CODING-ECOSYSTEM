# Integration Model

## Goal

Define how independently maintained components can be reviewed and integrated without erasing their boundaries or overstating current implementation.

## Integration stages

1. **Discover:** identify a component and its authoritative upstream.
2. **Pin:** select an exact upstream commit or release.
3. **Inspect:** review schemas, interfaces, permissions, dependencies, and capability claims.
4. **Map:** document producers, consumers, ownership, and failure behavior.
5. **Validate:** run contract and compatibility tests in a controlled environment.
6. **Integrate:** connect components only through documented interfaces.
7. **Observe:** preserve evidence of inputs, outputs, versions, errors, and verification.
8. **Release:** publish a compatibility record that identifies exact component revisions.

## Initial dependency direction

The intended conceptual flow is:

- ZCS defines requirements and conformance vocabulary.
- Task Contracts define portable work assignments and handoffs.
- Worker Kit describes worker roles and skills.
- Hive Core coordinates work and lifecycle transitions.
- Resource Governor supplies admission and resource policy.
- Safe Workspaces controls where changes are prepared and reviewed.
- Observatory records execution events and evidence.
- Feedback Engine turns human observations into actionable feedback and regression cases.
- Agent Continuity Center preserves session lineage and recovery records.
- Studio provides the human operator surface.
- Master maintains canonical governance and registry.
- Ecosystem distributes public snapshots and maintains cross-component integration material.

This is a proposed responsibility map, not proof that these components currently exchange data at runtime.

## Contract ownership

A contract should have one clearly identified authoritative owner. Consumers should pin a supported contract version and reject or quarantine unsupported major versions rather than silently coercing data. Schema changes require compatibility notes and fixtures.

## Integration evidence

A future compatibility record should include:
- component names and exact upstream commit SHAs;
- runtime and dependency versions;
- contract/schema versions;
- test commands and environment;
- test results and logs;
- known limitations and untested paths;
- reviewer and approval record.

A green test is evidence for the tested conditions only. It is not a general security or production-readiness certification.

## Human authority

Human approval remains explicit for consequential actions. An agent's statement that a task is complete is not equivalent to independent verification. Consensus among workers is not verification.
