# AGENTS.md — alpaca-interface

This project follows **Alpaca Interface 0.1.0** (python profile). The owner's current request and any nearest directory-specific instructions take precedence.

## Start here

1. Read this file, [style-guide.md](style-guide.md), [REVIEW.md](REVIEW.md), [feature-map.MD](feature-map.MD), and only the relevant parts of [docs/agent-workflow.md](docs/agent-workflow.md).
2. Inspect the current worktree, branch, affected feature and test commands. Respect unrelated edits, existing stack and dependencies. Fill missing project details from inspected source rather than guessing.
3. Implement the smallest complete change. Update the feature map and tests when behavior, contracts, paths, or validation changes.

## Deliver safely

- Keep visual, motion, camera and major UX changes on a focused branch/PR. Share a standalone interactive preview (or suitable rendered evidence) of the exact candidate. Wait for explicit approval before merging visual changes; newer owner direction wins.
- Check the review gates before any merge. Never merge a failing, unreviewed, conflicting, or stale candidate. Never direct-write to main unless the owner explicitly requests that for this change. Only merge or push when authorized.
- Do not deploy to live production without explicit authorization. No secrets, personal data, credentials, unrequested network calls, vendor substitutions or dependency upgrades.
- Validate the actual user entry point, not only an isolated function. State exactly which tests passed and what was not verified. Report meaningful blockers, not speculative ones.

## Profile checks

Use the existing environment and package manager. Run the repository's declared unit/integration checks (pytest/unittest), lint/type checks if configured, and exercised CLI/API entry points.

Use the existing project's actual commands. Do not invent or install a validation stack without a reason.
