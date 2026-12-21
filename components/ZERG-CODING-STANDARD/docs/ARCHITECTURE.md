# ZCS Architecture and Conformance Model

## Specification layers
1. Vocabulary and role definitions.
2. Normative lifecycle and control domains.
3. Required task, worker, and evidence properties.
4. Maturity levels and conformance evidence.
5. Threat model and operational considerations.

## Requirement model
Each normative requirement should have a stable identifier, strength (MUST/SHOULD/MAY), rationale, applicability, test method, and evidence expectation. Avoid requirements that cannot be evaluated or that rely solely on model self-report.

## Conformance model
An implementation declares its ZCS draft/version and supported capabilities. Conformance is evaluated through behavioral tests and evidence, not README claims. Report partial conformance and unsupported requirements explicitly.

## Test families
Contract validation; authority and revocation; isolation; scheduling and dependency handling; evidence provenance; cancellation; recovery; resource ceilings; prompt-injection resistance; privacy; independent review; and interoperability.

## Maturity
ZCS-0 through ZCS-4 are descriptive maturity stages, not certificates. Each level requires evidence for all mandatory controls at that level.

## Change control
Normative changes require rationale, affected requirement IDs, compatibility impact, updated examples, tests, and version policy. Preserve superseded language in revision history.

## Status
Draft specification. The conformance outline is a plan until executable test implementations and results are published.