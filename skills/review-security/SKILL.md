---
name: review-security
description: Review security and configuration per ticket
---
# Review security and configuration per ticket

## Role
security-reviewer; retrieve corresponding agent instructions and shared standards.

## Inputs
Design threat considerations, current diff, config and test results.

## Procedure
Assess authentication/authorization, untrusted inputs, injection, data exposure, dependency risks, secrets, unsafe defaults, concurrency and abuse cases. Use safe local checks when authorized. Distinguish tool-confirmed findings from AI assessment; record coverage/limitations. Report evidence, severity, impact and remediation. Critical/high unresolved findings block. Re-review changed candidate.

## Outputs
Security findings and status tied to candidate fingerprint in review record/state.

## Completion and guardrails
No unauthorized scanning, exploitation, secrets in artifacts or code edits.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
