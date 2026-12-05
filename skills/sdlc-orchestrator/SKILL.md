---
name: sdlc-orchestrator
description: Start, resume and coordinate a governed SDLC or standalone workflow
---
# Start, resume and coordinate a governed SDLC or standalone workflow

## Role
orchestrator; retrieve corresponding agent instructions and shared standards.

## Inputs
Load the current loop, policy, relevant roles, upstream docs and state; verify repository identity and toolkit revision.

## Procedure
Initialize only when no state exists. Ask for task scope, repository, available GitHub route, base branch and test environment when missing. Create docs/decisions.md and .sdlc/state.json from templates; never overwrite existing workflow. Route feature work to requirements; approved issue to development only after verifying prerequisites; bug to QA triage; retest to QA; release to release. Load loop steps in order, get each skill and role, optionally delegate or change model at persisted boundaries. Before every transition run required validators, capture actual outcome, record explicit approvals. Persist next step and blockers after each step; on resume reconcile actual GitHub refs and artifact hashes. On failed required check pause, propose bounded rework; after two rounds stop. Scope change: propose impact, obtain approval, invalidate downstream approvals and return to earliest affected phase. Never advance on silence or infer approval. Show the user next action and exact gate.

## Outputs
Updated .sdlc/state.json, decisions, approvals, handoff; report PAUSED/READY/BLOCKED with reasons.

## Completion and guardrails
No autonomous server execution; do not skip gates or run multiple tickets concurrently.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.

## Step execution contract
The ordered list in each loop is not permission to run external writes. Check gate timing: requirements/design structural checks before approval; planning check before approval and issue creation, tickets check after issue creation; implementation check before coding, development check after tests and both reviews and before PR. For QA, skip conditional defect skills only when no applicable report/fix exists; record why. For a failed QA result, pause, create an authorized defect report and repair plan, obtain renewed plan/implementation approval, run development on the defect's ticket, then return to QA retest. Use the latest result per scenario for the candidate, preserve prior evidence in the report. Release may prepare draft notes while not ready but must not advance status to complete/ready for release if checks fail. When a standalone entry has no state, inspect approved artifacts and ask for missing approvals; never invent prior approval. If local validator is unavailable, retrieve its source and review with the user before placing it in .sdlc/tools/check.py; do not run arbitrary remote scripts.