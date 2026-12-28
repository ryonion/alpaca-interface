# Review gates — alpaca-interface

For every candidate, record the exact commit or worktree revision and what changed. Review only the affected scope; add project-specific checks when a failure is understood.

## Required before merge

- [ ] Correctness: user request fulfilled; edge cases, regressions, and real user entry points tested.
- [ ] Scope: no unrelated edits; existing APIs, data, permissions, state, and user-supplied assets remain intact unless change was authorized.
- [ ] Quality: tests/build/lint/typecheck actually run when applicable using the project's existing tooling. List commands, outcomes and gaps; don't claim mock tests prove live behavior.
- [ ] Visual changes: actual rendering reviewed on representative desktop/mobile viewports or relevant devices; interactive motions, transitions, camera, or game controls reviewed in use.
- [ ] Visual PR: exact preview and candidate commit shared; explicit owner approval recorded before merge. Newer changes need new approval. Do not substitute the assistant's browser for the owner's requested standalone preview.
- [ ] Git: clean focused diff, current base, no conflicts, expected checks pass. Confirm exact approved head hasn't changed; no direct main writes without authorization.
- [ ] Documentation: feature-map and relevant guidance reflect the change. No secrets, private data, irrelevant files, or generated build artifacts committed.
- [ ] Release: no automatic production deployment. Record what actually shipped vs. what is only built/merged.

## Profile-specific review

Use the existing environment and package manager. Run the repository's declared unit/integration checks (pytest/unittest), lint/type checks if configured, and exercised CLI/API entry points.

## Recurrence log

For a real recurring defect, add a short testable invariant here and the location of the regression test. Avoid accumulating generic checklist items.

## Bootstrap-specific regression gates

- [ ] Actual CLI tested in temporary projects representing every supported profile.
- [ ] Dry-run/check do not create a directory or change any file.
- [ ] Re-init is idempotent; preexisting documents remain byte-for-byte intact.
- [ ] Case-insensitive collisions and symlink components never overwrite/follow.
- [ ] Skills and docs-only GitHub Actions gate are optional and strictly scoped.
- [ ] No secrets, shell-remote execution, runtime installs, commits, or deployments.
