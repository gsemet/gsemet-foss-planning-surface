---
type: project
title: Markdown OKF-Schema Studio
description: Schema-aware Markdown editor and live preview for OKF bundles, a VS Code extension.
generated: {at: "2026-11-09T13:00:00Z", by: Claude}
repository: {forge: github, host: github.com, path: gsemet/markdown-okf-schema-studio, default_branch: main, url: "https://github.com/gsemet/markdown-okf-schema-studio"}
tracker: {kind: github, repository: gsemet/markdown-okf-schema-studio}
license: MIT
---

# Markdown OKF-Schema Studio

Schema-aware Markdown editor and live preview for OKF bundles: a VS Code extension where you read
a clean rendered page and click any block to edit its source. It renders CommonMark, GitHub
Flavored Markdown, Sphinx MyST, OKF and OKF-Schema.

## Repository

- Remote: [gsemet/markdown-okf-schema-studio](https://github.com/gsemet/markdown-okf-schema-studio)
  (GitHub, public, MIT).
- Default branch: `main`.
- Local checkout and worktrees: see [checkout.yml](checkout.yml).
- Published on the
  [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio).

## Rules for changes

The project's own `AGENTS.md` and `.agents/constitution.md` rule every change (build, tests,
commits, PRs, requirements, releases). Completion gate: run `just check` once before the push, on
the rebased head; a change is complete when `just preflight` passes, or when the pull request CI is
green at the same commit. A release's version pull request keeps its local `just preflight`.

- Archive in the PR: no (the repository gitignores `.agents/changes/`; the CRs live on this surface).

## Issues

Open tickets: [GitHub issues](https://github.com/gsemet/markdown-okf-schema-studio/issues).
