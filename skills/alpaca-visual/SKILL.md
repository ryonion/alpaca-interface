---
name: alpaca-visual
description: Verify visible UI, animation, games, 3D scenes, and interaction changes in Alpaca projects using actual rendered evidence and a standalone review candidate. Use for material visual changes, not ordinary nonvisual refactors.
---

Read style-guide.md and REVIEW.md, then use the established project preview/build flow. Compare against the user's approved visual reference and actual requested interactions. Check representative viewport/device sizes, readable controls, interactions and state transitions, clipping/occlusion, console errors and accessibility as relevant. For 3D/avatar work inspect the real geometry and motion from useful angles, consistent scale and attachments; distinguish actual rendering from mocked deterministic tests. Deliver a standalone interactive preview if requested or useful, tied to the exact candidate commit. If visual approval is pending, leave the PR open. Record only concrete issues and verified limitations.
