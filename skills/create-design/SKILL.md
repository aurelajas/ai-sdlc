---
name: create-design
description: Design a solution and document technical decisions
---
# Design a solution and document technical decisions

## Role
architect; retrieve corresponding agent instructions and shared standards.

## Inputs
Approved requirements and hashes; codebase, constraints and environment.

## Procedure
Inspect existing architecture; ask about stack, persistence, deployment assumptions, integrations and security when consequential. Propose smallest viable architecture with alternatives/trade-offs; map components and interfaces to FR/AC IDs. Specify API inputs/outputs/errors/auth, data model and invariants, migrations, failure/concurrency behavior, threat mitigations, ADRs and useful Mermaid diagrams. Capture configuration and test strategy. Write docs/design.md DRAFT and decisions.

## Outputs
Design document with ADRs and requirement coverage.

## Completion and guardrails
No unapproved scope expansion or implementation.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
