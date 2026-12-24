# CR-663 verification

Result: VERIFIED
Head: 50db1c3cbf215b74339f7e7fc530338cce27c5a1
open: none
Delta pass: claims D1 to D4 judged at `50db1c3`; claims 1 to 10 carried from 3def993: clean rebases
(`range-diff` `=`) and one added commit that changes only `test_help_topics.py`.
CI at this head: 8 jobs pending (the Driver's check, not judged here).
Wording: 2, at "Wording". Notes, no claim failed: see "Observations".

## D1. The added commit touches the byte figure only

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1.

- `git diff 181a0fa 50db1c3`: one file, `skills/chantier/scripts/cli/tests/test_help_topics.py`, 2
  insertions and 1 deletion: the comment `# CR-663 raised REFERENCES_TOTAL by its line in
  release-driver.md.` and `REFERENCES_TOTAL = 722_800` -> `723_000`.
- `git range-diff 19ec4d0..0a63aab 48bf917..50db1c3`: `1: 0a63aab = 1: 181a0fa`, `2: 50db1c3` added.
- The files changed by the base (`19ec4d0..48bf917`) and by the CR (`48bf917..181a0fa`): no file in
  both (`comm -12` empty).
- `git status --short` after the runs: empty; `HEAD` is `50db1c3`.

## D2. The test passes at the head

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1. Run although tests are CI's: the commit changes what
this check covers.

`uv run --no-sync --project <worktree> pytest .../test_help_topics.py -q -p no:cacheprovider` ->
`29 passed in 5.49s`.

## D3. It failed without the commit

SHA 181a0fafbda3292b55db9a06beeea1531f6367c0 against 50db1c3.

- `verifier/figure.py <worktree>`: `git ls-tree -r -l` sums `references/` to 722908 bytes at both
  `181a0fa` and `50db1c3` (`references/topics` 382792 at both). The head's test function with
  181a0fa's figure: `REFERENCES_TOTAL=722800: FAILED: references: 722,908 bytes, past its figure
  722,800`; with the head's: `REFERENCES_TOTAL=723000: passed`.
- The forge at `181a0fa` (run 51486180099), jobs `just check (ubuntu-latest)` (159110483950: `1
  failed, 4875 passed, 71 skipped`) and `just check (windows-latest, 1/2)` (159110484048: `1 failed,
  2454 passed, 19 skipped`): in each, the one failure is
  `test_help_topics.py::test_the_cards_stay_within_their_totals`, with that message.

## D4. The description's changed lines, as posted

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1.

- `gh api .../pulls/703`: head `50db1c3`, base CR-660's branch at `48bf917`, draft. The posted body
  equals `work/pr-body.md` but for one trailing newline of the output.
- `diff` against the last checked body (`scratch/pr-body.checked-2.md`): the `Changes`
  bullet, the Local gates, Review, Verified and CI lines, and the base CR in "Internal references".
  `body_html` renders them as written.
- "723,000; ... 722,908 bytes": D1 and D3. "stacked on CR-660's branch": the base above.
- Review box: `chantier log CR-663` has `r1 inspector approved at 4430b71b`, `carry head=0a63aab`
  and `r2 inspector approved at 181a0fa, committed as 50db1c3`.
- Local gates: the project's rules make the PR's CI the pre-push gate. Verified and CI: unchecked.
- "New or changed tests (they fail on the previous code)": claim 1 and D3.

## Wording

Wording: Test plan: "- [x] Evidence: before at `40216bd`, after at `0a63aab` (carried from `3def993`: clean rebase)" -> "- [x] Evidence: before at `40216bd`, after at `3def993` (carried to `50db1c3`: clean rebases and one test-figure commit)"
Wording: Test plan: "- [x] Review: approved at `0a63aab` (carried from `4430b71`, the reviewed uncommitted diff); the figure change on top committed as `50db1c3`" -> "- [x] Review: approved at `50db1c3` (first round at `4430b71`, carried by clean rebases; the figure change approved on `181a0fa` and committed as `50db1c3`)"

# Claims carried from 3def993

Claims 1 to 10 and the Gates section below, carried from 3def993: clean rebases, and the commit on
top changes a byte figure that none of their proofs exercises. All runs of that pass: Windows 11,
throwaway clones `<tmp>/*` outside the project, never the worktree or the main checkout, nothing
pushed. Scripts in `verifier/` (`prep.py`, `flow.py`, `commit.py`, `ctrlc.py`), pairs in
`verifier/evidence/before-after.md`.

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

## Gates at the head

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1.

`gh pr checks 703`: the 8 jobs of run 51492597708 (`just check` ubuntu, macOS 1/2 and 2/2, Windows
1/2 and 2/2, `just eval-dry-run` ubuntu and Windows, `just scenario (ubuntu-latest)`): all `pending`.
No local long gate: the project's long gate is the `just scenario (ubuntu-latest)` job, still owed
at this head before ready to merge.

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
