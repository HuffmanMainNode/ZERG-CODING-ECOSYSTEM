# Zerg Feedback Engine

**Human feedback ingestion, playtest interpretation, correction tracking, and regression loops.**  
Role: convert observations into traceable engineering tasks without confusing raw input with inferred diagnosis.

## Purpose

Multi-agent systems need a reliable route from human observation to bounded engineering work. Feedback Engine preserves the original observation and provenance, separates it from interpretation, links it to a project version, and converts actionable findings into task contracts and regression checks.

## Supported input classes

Text reports; consent-based voice transcription; screenshots and annotations; video clips with time ranges; playtest observations; error reports; acceptance/rejection decisions; and structured usability or quality findings.

Actual capture integrations are separate capabilities and must be labeled according to implementation evidence.

## Processing pipeline

1. Ingest with source, timestamp, consent, and project/version reference.
2. Preserve original input or an authorized derivative.
3. Redact secrets and unnecessary personal data.
4. Separate observation, interpretation, hypothesis, and requested outcome.
5. Resolve affected artifact, build, environment, and reproduction steps.
6. Identify ambiguity and request clarification when it changes implementation.
7. Convert accepted findings into candidate task contracts.
8. Link implementation, review, and regression evidence.
9. Record human acceptance or rejection and unresolved disagreement.

## Feedback record model

A record should include feedback_id, source_type, source_ref, captured_at, consent_scope, project_id, build_or_commit, observation, interpretation, confidence, reproduction_steps, affected_components, severity, privacy_classification, linked_task_ids, disposition, and verification_refs.

## Design rules

- Never silently replace the original observation with an agent's interpretation.
- Do not infer intent from ambiguous screenshots or recordings.
- Preserve timecodes for video evidence.
- Keep rejected and superseded interpretations traceable.
- Link every accepted finding to a test or explicit reason why it cannot be automated.
- Avoid collecting more audio, video, or personal data than necessary.

## Privacy and security

Voice, screen recordings, screenshots, and logs may contain personal data, credentials, private messages, or location information. Capture must be consent-based, minimized, redacted, access-controlled, and governed by a documented retention policy. Do not send raw media to external providers without explicit authorization and disclosure.

## Current status

Workflow and data model proposal. No live recording, transcription, vision analysis, or automatic task creation capability is claimed.
## Machine-readable feedback assets

- [Feedback record schema](schemas/feedback-record.schema.json).
- [Synthetic feedback example](examples/feedback-record.example.json).
- [Architecture](docs/ARCHITECTURE.md), [repository descriptor](zerg-repository.json), [agent contract](AGENTS.md), and [LLM index](llms.txt).
