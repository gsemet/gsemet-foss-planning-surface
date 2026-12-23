# CR-663 verification

Result: VERIFIED
Head: 0a63aabfeda52df831fc85e6539c2b6c85307ae9
open: none
Carried: every claim below, carried from 3def993: clean rebase (`range-diff` `=`, the two bases
`40216bd` and `19ec4d0` have no diff). Description: `verify-description.md`.
CI at this head: 8 jobs pending when written (the Driver's check, not judged here).
Notes for the Driver, no claim failed: see "Observations" at the end.

All runs: Windows 11, throwaway clones `<tmp>/*` outside the project, never the worktree or the
main checkout, nothing pushed. Scripts in `verifier/` (`prep.py`, `flow.py`, `commit.py`,
`ctrlc.py`), pairs in `verifier/evidence/before-after.md`. Every claim judged at `3def993`.

## 1. New tests pass at the head and fail on the base code

SHA 3def9938df92bdface70313a28638448dc4781f2. Run although tests are CI's: the CR adds them.

- Head clone: `pytest skills/chantier/scripts/cli/tests/test_release_tag.py -v` -> `30 passed in 76.62s`.
- Base clone `40216bd` with only the head's test file copied in: same command -> `16 failed, 14 passed`.
  The 16 failures are every new or changed test (recipe order 1, version-from-HEAD 3, one commit 3,
  failed commit 3, resume 2, notes `--version` 4); the 14 passes are the unchanged `ff_main`, tag
  and `check_claims` tests. Reasons on base: `invalid choice: 'commit-release'`, `unrecognized
  arguments: --version`, the old recipe's dependencies, and for 5 tests a missing `plan` helper.

## 2. Recipe order, under both shells

SHA 3def9938df92bdface70313a28638448dc4781f2.

`just --dry-run release` (PowerShell 5.1.26100) and `just --shell sh --shell-arg -cu --dry-run
release`, both exit 0, same lines: `check-claims patch`, `release_notes.py --check --version
"$(uv run --script scripts/version.py next patch)"`, the five `lint` commands, `pytest`,
`commit-release patch`. `minor` passes through to all three version steps. `bump-version` is gone
from the recipe. Real runs, not dry: the default PowerShell shell in claim 3; under `sh`,
`just --shell sh ... release` with invalid notes stopped at `notes-file` (exit 1) and `notes-file`
with valid notes exited 0.

## 3. A refused or killed `just release` leaves the tree as it was

SHA 3def9938df92bdface70313a28638448dc4781f2.

- Invalid notes for 0.19.1 (`flow.py`): exit 1 after `release-notes: The notes must start with a
  title naming version 0.19`; no `lint` command printed; status, `version.py show` (0.19.0) and
  the hash of the version files equal before and after.
- Killed during `test` (`flow.py --kill-in-test`, `taskkill /T /F` on the PID the script started,
  46 processes ended): `git status --porcelain`, version 0.19.0 and the hash equal before and after.
  `version.py next` then said 0.19.1 and `commit-release` committed `release: v0.19.1`.
- Base `40216bd`, same kill: 48 version files left modified, version 0.19.1, and the next
  `just release` aimed at 0.19.2 (`claims-v0.19.2.md is missing`). This is the defect, now gone.
- No claims table: `just release` exit 1 at `claims-file`, the refusal text unchanged.
- No process naming the clones was left (`Win32_Process` listing, empty).

## 4. The version comes from HEAD; a third version is refused with nothing written

SHA 3def9938df92bdface70313a28638448dc4781f2.

- `pyproject.toml` alone at 9999.0.0: `commit-release` and `just release` exit 1, `nothing written`,
  `pyproject.toml: has 9999.0.0, not 0.19.0 or 0.19.1`, `way out: run just version 0.19.0, then just
  release again`. Bytes of the 48 files, status and HEAD unchanged.
- Every file at 0.20.0: same refusal listing each file; `just version 0.19.0` -> `0.20.0 -> 0.19.0
  in 48 files`, then `next` -> 0.19.1.
- After a successful commit, `just release` exit 1: `claims-v0.19.2.md is missing`.
- Parts `patch`, `minor`, `major`, tree at HEAD's, bumped or mixed: claim 1's three tests.

## 5. `commit-release` makes one commit, untracked files left out

SHA 3def9938df92bdface70313a28638448dc4781f2.

`commit.py` case A: exit 0, one new commit `release: v0.19.1` on `3def993`, 52 files: 48/48 version
files, the notes folder's 3 files and `claims-v0.19.1.md`; status after `?? scratch.txt` only.
Claims untracked, edited and unchanged: claim 1's three tests.

## 6. A failed commit or Ctrl-C puts HEAD's version back

SHA 3def9938df92bdface70313a28638448dc4781f2.

- Refusing pre-commit hook: exit 1, git's `refused by the hook`, `git commit failed; version 0.19.0
  was put back`; the bytes of all 48 version files (all CRLF) equal to before; no commit; an
  unrelated README edit survives; notes and claims stay staged (allowed). Hook removed, second run:
  `release: v0.19.1` (the README edit goes in by `commit -am`, as before the CR).
- Real Ctrl-C (`ctrlc.py`: `CTRL_C_EVENT` in a hidden console of its own, while the hook ran): exit
  1, `interrupted; version 0.19.0 was put back`, no tracked file's bytes changed, no commit, `next`
  0.19.1.
- Staging failure: claim 1's `[staging]` test.
- Diff of `scripts/version.py`: no `reset`, `checkout`, `restore` or `stash`.

## 7. A bumped or half-bumped tree commits the next version, not the one after

SHA 3def9938df92bdface70313a28638448dc4781f2.

Case C (48 files bumped, uncommitted) and case D (24 of 48 bumped): `commit-release` exit 0, HEAD
`release: v0.19.1`, 48/48 version files, `version.py show` 0.19.1, status clean.

## 8. Notes check for a given version

SHA 3def9938df92bdface70313a28638448dc4781f2.

`--check --version "0.19.1"` judged the next version's folder in claims 2 and 3 (ok, and refused
when untitled) while the tree was at 0.19.0. Current version accepted, 9999.0.0 `found 0`, `1.2`
refused, `--version` without `--check` refused: claim 1's four tests.

## 9. Release card line and the brief's measure

SHA 3def9938df92bdface70313a28638448dc4781f2.

The line in `release-driver.md`'s rules is the specification's, word for word; `help session-shell`
and `host end-turn-background` both print. `pytest ...test_brief_bytes.py...[release-driver] -s`:
base `40216bd` `bytes=7734` (limit 7_750), head `bytes=7960` (limit 8_000), 1 passed each. The
docstring gives the reason. `agents/` and `com.github.copilot/agents/`: 0 files in the diff.

## 10. CONTRIBUTING.md, comments and the other commands

SHA 3def9938df92bdface70313a28638448dc4781f2.

`git diff 40216bd...3def993`: "Release" step 2 says claims, notes, lint and tests, then bump and
commit, run again after a failure, no shell timeout; the claims and head-commit sentences remain.
The recipe's comment and the script's docstring name the new behaviour. `check`, `check-changed`,
`release-notes`, `bump-version`, `version`, `tag` recipes unchanged; `version set` and `bump`
exercised above (`set 0.19.1`, `just version 0.19.0`); `ff-main` tests pass.

## Gates

SHA 3def9938df92bdface70313a28638448dc4781f2.

`gh pr checks 703`: head `3def993`; `just check` (ubuntu, macOS 1/2 and 2/2, Windows 1/2 and 2/2),
`just eval-dry-run` (ubuntu, Windows) and `just scenario (ubuntu-latest)`: all `pending`. No local
long gate run: `status` says `long gate owed: none` for batch-37, and the project's long gate is
the `just scenario (ubuntu-latest)` job. The scenario job's pass is still owed before ready to merge.

## Observations (no claim failed; the specification is met as written)

- A kill in the middle of the version writes leaves a half-bumped tree. `commit-release` finishes it,
  but `just release` itself does not get there: in case D `uv lock --check`, a step of `lint`, exits
  1. The PR's "Known gaps" says so. CONTRIBUTING's "is simply run again" does not hold in that
  short window.
- The way out the refusal names, `just version <HEAD's>`, does nothing when only some files hold the
  odd version: it printed `already 0.19.0` and the refusal stayed. The wording is the
  specification's; the PR's "Known gaps" says so.
- The throwaway clones are still on disk, in the folder `cr663v` of the user's temp folder. Removing
  them was refused: "refused: a shell write to <temp>/cr663v is outside the folders this agent may
  write in (...); the shell follows the same rule as Write and Edit" (home path shortened here).
  Not worked around. Someone allowed to write there may delete the folder.
