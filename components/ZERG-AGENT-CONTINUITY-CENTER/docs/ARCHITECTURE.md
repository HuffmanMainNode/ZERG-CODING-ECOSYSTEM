# Agent Continuity Center Architecture

## Purpose
Preserve authorized worker lifecycle evidence and make interrupted work recoverable without falsifying process continuity.

## Core entities
Logical worker identity; execution instance; task contract; runtime/model configuration; checkpoint; artifact; handoff; continuity event; recovery assessment; retirement record; successor execution instance.

## Services
Identity registry; execution lineage resolver; checkpoint collector; integrity verifier; compatibility assessor; recovery planner; historical archive; retirement registry; retention/privacy policy engine; export interface.

## Lifecycle data flow
Register worker -> bind task -> create execution instance -> capture events/artifacts -> checkpoint -> interrupt/complete -> assess recovery or retirement -> reconstruct as a new execution instance or close -> preserve lineage and disposition.

## Recovery gate
Verify checkpoint digest and completeness; validate schema; compare repository base commit; inspect workspace diff; check runtime/model drift; review unresolved side effects; confirm permissions remain valid; check resource admission; require human approval for side-effecting resume.

## Continuity invariants
A reconstructed session receives a new execution_instance_id. Original events are never rewritten. Missing telemetry is represented as unknown. A matching digest does not prove a checkpoint is safe or truthful. Retirement preserves history and does not imply personhood.

## Storage and privacy
Use append-oriented records, content-addressed artifact references where appropriate, scoped access, encryption at rest where supported, redaction, retention, export, and deletion policy. Never store raw credentials or unnecessary personal data.

## Integration
Task Contracts supply assignments and handoffs; Hive Core coordinates leases and recovery; Observatory supplies events; Safe Workspaces supplies snapshots and patches; Resource Governor supplies admission history.

## Status
Specification and schema foundation. No production archive database, restoration engine, signing service, or automated recovery is claimed.