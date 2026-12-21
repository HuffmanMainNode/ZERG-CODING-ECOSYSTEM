# Worker Kit Architecture

## Purpose
Represent reusable worker roles and skills as portable, versioned manifests that can be mapped to different model providers and runtimes.

## Manifest structure
Identity and version; purpose; role; compatible ZCS versions; required context; inputs; outputs; allowed tools; permission profile; prohibited actions; dependencies; resource profile; failure states; escalation; verification; provenance.

## Resolution flow
Discover skill -> validate schema and version -> resolve dependencies -> bind to task contract -> compare requested capabilities with runtime capabilities -> apply external permissions -> execute -> capture output and evidence -> record skill/version used.

## Skill composition
Skills may be composed only when responsibilities, permission sets, and output contracts are compatible. The orchestrator must not silently union permissions. The least-privilege intersection is preferred; broader authority requires explicit approval.

## Reviewer independence
A reviewer should receive the relevant contract, artifact, test evidence, and acceptance criteria without inheriting implementation write access by default. Findings should cite exact evidence and preserve disagreement.

## Learning and revision
Corrections may inform a new skill version. Do not silently mutate the skill definition used by an active task. Preserve old versions and provenance.

## Status
Taxonomy and schema foundation. A manifest does not execute itself or enforce permissions.