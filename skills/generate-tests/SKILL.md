---
name: generate-tests
description: Create acceptance-linked tests and execute actual checks
---
# Create acceptance-linked tests and execute actual checks

## Role
developer; retrieve corresponding agent instructions and shared standards.

## Inputs
Current ticket, FR/AC links, code, test framework.

## Procedure
Inspect conventions. Add positive, negative, boundary, authorization and regression tests appropriate to risk; map tests to AC IDs. Use deterministic inputs and isolated data. Before capturing the test candidate, ensure the project .gitignore covers known generated, non-source artifacts (such as Python bytecode/cache directories and the specific disposable test database), or write them outside the repository. Never ignore source, migrations, fixtures or configuration to make evidence pass. If a run changes the candidate, inspect the changed paths, correct test isolation, and rerun; do not reuse that run as passing evidence. Ask about missing test command/environment; agree on safe local command. Run .sdlc/tools/check.py run-tests with explicit argv; record exit status and candidate fingerprint. Report failed/skipped tests truthfully; never weaken tests to pass.

## Outputs
Test code, actual execution evidence in state, acceptance-to-test mapping.

## Completion and guardrails
Do not claim pass for tests not executed; no production tests or secrets.
Apply workflow standards; record material questions and actual evidence; persist state and stop at blockers or required approval.
