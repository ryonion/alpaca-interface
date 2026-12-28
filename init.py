#!/usr/bin/env python3
"""Initialize project-local Alpaca Interface docs and skills (stdlib only)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from dataclasses import dataclass

VERSION = "0.1.0"
ROOT = Path(__file__).resolve().parent
PROFILES = ("general", "web", "pwa", "game", "typescript", "python", "monorepo")
DOCS = {
    "AGENTS.md": "AGENTS.md",
    "style-guide.md": "style-guide.md",
    "REVIEW.md": "REVIEW.md",
    "feature-map.MD": "feature-map.MD",
    "docs/agent-workflow.md": "agent-workflow.md",
    ".github/pull_request_template.md": "pull_request_template.md",
}
PROFILE_HINTS = {
    "general": "Use the project's existing build, lint, test, and release tools. If none exist, document a minimal reproducible check rather than pretending a suite exists.",
    "web": "Exercise the actual critical user flow, inspect rendered desktop/mobile layouts, keyboard/focus, error/loading/empty states, safe API boundaries, and console/network errors. Confirm the exact frontend build and preview.",
    "pwa": "Apply web checks plus manifest/icon/installability, standalone phone layout, service worker update/offline behavior, cache invalidation, and persistence across devices where applicable.",
    "game": "Exercise the game loop, input on keyboard/touch, pause/start/restart, collision/state transitions, rendering performance, and assets. Inspect actual screenshots or clips; distinguish a mocked renderer from a real one. Check audio only when present or requested.",
    "typescript": "Run the repository's declared test, lint, typecheck, and build scripts when available. Preserve package-manager/lockfile conventions; verify changed API contracts, error handling, and generated types.",
    "python": "Use the existing environment and package manager. Run the repository's declared unit/integration checks (pytest/unittest), lint/type checks if configured, and exercised CLI/API entry points.",
    "monorepo": "Follow root and nearest package-level instructions. Identify the affected workspaces, dependencies, and root/package checks. Avoid unrelated package churn; validate shared contracts and affected consumers.",
}
WEB_PROFILES = {"web", "pwa", "game"}

@dataclass(frozen=True)
class Item:
    relative: Path
    content: str
    status: str
    reason: str = ""

def read_package(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError, UnicodeError):
        return {}

def exists_any(root: Path, patterns: tuple[str, ...]) -> bool:
    return any(next(root.glob(pattern), None) is not None for pattern in patterns)

def detect_profile(root: Path) -> str:
    pkg = read_package(root / "package.json")
    deps = set()
    for name in ("dependencies", "devDependencies", "peerDependencies"):
        value = pkg.get(name, {})
        if isinstance(value, dict):
            deps.update(value)
    if pkg.get("workspaces") or exists_any(root, ("pnpm-workspace.yaml", "nx.json", "lerna.json", "turbo.json")):
        return "monorepo"
    if deps & {"phaser", "pixi.js", "three", "playcanvas", "babylonjs", "@babylonjs/core", "@react-three/fiber", "godot"} or exists_any(root, ("project.godot", "Assets/Scenes", "*.unity")):
        return "game"
    if deps & {"vite-plugin-pwa", "@vite-pwa/nuxt", "next-pwa", "workbox-webpack-plugin"} or exists_any(root, ("manifest.webmanifest", "public/manifest.webmanifest", "public/manifest.json", "static/manifest.webmanifest", "src/service-worker.*", "public/sw.js")):
        return "pwa"
    if deps & {"react", "next", "vue", "nuxt", "svelte", "@sveltejs/kit", "vite", "astro", "@angular/core", "solid-js"} or exists_any(root, ("index.html", "public/index.html", "vite.config.*", "next.config.*")):
        return "web"
    if pkg or exists_any(root, ("tsconfig.json", "tsconfig.*.json", "src/*.ts", "*.ts", "package.json")):
        return "typescript"
    if exists_any(root, ("pyproject.toml", "requirements*.txt", "setup.py", "setup.cfg", "*.py", "src/*/__init__.py")):
        return "python"
    return "general"

def safe_path(root: Path, rel: Path) -> tuple[Path, str]:
    # Do not follow project-local symlinks or overwrite differently-cased docs.
    cur = root
    for part in rel.parts:
        if part in {"", ".", ".."}:
            return root / rel, "invalid relative path"
        if cur.is_symlink():
            return root / rel, "symlink component"
        if cur.exists() and not cur.is_dir():
            return root / rel, "non-directory parent"
        if cur.is_dir():
            collisions = [p for p in cur.iterdir() if p.name.casefold() == part.casefold() and p.name != part]
            if collisions:
                return root / rel, f"existing differently-cased path: {collisions[0].name}"
        cur = cur / part
        if cur.is_symlink():
            return cur, "symlink component"
    return cur, ""

def config_for(root: Path, args: argparse.Namespace) -> dict:
    config_file, reason = safe_path(root, Path(".alpaca/config.json"))
    old = read_package(config_file) if not reason else {}
    name = args.name or old.get("project") or root.name or "project"
    if not isinstance(name, str) or not name.strip() or "\n" in name or "\r" in name or len(name) > 120:
        raise ValueError("project name must be one non-empty line, at most 120 characters")
    profile = args.profile
    if profile == "auto":
        profile = old.get("profile")
        if profile not in PROFILES:
            profile = detect_profile(root)
    if args.skills is None:
        use_skills = old.get("skills") if isinstance(old.get("skills"), bool) else True
    else:
        use_skills = args.skills
    return {
        "schema_version": 1,
        "alpaca_version": VERSION,
        "project": name,
        "profile": profile,
        "skills": use_skills,
        "github_docs_workflow": bool(args.github_workflow or old.get("github_docs_workflow") is True),
    }

def render(path: Path, config: dict) -> str:
    value = path.read_text(encoding="utf-8")
    replacements = {
        "{{PROJECT}}": config["project"],
        "{{PROFILE}}": config["profile"],
        "{{PROFILE_CHECKS}}": PROFILE_HINTS[config["profile"]],
        "{{VERSION}}": VERSION,
    }
    for key, replacement in replacements.items():
        value = value.replace(key, replacement)
    return value.rstrip() + "\n"

def plan(root: Path, config: dict) -> list[Item]:
    files = {dest: render(ROOT / "templates" / source, config) for dest, source in DOCS.items()}
    files[".alpaca/config.json"] = json.dumps(config, indent=2, ensure_ascii=False) + "\n"
    if config["skills"]:
        names = ["alpaca-deliver", "alpaca-review"]
        if config["profile"] in WEB_PROFILES or config["profile"] in {"monorepo", "typescript", "general"}:
            names.append("alpaca-visual")
        for name in names:
            files[f".agents/skills/{name}/SKILL.md"] = render(ROOT / "skills" / name / "SKILL.md", config)
    if config["github_docs_workflow"]:
        files[".github/workflows/alpaca-docs.yml"] = render(ROOT / "templates" / "alpaca-docs.yml", config)

    result = []
    for dest, content in files.items():
        rel = Path(dest)
        path, reason = safe_path(root, rel)
        if reason:
            result.append(Item(rel, content, "PRESERVE", reason))
        elif path.exists():
            if not path.is_file():
                result.append(Item(rel, content, "PRESERVE", "existing non-file path"))
            else:
                try:
                    same = path.read_bytes() == content.encode("utf-8")
                except OSError:
                    same = False
                result.append(Item(rel, content, "CURRENT" if same else "PRESERVE", "already exists and differs" if not same else ""))
        else:
            result.append(Item(rel, content, "CREATE"))
    return result

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=".", help="existing or new project directory")
    parser.add_argument("--name", help="project display name (default: folder name)")
    parser.add_argument("--profile", choices=("auto", *PROFILES), default="auto")
    parser.add_argument("--dry-run", action="store_true", help="show planned files, write nothing")
    parser.add_argument("--check", action="store_true", help="read-only; exit 1 if any expected path is missing or blocked")
    skills = parser.add_mutually_exclusive_group()
    skills.add_argument("--skills", dest="skills", action="store_true", default=None, help="install repo-local skills (default)")
    skills.add_argument("--no-skills", dest="skills", action="store_false", help="install docs only")
    parser.add_argument("--github-workflow", action="store_true", help="opt in to a docs-only GitHub Actions PR check")
    parser.add_argument("--version", action="version", version=f"Alpaca Interface {VERSION}")
    args = parser.parse_args()
    submitted = Path(args.path).expanduser()
    if submitted.is_symlink():
        parser.error("project root must not be a symlink")
    root = submitted.resolve()
    if root.exists() and not root.is_dir():
        parser.error("project path must be a directory")
    try:
        config = config_for(root, args)
        items = plan(root, config)
        print(f"Alpaca Interface {VERSION} · {config['project']} · {config['profile']}")
        if args.dry_run or args.check:
            print("Read-only; no files will be written.")
        for i in items:
            print(f"  {i.status:8} {i.relative.as_posix()}" + (f" ({i.reason})" if i.reason else ""))
        if args.check:
            bad = any(i.status == "CREATE" or (i.status == "PRESERVE" and i.reason != "already exists and differs") for i in items)
            return int(bad)
        if args.dry_run:
            return 0
        created = 0
        for i in items:
            if i.status != "CREATE":
                continue
            path, reason = safe_path(root, i.relative)
            if reason:
                print(f"  SKIP     {i.relative.as_posix()} ({reason})")
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            try:
                # Exclusive mode means even a newly-created file can't be overwritten.
                with path.open("xb") as stream:
                    stream.write(i.content.encode("utf-8"))
                created += 1
            except FileExistsError:
                print(f"  SKIP     {i.relative.as_posix()} (created since planning)")
        print(f"Created {created} file(s); existing project files were not changed.")
        print("Next: review the generated docs, fill project-specific checks/feature map, and inspect git diff.")
        return 0
    except (OSError, ValueError) as exc:
        print(f"alpaca: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
