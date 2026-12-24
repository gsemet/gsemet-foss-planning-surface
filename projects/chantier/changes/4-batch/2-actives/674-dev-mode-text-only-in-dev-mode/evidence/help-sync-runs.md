# Real runs of `help sync` (Evidence 5)

Worktree of CR-674, uncommitted on top of its base, Windows, 2026-12-24. `<worktree>`, `<surface>` and `<throwaway>` stand for local paths; `<throwaway>` is a fresh `git init` folder, removed after the run.

| Mode | Command | Output | Bytes as written (CRLF) | Bytes with LF |
|---|---|---|---|---|
| dev | `uv run --no-sync --project "<worktree>" chantier --project "<surface>/projects/chantier" help sync` | `help-sync-dev.txt` | 7,259 | 7,228 |
| plugin | in `<throwaway>`: `uvx --from "<worktree>" chantier --skill "<worktree>/skills/chantier" help sync` | `help-sync-plugin.txt` | 3,298 | 3,284 |

Both exit 0. The plugin output is 3,961 bytes smaller (3,944 with LF).
