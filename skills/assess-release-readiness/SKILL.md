---
name: assess-release-readiness
description: Assess evidence for a specific release candidate
---
# Assess evidence for a specific release candidate

## Role
release-engineer; retrieve corresponding agent instructions and shared standards.

## Inputs
Approved requirements, tickets, tests, reviews, QA, actual PRs and target revision.

## Procedure
Confirm candidate commit/build and target environment; ask about deployment config, versioning, migration/rollback, monitoring and known risks. Check all ACs traced to passing tests and QA, no unresolved blocking defects, passing current reviews/tests and actual PR status. Distinguish open PR from merged release candidate. Run release validator; classify NOT_READY, READY_FOR_REVIEW or READY_FOR_RELEASE only when evidence supports it. Record gaps explicitly.

## Outputs
docs/release-readiness.md with candidate, evidence, blockers and status.

## Completion and guardrails
No release publication or deployment; do not label an unmerged candidate production-ready.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
