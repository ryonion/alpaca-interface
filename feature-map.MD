# Alpaca Interface feature map

| Feature | Implementation | State & contracts | Verification |
|---|---|---|---|
| CLI initialization | init.py: main, plan, config_for | Writes only missing project-local documents; .alpaca/config.json schema v1 | tests/test_init.py |
| Profile detection | init.py: detect_profile, PROFILE_HINTS | Auto or chosen profile; no project dependencies installed | test_detection_and_cli |
| Preservation & dry run | init.py: safe_path, plan, main | No overwrite, case-collision or symlink traversal; no writes in read-only modes | test_dry_run_and_check_missing, test_repeat_and_preserve, test_never_follow_symlink |
| Repository guidance | templates/ | Core agent/style/review/map/workflow docs plus PR template | test_detection_and_cli |
| Agent skill kit | skills/alpaca-*/SKILL.md | Copied to .agents/skills/ when selected | test_detection_and_cli, test_explicit_profile_optional_workflow_and_no_skills |
| Optional docs CI | templates/alpaca-docs.yml | Only opt in via --github-workflow; read access, no deploy | test_explicit_profile_optional_workflow_and_no_skills |

Validation: `python -m unittest discover -s tests -v`, `python init.py --help`, and initialize a disposable representative project before changing generated guidance. Review the actual candidate before publishing. No live deployment is needed.
