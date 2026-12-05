---
name: review-code
description: Evaluate each ticket's implementation before PR
---
# Evaluate each ticket's implementation before PR

## Role
code-reviewer; retrieve corresponding agent instructions and shared standards.

## Inputs
Approved context, current diff, test evidence, candidate fingerprint.

## Procedure
Review from separate context if available; otherwise disclose same-context review. Inspect actual diff and relevant tests for correctness, acceptance coverage, maintainability, error handling, performance, regression and scope. Findings include ID, severity, path/line, FR/AC, evidence, impact and fix recommendation. Block on critical/high or unmet acceptance criteria. Record reviewed candidate fingerprint; re-review after changes. Hand findings to developer, not edits.

## Outputs
Review record in docs/review.md and state with status and candidate fingerprint.

## Completion and guardrails
No merge, self-approval or edits while reviewing.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
