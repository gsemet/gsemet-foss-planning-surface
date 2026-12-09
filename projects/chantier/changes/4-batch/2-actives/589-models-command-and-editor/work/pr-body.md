## Summary

Each role's list of models is set by hand in a yaml file. This adds `chantier models`, which shows the lists in effect and sets or resets one role's list, and an ordered list editor on the web board's Configuration page, where a role's models are added, removed and reordered.

## Deliverables

```text
chantier models [<role>] [--host claude|copilot|t3code]
chantier models set <role> <model> [<model> ...] --host <host> [--escalation]
chantier models set <role> --reset --host <host> [--escalation]
```

```text
models (t3code)
coder: claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-sol (defaults)
coder escalation: claude-opus-5-5, gemini-4-neon, gpt-6.2-astra (defaults)
```

```mermaid
flowchart LR
  CLI[models set] --> W[playbook/edit_write.edit_file]
  Board[config.put] --> B[edit_write.edit_surface_file]
  W --> C[same candidate check]
  B --> C
  C --> S[surface project file]
  C --> R[repository root chantier.yaml]
```

- `models set` requires `--host`; with an external planning surface it writes the project's file there (refused while the surface's writer is not running), with none it writes the repository's root `chantier.yaml`, uncommitted. `--reset` removes the key; the model `inherit` is a model like the others.
- The board's editor starts from the project's own list, else the weaker layers' list, and shows `overridden by <path>` when a stronger layer holds the key. T3 Code has a separate action for the parent's model.
- The editor was driven in a real browser at desktop and phone width on a throwaway surface; its add controls stack in one column at 375 px.

## Blast radius

Grade: 2. It changes the shared write path of the configuration (`config.put` now takes lists and writes block sequences) and adds a command that writes a user file. Revert restores the read-only lists.

## Autonomous decisions

- The shared write moved to a new `playbook/edit_write.py` to keep `edit.py` under its line limit.
- The `config` help topic's byte figure moved from 3296 to 3395 for the added sentence.

## Known gaps

- Not tried for real: `models set` through a profile (`chantier login`), `models set` typed from a worktree, an agent start on a list set this way, and the board read-only with no planning surface.
- The T3 Code parent's-model action is on the model cell only, not on the escalation cell.
- `docs/web-board/config-pc.png` predates the editor and is not retaken.
- The local long gate ran on Windows only; Linux and macOS are covered by CI alone.

<details>
<summary>Details</summary>

## Changes

- New `declare/models.py`, `commands/models.py`; registered in `cli.py` and the session group.
- `playbook/edit.py`, new `edit_write.py`, `edit_text.py`: either file as target, list values, block sequences.
- `board/config_api.py`: lists in `config.put`, `config@1` words whole lists.
- Web client: ordered list editor on the Models tab; `DESIGN.md` and docs updated.
- Rules and docs: `AGENTS.md`, `README.md`, `CONTRIBUTING.md`, config topic, `docs/agents-and-models.md`, `docs/server-api.md`, `docs/protective-rules.md`, `docs/web-board.md`.

## Human decisions

- A command reads and sets the lists; both halves ship together.
- With no external surface, `models set` writes the repository's root `chantier.yaml`, which the user commits.
- `--reset` removes the key; `inherit` writes the model `inherit`.
- `--host` is required to set; a read uses the detected host or shows every host.
- The board's editor starts from the project's own or weaker list, never the overriding one.

## Impacts

Users can read and set model lists by command or on the board; the board's add controls stack at phone width.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `55d52e3`: long gate `scenario` pass on Windows; `just check` and `just eval-dry-run` read from CI
- [x] Evidence: real runs of `models`, `models set` and `--reset` and the board in a browser at `3787a1a`, phone-width re-run at `55d52e3`
- [x] Review: approved at `3787a1a`
- [x] Verified at `55d52e3` (carried from `3787a1a` but for the phone-width CSS)
- [x] CI green at `55d52e3`

## Internal references

CR-589 models-command-and-editor.

</details>
