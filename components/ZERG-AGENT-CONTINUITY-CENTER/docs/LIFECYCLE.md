# Lifecycle, Recovery, and Retirement

## Lifecycle states

- REGISTERED: logical worker identity exists.
- AVAILABLE: eligible for assignment.
- ASSIGNED: task contract issued.
- ACTIVE: execution instance is running.
- BLOCKED: execution cannot proceed without external input.
- CHECKPOINTED: recoverable snapshot recorded.
- INTERRUPTED: execution stopped unexpectedly or lost contact.
- RECOVERY_PENDING: assessment requested.
- RECOVERABLE: assessment passed with no blocking issue.
- RECOVERABLE_WITH_WARNINGS: resumption requires acknowledgement of documented warnings.
- REVIEW_REQUIRED: human or specialist review is required.
- NOT_RECOVERABLE: available state is insufficient or unsafe to resume.
- RETIRED: execution instance formally closed.
- ARCHIVED: required records and artifact references have been preserved.

## Recovery procedure

1. Freeze new dispatch to the affected execution instance.
2. Capture last known runtime and orchestration events.
3. Locate the most recent checkpoint and verify its digest.
4. Confirm artifact availability and workspace state.
5. Compare the original and current task contracts.
6. Identify unfinished tools, processes, network operations, and external side effects.
7. Check runtime/model compatibility and disclose any substitution.
8. Produce a recovery assessment with evidence and uncertainty.
9. Obtain approval where policy requires it.
10. Create a new execution instance with a new identifier.
11. Link predecessor and successor records.
12. Resume only from explicitly approved next actions.
13. Preserve the assessment and outcome.

Never replay a non-idempotent operation solely because its completion status is unknown. Reconcile the external system first.

## Retirement procedure

1. Stop new task assignment.
2. Request graceful shutdown and record whether it was confirmed.
3. Capture final checkpoint if possible.
4. Inventory artifacts, patches, tests, decisions, and open tasks.
5. Record final verification state without upgrading unverified claims.
6. Identify successor workers or reassigned tasks.
7. Apply redaction and retention policy.
8. Write a retirement record and append the retirement event.
9. Preserve archive references and integrity metadata.

## Memorial record

A memorial record is an engineering history entry, not a claim that a software process is a person. It should preserve the execution's contribution, context, failures, corrections, and disposition respectfully and accurately.

## Unknown and missing data

Use explicit values such as UNKNOWN, NOT_CAPTURED, UNAVAILABLE, REDACTED, and NOT_APPLICABLE. Do not infer that an event did not happen merely because the archive lacks a record.
