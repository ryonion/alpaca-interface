---
name: alpaca-review
description: Review an Alpaca project change or PR for concrete regressions and merge readiness, including exact commit, focused test evidence and preserved contracts. Use when a user requests review or a change needs meaningful QA.
---

Read REVIEW.md and relevant project rules. Examine the actual diff against the current base; trace changed behavior to entry points and consumers. Identify concrete regressions with evidence, prioritized by user impact, not generic style preferences. Reproduce locally using existing commands, check any required visual preview approval, and state unverified paths. A mock renderer or isolated unit test cannot establish live integration. If the candidate changed after visual approval or required checks fail, keep the PR unmerged. Report exact candidate and actionable findings.
