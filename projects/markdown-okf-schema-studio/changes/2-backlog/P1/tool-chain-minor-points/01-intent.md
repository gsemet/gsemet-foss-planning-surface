# Intent

## Why

The security review of 2026-12-25 left three low-severity points in the tool chain and in the
optional PlantUML JAR mode. Each one breaks a promise the project makes: dependencies are pinned, a
release label names the released content, and a diagram never reads outside the workspace.

## What

1. `just update` runs a locked `npm-check-updates`, not the latest one of the registry.
2. The Claude Code and Codex catalogs serve the plugin of a release, not the current `main`.
3. The check made before the PlantUML JAR starts sees the file-reading forms it misses today
   (`!includeurl` with a local path, `<img src=...>`).

## When

In batch-16, before the version commit of 1.19.0 (the owner, 2026-12-27).
