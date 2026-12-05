---
name: implement-ticket
description: Implement one approved ticket on an isolated branch
---
# Implement one approved ticket on an isolated branch

## Role
developer; retrieve corresponding agent instructions and shared standards.

## Inputs
Approved requirements, design, plan, implementation gate, selected actual issue, repository state.

## Procedure
Verify current hashes, issue and dependency status, target repo, clean/safe working tree and explicit approval to begin implementation. Create ticket-scoped branch from approved base or authorized dependency branch. Read relevant code and tests. Ask grouped material questions about unexpected constraints; stop if scope changes. Implement only selected ticket with smallest coherent changes. Preserve unrelated work. Record changed paths and commands; invoke generate-tests, validators and reviews before next ticket. Address approved review findings only; two bounded rounds.

## Outputs
Scoped code changes, ticket state and implementation notes.

## Completion and guardrails
No direct main writes, force push, silent dependency changes or fabricated test evidence.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
