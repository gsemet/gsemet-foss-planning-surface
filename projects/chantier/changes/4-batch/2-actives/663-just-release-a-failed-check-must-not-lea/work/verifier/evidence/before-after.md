# CR-663: before and after (Windows 11, `just` 1.59.0, PowerShell 5.1)

Before: base `40216bd`. After: pushed head `3def993`. All in throwaway clones (`<tmp>`), HEAD at
version 0.19.0, with a claims table and notes for 0.19.1 written untracked (`../prep.py`).
No screenshot: nothing visible changes (command text only, no page, diagram or coloured output).

## `just release` killed during `test` (`../flow.py <clone> <log> --kill-in-test`)

The script kills only the tree it started, by its PID (`taskkill /PID <pid> /T /F`).

| | before `40216bd` | after `3def993` |
|---|---|---|
| steps run before `test` | claims, **bump** (48 files), lint | claims, notes, lint |
| `git status --porcelain` | 48 version files modified, plus the 2 untracked | only the 2 untracked, as before the run |
| `version.py show` | 0.19.1 | 0.19.0 |
| next run aims at | 0.19.2 (refused: `claims-v0.19.2.md is missing`) | 0.19.1 (`commit-release` then made `release: v0.19.1`) |

## `just release` with invalid notes (no title), after `3def993`

```
uv run --script scripts/version.py check-claims patch
uv run --script scripts/release_notes.py --check --version "$(uv run --script scripts/version.py next patch)"
release-notes: The notes must start with a title naming version 0.19
error: recipe `notes-file` failed on line 120 with exit code 1
```

Exit 1, no `lint` line; status, version (0.19.0) and version files unchanged.

## `just --dry-run release`

After (`3def993`), the same nine lines under PowerShell and with
`--shell sh --shell-arg -cu`: `check-claims patch`; `release_notes.py --check --version "$(... next patch)"`;
the five `lint` commands; `pytest`; `version.py commit-release patch`.

Before (`40216bd`): `check-claims`; `version.py bump patch`; lint; pytest;
`release_notes.py --check`; `git add`; `git commit`.

## Release Driver's brief

7,734 bytes before (`40216bd`, limit 7,750), 7,960 after (`3def993`, limit 8,000).
