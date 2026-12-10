# CR-602 verification

Head: b39805ac9df490a73689747de6ca670ac9b53e19

Base: 511b6e37c2515fd930d42cfe97c93a12e2f272fa. The PR's head on the forge is the same SHA
(`gh pr view 614 --json headRefOid`). Platform of the local runs: Windows 11.
Paths below are under this CR's `work/` folder; the home folder is shown as `~`.

## 1. The new test fails on the base's code and passes at the head

Judged: b39805a (tests), 511b6e37 (base `gate.py`).

- Head: `pytest .../tests/test_gate_refusals.py -k folder_moves -v --durations=4` ->
  `2 passed, 9 deselected in 4.80s`; the whole file: `11 passed` (`verifier/evidence/test-head.txt`).
- Base: a detached worktree at 511b6e37 with only the head's `test_gate_refusals.py` copied in,
  `-k folder_moves` -> `2 failed, 9 deselected`; `[its result]` raises `FileNotFoundError` from
  `gate.py:227 _finish` -> `note` (`:97`), `[stopped]` from `gate.py:151 _finish_stopped` -> `note`
  (`verifier/evidence/test-base.txt`).

## 2. By the real flow, a log gone before the last note ends the gate cleanly

Judged: b39805a. Real CLI over a throwaway git repository (file, open, take, worktree, gate):
`verifier/flow2.py` (made by `verifier/patch_flow.py` from `verifier/flow.py`), output
`verifier/evidence/flow2-head.txt`. The log folder was renamed while `gate` ran, as soon as Windows
let go of the log (renames were refused while the suite held it).

| run | exit | first line | traceback | `log` line | moved log has `result:` | `gate` event |
| --- | --- | --- | --- | --- | --- | --- |
| passing gate | 0 | `pass ...` | none | present, start path | no | `pass` |
| failing gate | 4 | `FAIL ... (exit 3) at b1a8b42` | none | present, no tail after it | no | `fail` |
| `gate --stop` | 4 | `STOPPED ...: no pass` | none | present | no | `stopped` |

"moved log has `result:`: no" shows the folder was gone before the last note in all three runs.

A real `chantier cancel` during the gate (scenario section 18's flow), same file and
`verifier/evidence/flow-head.txt`: `cancel` exit 0 (`cancelled CR-101; stopped 1`), `gate` exit 4,
`FAIL ... (exit 15)`, `log <start path>`, no tail, no traceback, CR under `6-trash/`, event `fail`.
Here the last note landed before the move; the tail read happened after it (no tail printed).

The same moves on the base (`flow2-base.txt`) mostly end cleanly too: its `exists()` check covers a
move that precedes the check. Only the move between check and write crashes it, which claim 1
reproduces.

## 3. Result lines, `log` line, exit codes and events unchanged on ordinary runs

Judged: b39805a against 511b6e37.

`verifier/compare.py flow-base.txt flow-head.txt` (stamps, SHAs and the scratch repo's name
masked) -> `lines compared: 34 and 34`, `no difference` (`verifier/evidence/ordinary-diff.txt`).
It covers a pass (exit 0) and a failure (exit 4, with its log tail): stdout, the `gate` events and
the log file's content.

## 4. Only a missing file is tolerated

Judged: b39805a. `verifier/other_error.py` (`verifier/evidence/other-error.txt`):
`log whose folder is gone: returned`; `log path that is a folder: raised PermissionError`.
`git diff 511b6e37 HEAD`: both new `except` clauses name `FileNotFoundError` only.

## 5. Nothing else changes

Judged: b39805a. `git diff --stat 511b6e37 HEAD`: `commands/gate.py` and
`tests/test_gate_refusals.py` only. The `gate.py` hunks are `note`, the two unguarded `g.note`
calls and the tail read. `git status --short` in the worktree: empty.

## 6. CI at the head, and the long gate

Judged: b39805a. `gh pr checks 614 -R gsemet/chantier`:

- pass: `just check (ubuntu-latest)`, `just check (windows-latest, 1/2)` and `2/2`,
  `just check (macos-latest, 1/2)`, `just eval-dry-run` (ubuntu, windows),
  `just scenario (ubuntu-latest)`.
- pending when judged: `just check (macos-latest, 2/2)` (macOS never fails the run, AGENTS.md).
- The scenario job's log (`gh api .../jobs/149110276031/logs`):
  `ok  gates (github): 176/176 checks`, the unit that holds section 18 `cancel_during_gate`; every
  unit ok (`verifier/evidence/ci-scenario-summary.txt`).

The long gate is that pipeline job (AGENTS.md). I ran no `chantier gate CR-602 scenario`, no
`just scenario` and no whole suite, as my prompt says; the local Windows run that the project's
rules ask of a stack's top CR is not covered by this verdict.

## 7. The PR's description

Judged: b39805a, `gh pr view 614 --json body`.

- Summary, Deliverables, Changes: match the diff; proved by claims 1, 2 and 5.
- Blast radius ("only a missing file is tolerated"): claim 4.
- "they fail on the previous code": claim 1. Review box at `b39805a`: `$CHANTIER log CR-602` has
  `r1 approved at 511b6e37..., committed as b39805a`.
- Known gaps (other log writes unchanged; `log <path>` names the start path): claims 2 and 5.
- Internal references ("Windows refuses to rename a folder holding the open log"): claim 2.
- Unchecked boxes (local gates, evidence, verified, CI): no claim made. No image, no issue line.

## Observations (outside the specification, no effect on the verdict)

- `_spawn`'s open of the log is unchanged, as the specification says. A move landing between two
  commands of a multi-name gate would still raise there; I did not try to reproduce it.
- `commands/gate_run.py:106` (`stop_gate`, gate process already gone) keeps the same
  check-then-open pattern, in the stopper's own process.

Cleanup: the base worktree and the throwaway repositories under `scratch/` are removed; no
background task of mine runs.

VERIFIED
