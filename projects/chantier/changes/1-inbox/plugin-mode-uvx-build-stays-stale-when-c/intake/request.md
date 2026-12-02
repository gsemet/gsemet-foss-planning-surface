# Plugin-mode uvx build stays stale when code changes with no version

A project running chantier in plugin mode (`uvx --from <checkout> chantier`) gets a build that uv caches by version. A code change on main with no version bump is not rebuilt: the session, and an eval operator, run the stale build and meet "unknown field" or missing commands.

Measured on uv 0.13.6 (CR-562's work/proofs.md, proofs C and C2): `uvx --refresh`, `--refresh-package` and `--reinstall*` do not rebuild; `uvx --no-cache` rebuilds for that call only; touching the checkout's pyproject.toml mtime rebuilds and caches but makes the checkout's venv outdated for `uv sync --locked --check`.

Wanted: a remedy that makes the plugin-mode build follow the checkout's code (for example a build identifier that changes with the code, or a documented one-step cache clear), without touching repo files and without breaking the dev mode's locked sync. Study first which of these works on uv 0.13.6 and on the current uv; no workaround that hides the staleness.

Seen: eval run 6 (stale uvx build), CR-562 point 2 dropped for it on 2026-12-02.
