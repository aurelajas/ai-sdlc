---
name: verify-defect-fix
description: Independently retest a reported defect and regressions
---
# Independently retest a reported defect and regressions

## Role
qa-engineer; retrieve corresponding agent instructions and shared standards.

## Inputs
Actual defect issue, original reproduction, approved fix candidate, environment.

## Procedure
Ask whether environment/build matches fixed candidate; verify preconditions and repeat original steps plus regression scenarios. Record actual observed/tester-reported outcomes, evidence and FR/AC links. Mark VERIFIED only for successful retest; failed returns to development, blocked stays blocked. Propose closure only after evidence and explicit authorization; do not close automatically.

## Outputs
Retest evidence, defect status and recommendation.

## Completion and guardrails
Never mark fixed solely because code changed or developer said so.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
