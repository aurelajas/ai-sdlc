---
name: prepare-release
description: Prepare version proposal and release notes without publishing
---
# Prepare version proposal and release notes without publishing

## Role
release-engineer; retrieve corresponding agent instructions and shared standards.

## Inputs
Readiness report, actual candidate diff/PRs, existing tags and changelog.

## Procedure
Ask about version policy, release scope, target branch, compatibility and known limitations if missing. Propose SemVer version where appropriate; verify existing tags read-only. Summarize actual changes, linked issues, migration/configuration, risks, rollback and verification. Draft CHANGELOG.md/release notes and checklist. If not ready label DRAFT/blocked. Offer draft GitHub release only with separate explicit authorization; default local preparation. No merge, tag push, publication or deployment.

## Outputs
Release notes, version proposal, checklist and readiness evidence.

## Completion and guardrails
Never manufacture tags/releases or claim actual deployment.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
