# Intent: Release v1.14.0

## What the owner asked (2026-12-02, verbatim)

"Tout est mergé. On va faire une release."

## Why

Every change of batch-11 is on `main` (HEAD `635af780`, the merge of PR #588). The users get none
of it before a release: the last published one is v1.13.0 (2026-11-27). What waits for them:
Excalidraw and draw.io drawn natively in the preview, Mermaid, PlantUML and chart files drawn like any
diagram, charts and diagrams in the theme's colours, and three fixes (the reader's scroll after a
layout change, PlantUML `!include` from a diagram's own file, a code block caption shown once).

## Outcome

Version 1.14.0 published by the project's own release procedure: a version pull request on `main`
with the release notes and the announcement thread, made only after a green heavy run of `main`
HEAD; once merged, the tag, the GitHub release, the VS Code Marketplace and Open VSX serving 1.14.0,
and the release report. The announcement thread stays a draft the owner posts.
