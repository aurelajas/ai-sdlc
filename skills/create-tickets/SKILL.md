---
name: create-tickets
description: Create approved GitHub issues idempotently
---
# Create approved GitHub issues idempotently

## Role
technical-lead; retrieve corresponding agent instructions and shared standards.

## Inputs
Approved plan revision, actual target repo and authenticated gh or GitHub MCP.

## Procedure
Verify git remote and permissions; show planned writes and obtain explicit authorization. Search existing open/closed issues for stable T-ID marker before creating. Create only missing approved issues with issue template; record actual number/URL and dependencies. If a call is ambiguous, reconcile before retrying. Update state and plan with links without changing approved scope; use state for issue mappings to avoid modifying approved plan. If unavailable, save drafts and block implementation until user resolves.

## Outputs
Actual GitHub issue references or blocked drafts.

## Completion and guardrails
No duplicate or cross-repo writes; no fabricated issue numbers; no issue closure.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
