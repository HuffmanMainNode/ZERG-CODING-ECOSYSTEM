# Schema Versioning and Compatibility

**Applies to:** all machine-readable Zerg Coding contracts, descriptors, events, and examples.

## Current baseline

New domain schemas use JSON Schema Draft 2020-12 and carry a `schema_version` value. The initial draft value for new domain schemas is `0.1.0`. The repository registry and repository descriptors use their own stable metadata schema version `1.0.0`.

The version identifies the structure and semantics of the data contract. It is not the version of a model, runtime, repository, or application.

## Change policy

Use semantic versioning for schema evolution:

- **MAJOR:** incompatible required-field, type, enum, meaning, or validation changes.
- **MINOR:** backward-compatible optional fields or additive enumerations only when consumers can safely ignore unknown values.
- **PATCH:** editorial metadata or clarifications that do not change validation or meaning.

Do not silently change the meaning of an existing field while retaining its version.

## Immutability and provenance

Once a schema version is released, its bytes should be immutable. Preserve the exact schema artifact and record its content digest, repository commit, and release/tag reference. A consumer should pin a schema version and, for high-assurance workflows, a digest.

During the pre-release draft phase, maintainers may revise the draft version, but must not claim compatibility until migration and fixture checks have been performed.

## Producer and consumer rules

1. Producers declare the schema version they emit.
2. Consumers declare supported versions.
3. Unknown major versions are rejected or quarantined.
4. Unknown optional fields may be ignored only when the schema contract permits it.
5. Unknown enum values must not be silently coerced into success.
6. Migrations are explicit, deterministic, and preserve original records.
7. Event records retain the schema version used at capture time.

## Validation expectations

A release candidate must include:
- schema syntax validation against Draft 2020-12;
- positive and negative fixtures;
- backward/forward compatibility assessment;
- migration examples for breaking changes;
- producer/consumer compatibility tests;
- documented unsupported fields and semantics.

A JSON parse is not schema validation. A schema validation pass is not runtime enforcement. Compatibility claims require tests against actual producers and consumers.

## Existing draft field-name exceptions

The first Task Contract schema uses `contract_version`, the Handoff schema uses `handoff_version`, and the Worker Kit skill manifest uses `version`. These are existing draft conventions and are recorded as such in the schema catalog. Do not silently rename them. A future unification onto `schema_version` requires a versioned breaking change and explicit migration guidance.
