# Agent Instructions: Zerg Coding Ecosystem

## Mission
Maintain this repository as the public unified distribution and integration layer for the Zerg Coding ecosystem.

## Authority and boundaries
- The component repositories listed in `manifest/components.json` are authoritative for their own source.
- `ZERG-CODING-MASTER` remains authoritative for ecosystem governance and the canonical repository registry.
- This repository is not authorized to rewrite, push to, or administer component repositories.
- Never access, clone, enumerate, or publish `ZERG-CODING-PRIVATE-MASTER` or any other private repository.
- Never infer that documentation or a source snapshot proves runtime implementation, security, production readiness, or interoperability.

## Synchronization
- Treat `manifest/components.json` as the public allowlist.
- Clone only exact upstream URLs in the manifest.
- Record the exact commit SHA used for each snapshot.
- If any allowlisted upstream cannot be fetched, stop the synchronization. Do not silently publish a partial refresh.
- Exclude Git metadata from copied snapshots; preserve upstream files and directory structure.
- Do not change the manifest's allowlist, visibility, or exclusions without maintainer approval.
- Do not add credentials, tokens, local environment files, or private data to snapshots.

## Change discipline
- Make minimal, reviewable changes.
- Keep generated component snapshots separate from ecosystem-owned documentation and scripts.
- Do not edit files inside a component snapshot as though the edits were upstream changes. Submit component fixes to the upstream project.
- Do not claim tests, execution, or conformance without recorded evidence.
- Do not assign a license or make legal claims on behalf of maintainers.

## Required verification
- Validate `manifest/components.json` as JSON.
- Confirm all upstream URLs belong to the approved owner and are explicitly allowlisted.
- Confirm the private master is absent from the component list and generated distribution.
- Confirm every published snapshot has an upstream commit SHA in the manifest.
- Report failures and incomplete synchronization plainly.
