# Feedback Engine Architecture

## Purpose
Transform human observations into traceable work while preserving the difference between original input and machine interpretation.

## Pipeline
Capture with consent -> attach provenance and project version -> redact/minimize -> normalize observation -> record interpretation separately -> identify affected artifact -> clarify ambiguity -> create candidate task contract -> implement/review -> link regression evidence -> record disposition.

## Data model
Feedback record, source reference, capture metadata, observation, interpretation, confidence, reproduction steps, affected component, severity, privacy classification, task links, disposition, and verification references.

## Adapters
Text input, voice transcription, image annotation, video/timecode reference, playtest report, runtime error, and human acceptance/rejection. Each adapter declares whether it captures, transforms, stores, or transmits raw media.

## Privacy boundary
Voice and screen media may contain personal data or secrets. Consent, minimization, redaction, access control, retention, and external processing disclosure are required.

## Quality controls
Do not turn an ambiguous observation into a certain diagnosis. Preserve competing interpretations. Accepted feedback should link to acceptance criteria and a regression check or explain why automation is unsuitable.

## Status
Workflow and data model proposal. No live media capture or automated feedback runtime is claimed.