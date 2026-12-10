# CR-612: rebase onto CR-614's branch (6481eb41)

Result: `eebf8088` -> `7ba6597c` (conflicts, below), `f2d87b8b` -> `2e706938` (applied with no conflict). No push.

## Conflicts, all in the first commit

| File and hunk | CR-614's side (base) | CR-612's side | Choice |
| --- | --- | --- | --- |
| `griller-skill.md`, `## Always` bullets | isolated Griller bullet | study question bullet | both, study question first (it belongs to the grill, the isolated one to its end) |
| `commands/facts.py`, `_cr_facts_head` | gate lines moved to `facts_gate.gate_lines` | no gate lines for a study | `gate_lines(...)` under the CR's `not no_pr.is_study(c)` condition |
| `status/advice.py`, imports | `carried_pass` | `STUDY_HANDBACK`, `STUDY_WRITE` | both |
| `test_brief_bytes.py`, docstring | CR-611 and CR-614 sentences | CR-612 sentence | both; CR-612's now names the Foreman too |
| `test_brief_bytes.py`, `BRIEF_BYTES` | raised worker, Griller and steering figures | `study-driver`, `study-reviewer`, Griller and Chief of Staff figures | base figures plus the study ones, set from measured sizes (rounded up to 100): `study-driver` 4_600, `study-reviewer` 2_400, `board-griller` 3_000, `chief-of-staff` 11_100, `griller` 6_600, `foreman` 7_600 (measured 7512) |
| `test_help_topics.py`, `_FIGURES` | `inspector-audit` and `verifier-description` removed; new `lease`, `conflicts`, `retake` and others; `factory` | `session-shell`, `worker-shell`, `spec-writer-extras`, `steering-messages`, `no-pr-accept` raised | removed topics stay removed; each side's change kept; both changed: `worker-shell` 1508, `lease` 3283 (measured) |

## Beyond the conflicts

`references/study-reviewer.md` (new in CR-612, a `help worker-shell` reader): its `Shell:` line took CR-614's wording ("read `help worker-shell` before a wait or a background task, a file to overwrite, or a raw log to keep" in place of "rare: `help worker-shell`"). No test asks it; it is in `7ba6597c`. `study-driver.md` has no `Shell:` line, nothing to change.

## Fast gate

Run at `2e706938`: `just --justfile <worktree>/justfile check-changed chantier/batch-35/cr-614-put-the-pages-every-worker-reads-into-it` -> pass (ruff, mypy, lock, biome; 116 of 226 test files, 2168 passed, 1 skipped; release notes ok).

Also by name at `2e706938`: `test_help_topics.py`, `test_brief_bytes.py`, `test_triage_moves.py` -> 58 passed.
