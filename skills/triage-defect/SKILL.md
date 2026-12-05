---
name: triage-defect
description: Ask environment and reproduction questions; classify a report
---
# Ask environment and reproduction questions; classify a report

## Role
qa-engineer; retrieve corresponding agent instructions and shared standards.

## Inputs
User observation and relevant approved requirements; existing issues if accessible.

## Procedure
Ask grouped missing details: environment, version/build/commit, device/browser or API endpoint, user role, test data/preconditions, reproduction steps, expected vs actual, frequency, impact, logs/screenshots (redacted). Do not ask already-known details. Find exact FR/AC and related issue; cite requirement text. Classify bug (contradicts approved behavior), clarification (undefined behavior), feature request (new scope), environment blocker, or expected behavior. Missing evidence remains OPEN; never invent. Check duplicates; propose severity with rationale and reproducibility confidence.

## Outputs
Defect draft with classification and requirement links, open questions.

## Completion and guardrails
Do not edit code or create issue without authorization.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
