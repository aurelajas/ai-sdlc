---
name: execute-qa
description: Record actual observations against requirements
---
# Record actual observations against requirements

## Role
qa-engineer; retrieve corresponding agent instructions and shared standards.

## Inputs
QA plan, authorized environment and build.

## Procedure
Execute permitted tests or collect tester-reported observations. Record exact environment/build, date, data (redacted), steps, expected and actual, source (observed by tool vs tester-reported), evidence, PASS/FAIL/BLOCKED/NOT_RUN. Link TC/AC/FR IDs. Route discrepancies to triage-defect; missing access or environment is blocker. Update state QA evidence for candidate only if verified.

## Outputs
QA report and traceable evidence.

## Completion and guardrails
No invented screenshots, outcomes or application fixes.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
