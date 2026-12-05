---
name: plan-qa
description: Derive independent functional and risk-based scenarios
---
# Derive independent functional and risk-based scenarios

## Role
qa-engineer; retrieve corresponding agent instructions and shared standards.

## Inputs
Approved requirements/ACs, design and candidate/environment.

## Procedure
Ask about target environment, build/commit, browser/device/API, role, data, access and allowed test scope. Generate TC-NNN scenarios linked to ACs with preconditions, steps, expected outcome, test data and risk. Include unhappy paths, state transitions and boundary conditions. Distinguish manual vs automated; do not infer results. Write docs/qa-report.md plan.

## Outputs
QA plan and environment context.

## Completion and guardrails
No code fixes or production testing without explicit authorization.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
