---
name: review-design
description: Evaluate design against approved requirements and risk
---
# Evaluate design against approved requirements and risk

## Role
architect; retrieve corresponding agent instructions and shared standards.

## Inputs
Approved requirements, draft design, decisions.

## Procedure
Review as a distinct perspective; check coverage, interfaces, data consistency, concurrency, error handling, security, operational constraints, maintainability and feasibility. Reference FR/AC and ADR IDs; identify blockers and alternatives. Ask unresolved material questions; return to design for fixes. Run design validator; request explicit approval of exact design and record.

## Outputs
Design review findings and design approval.

## Completion and guardrails
No coding or silent design changes during review.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
