# Style guide — alpaca-interface

## Design intent

- Keep the project's existing identity, interaction patterns, and architecture. Document decisions here only when they will matter again.
- Prefer cohesive, polished details over generic placeholders and excessive controls. Match approved visual references, maintain consistent scale/proportions, and preserve meaningful differences between features.
- Prefer accessible contrast, readable typography, clear focus and feedback, effective mobile layout, and usable touch targets. Controls should not cover or obstruct important content.

## Code and content

- Adopt existing conventions, names, formatting, file structure, architecture, and package manager. Keep changes scoped and reusable; don't duplicate existing components or rewrite unrelated working features.
- Preserve established API/data contracts, permissions, and persistence. Make errors and empty/loading states intentional.
- Use original or authorized assets and existing creative workflow; do not introduce unnecessary dependencies or services.

## Project-specific design decisions

Add actual framework/visual tokens, approved references, constraints, and examples after inspecting this project. This document is guidance, not a substitute for the owner's current request.

Profile: **python**

## Alpaca-specific conventions

The CLI is Python standard library only and must remain usable on Windows,
macOS and Linux. Keep template placeholders simple and explicit; reusable
skills should be short, project-local and focused on genuine decisions.
Preserve manual customizations, case variants, and existing paths. Never
silently alter a target's runtime or CI.
