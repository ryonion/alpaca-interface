# Alpaca Interface 🦙

**A small, safe bootstrap for agent-friendly projects.** Install the shared
documentation, review gates, feature map, project-local skills and optional
GitHub workflow once; customize the rules for each project as it evolves.

Python 3.10+ is the only runtime requirement. No package installation, network
access, secrets, auto-commits, or deployment is needed by the initializer.

## Quick start

Clone this repository once. Then invoke it from anywhere:

```sh
git clone https://github.com/ryonion/alpaca-interface.git
python alpaca-interface/init.py /path/to/my-project --dry-run
python alpaca-interface/init.py /path/to/my-project
```

For PowerShell on Windows, substitute `py -3 .\alpaca-interface\init.py C:\projects\my-project`.
If Python is named `python3`, use that instead.

Run `python alpaca-interface/init.py --help` for options.

## Examples

```sh
python alpaca-interface/init.py ./new-game --profile game
python alpaca-interface/init.py ./website --profile web --github-workflow
python alpaca-interface/init.py ./pwa --profile pwa
python alpaca-interface/init.py ./tools --profile python --no-skills
python alpaca-interface/init.py ./repo --check
```

The default `auto` profile conservatively detects monorepo, game/3D,
PWA, web, TypeScript/Node, Python, or general projects. Explicit profile
selection overrides detection. A generic project gets all the important common
rules; no stack-specific dependencies are installed. Profiles change only the
review prompts, never the project's code.

## What's generated

| Location | Purpose |
|---|---|
| `AGENTS.md` | Shared agent operating rules; reads guide, map and QA gates |
| `style-guide.md` | UI, architecture, style, and project-specific invariants |
| `REVIEW.md` | Reproducible tests, review, preview, and merge requirements |
| `feature-map.MD` | Quick lookup for features, files, contracts, and tests |
| `docs/agent-workflow.md` | Orient → build → verify → handoff |
| `.github/pull_request_template.md` | Focused PR context and evidence |
| `.agents/skills/*/SKILL.md` | Project-local coding/review skills, and visual review for applicable profiles |
| `.alpaca/config.json` | Recorded profile, project, version and options |
| `.github/workflows/alpaca-docs.yml` | **Only if opted in:** docs presence check; no deploy or package install |

## Safety and customization

- **Non-destructive by design.** Existing files, case-insensitive filename
  collisions, and symlink paths are preserved. Missing files are created
  exclusively, never overwritten. No edits to package.json or existing CI.
- **Idempotent.** A repeat run reports CURRENT for identical files and PRESERVE
  for owner-edited files. New missing paths are added only.
- **Read-only first:** use `--dry-run` to review the plan without creating
  even a target directory. `--check` returns a nonzero exit status for
  missing/blocked paths and doesn't require docs to match the templates.
- **Customize in place.** Read your actual code and fill feature-map rows with
  real entry points, invariants, commands and interfaces. Add approved design
  references and recurring failure checks. The templates intentionally do not
  invent source files, tests, visual decisions, or deployment rights.
- **Profile changes/upgrades:** run an explicit profile with dry-run, review
  preserved files and manually merge improvements into existing docs. The
  recorded configuration is not overwritten; edit it yourself if you intend
  to change defaults. An initializer upgrade never silently replaces your
  custom guidance.
- Optional skills live only under the target repository's `.agents/skills/`;
  agents without that discovery convention may read them directly.
- Visual PRs remain unmerged until the owner approves the exact standalone
  preview; routine nonvisual merges require standing authorization. Production
  deployment is separately authorized. A docs gate is not proof tests passed.

## Maintain this suite

Templates are in `templates/`, distributable skills in `skills/`, and
profile/installation logic in `init.py`. Change templates and add narrowly
scoped skills here, test in temporary sample projects, then review the diff.
This suite's generated files are customizable project documents, not
instructions that override the owner.

```sh
python -m unittest discover -s tests -v
```

Version: **0.1.0**.
