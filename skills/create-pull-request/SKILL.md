---
name: create-pull-request
description: Open authorized PR for a reviewed ticket
---
# Open authorized PR for a reviewed ticket

## Role
developer; retrieve corresponding agent instructions and shared standards.

## Inputs
Actual issue, branch, candidate, current passing tests and reviews.

## Procedure
Verify no blockers and unchanged candidate using development validator. Inspect diff, base/head and existing PR; summarize scope, FR/AC, test commands/results, review findings, risks, migration and rollback. Ask authorization for commit/push/open PR, showing target and files. Stage only scoped paths, commit, push without force and create or update existing authorized PR. Capture actual URL/number/head SHA; reconcile uncertain writes. Prefer draft if QA pending. Link issue without auto-close when QA unresolved.

## Outputs
Actual PR reference and head SHA in state, PR description.

## Completion and guardrails
No automatic merge, tag, release, closure or fake PR.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
