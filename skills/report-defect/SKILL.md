---
name: report-defect
description: Create an approved evidence-based GitHub bug report
---
# Create an approved evidence-based GitHub bug report

## Role
qa-engineer; retrieve corresponding agent instructions and shared standards.

## Inputs
Triaged defect, verified target repo, FR/AC or explicit unmapped reason.

## Procedure
Use defect template; include environment/build, preconditions, steps, expected/actual, reproducibility, impact/severity, evidence provenance, related issue and regression acceptance criteria. For missing/ambiguous requirements route to clarification; never invent link. Search existing issues for duplicate; preview exact content, ask authorization, create only approved issue via gh or GitHub MCP; record actual URL/number. Add defect state and return to development only after fix scope approval.

## Outputs
Defect report and actual GitHub bug reference (or draft if blocked).

## Completion and guardrails
No code fixes, fake reproduction or automatic closure.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.

## Handoff for approved repair
Prepare a small proposed repair ticket linked to the existing bug issue and violated ACs; do not open a second issue for the same defect. Ask for approval to extend the plan with its T-ID, dependencies, tests and scope. Update the plan and state with the actual bug issue URL; reapprove planning and implementation hashes before returning to development. If the requirement itself must change, use the change-control path instead. After review and PR, return to verify-defect-fix with the actual fixed candidate. Keep the original QA evidence and history.