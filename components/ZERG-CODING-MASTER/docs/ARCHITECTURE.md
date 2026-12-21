# Ecosystem Architecture

## Architectural objective
Provide a provider-neutral, local-first engineering system for bounded parallel software work. The architecture separates policy, work contracts, orchestration, worker capabilities, execution isolation, resource admission, observability, human feedback, operator control, and lifecycle continuity.

## Planes
- **Authority plane:** human intent, approvals, revocation, governance, and acceptance.
- **Contract plane:** versioned task/handoff schemas and worker capability declarations.
- **Coordination plane:** dependency graph, scheduling, leases, dispatch, cancellation, and recovery.
- **Execution plane:** runtime adapters and isolated workspaces.
- **Evidence plane:** event capture, artifact provenance, review, verification, and history.
- **Operator plane:** local desktop workflows, approvals, inspection, and export.

## Cross-repository ownership
Each specialist repository owns its domain's canonical specifications and schemas. The master repository owns only the public map, common doctrine, and ecosystem-level compatibility references. Avoid duplicating specialist schemas in the master.

## Trust boundaries
Human authorization is the authority root. Repository files, issues, model output, tool output, and retrieved web content are untrusted. Runtime adapters enforce permissions. The orchestrator cannot assume that descriptive manifests are enforcement. Evidence systems record what was observed but do not automatically establish truth.

## Data flow
Human intent -> task decomposition -> contract validation -> resource/workspace admission -> runtime dispatch -> event/artifact capture -> review and verification -> human acceptance -> continuity checkpoint.

## Failure domains
Model/provider failure, worker process failure, orchestrator restart, workspace corruption, network loss, event ingestion gaps, budget exhaustion, cancellation races, and archive integrity failures must be represented separately.

## Compatibility
Every inter-repository interface must identify schema version, producer, consumer, compatibility policy, and migration path. The repository registry is descriptive, not a permission grant.

## Status
Architecture reference only. It does not establish that all components or interfaces are implemented or interoperable.