# Verify CR-528 "A failing surface writer is reported as failing, never as synced"

Head: 2b67758601a45109fb0330285eaffd216991ac8d

PR: https://github.com/gsemet/chantier/pull/498. Base: origin/main = 5776b305cdec1b8fd442e57b032a5086b3d62191.
First verification. Paths below show `<home>` and `<scratch>` where the machine's own paths were.

Method. Head: the CR's worktree, its own `.venv` (`uv run --no-sync pytest ...`); first checked that it imports the worktree's code:
`uv run --no-sync python -c "import chantier;print(chantier.__file__)"` -> `<home>\Projets\chantier.worktrees\batch-33-CR-528\skills\chantier\scripts\cli\src\chantier\__init__.py`.
(The prompt's `uv run --project <main checkout>` imports the MAIN checkout's code, not the worktree's: a first run that way gave 20 failures, which is the old code, not the head. Not used for any claim below.)
Base: a detached worktree of origin/main (5776b305), the head's three test files copied in, run with the same venv and `PYTHONPATH=<base>/skills/chantier/scripts/cli/src` (import path printed: `<scratch>\base528\...\chantier\__init__.py`).

## Claim 1: a raising cycle is told as failing, by where it comes from (SHA 2b67758)

Command (head, worktree):
`uv run --no-sync pytest skills/chantier/scripts/cli/tests/test_writer_failing.py skills/chantier/scripts/cli/tests/test_writer_lines.py skills/chantier/scripts/cli/tests/test_writer_commands.py -q -p no:cacheprovider`
Output: `53 passed in 13.52s`.

The test, `test_an_exception_in_a_cycle_is_a_failed_cycle_by_where_it_comes_from`, parametrized `before-reads-chantier` (ChantierError with the incident's text, `Surface._projects` raising, step 1), `before-reads-os` (OSError, step 1), `commit-os` (OSError in `_commit`, step 4), `integrate-chantier` (ChantierError in `_integrate`, step 6). It reads the code that asserts: failure cycles `[1, 2, 3]`; one `since` (09:10) over the three cycles with a `syncing` step between; (step, text) constant; before the reads `[("blocked","git-error")]*3` (blocked at the first cycle); after the reads `pending` at the first, `blocked (git-error)` at the second and third, with changes waiting; the third line starts `writer: blocked (git-error) since <hh:mm>, 3 cycles: <text>; `, the first (step 1) `... since <hh:mm>, 1 cycle: `; no line starts `writer: synced` while changes wait (an unpublished `idea` file is written before the raise).

Before: same three files on origin/main's src (command: `PYTHONPATH=<base>/.../src <worktree>/.venv/Scripts/python.exe -m pytest <the three files> -q -p no:cacheprovider`, run in the base worktree):
`20 failed, 33 passed in 11.97s`. Of the 20 failures, the four parametrized cases of `test_an_exception_in_a_cycle_is_a_failed_cycle_by_where_it_comes_from` fail, so does `test_a_failing_episode_keeps_its_start_tells_once_and_ends_at_a_completed_cycle`, `test_a_cycle_that_raises_before_any_good_one_tells_no_one`, the two `test_a_folder_git_cannot_read_says_what_git_said_after_the_same_text`, the two lines tests, `test_sync_status_and_seat_print_a_failing_writer_since_when`, and the ten P13 cases (`blocked-*` x8, `stopped`... listed under claim 3). The 33 that pass on the base are the pre-existing tests of the three files plus the P13 ok/warn cases (unchanged behaviour).
Result: VERIFIED.

## Claim 2: the episode's end and its journal (SHA 2b67758)

Test `test_a_failing_episode_keeps_its_start_tells_once_and_ends_at_a_completed_cycle` (passes at head; fails on base) asserts, in this order: after the first raising cycle the state is `blocked` and `r.types() == []` (queued by `note_error`, written at the next cycle's end); after the second, `["sync-blocked@1"]`; with the raise off and the branch detached (`blocked (not-a-branch)`, the early return of `_preconditions`) `failure.cycles == 2` and `since == START` (episode not ended), no `sync-resumed@1`; raise back on, cycles 3 and the same `since`, still no `sync-resumed@1`; raise off, completed cycle: state `synced`, `failure is None`, and types `["sync-blocked@1", "sync-blocked@1", "sync-resumed@1"]`.
Narrowed finding: the second `sync-blocked@1` is the precondition's own `not-a-branch` line (reasons asserted `["git-error", "not-a-branch"]`), not a second one of the failure: so there is one `sync-blocked@1` of the failure episode and one `sync-resumed@1` (`after: blocked`), as the spec says. `since` is START (09:10) at every cycle.
`test_a_cycle_that_raises_before_any_good_one_tells_no_one`: two raising cycles before any good one are `blocked`, no journal line; after the raise stops the entry is `synced`/`pending` with `failure` None and still no line (nothing told, nothing resumed).
The conflict-branch case between two failures has no test of its own: confirmed by reading `test_writer_failing.py` (only the early-return case is tested). The code path is the same as the early return (`_finish` is the only place that clears `failure`, `grep` of the diff: `failure` is cleared nowhere else); the PR's Known gaps names the gap. That sub-claim is not proved by a test, and is said so, not hidden. It does not fail the CR: the spec itself says to say it narrowed.
Result: VERIFIED, with that one sub-case untested.

## Claim 3: P13 (SHA 2b67758)

Test `test_p13_fails_the_report_while_the_writer_fails_and_warns_otherwise` (in the 53 passed at head). Parameters: `synced`, `pending`, `syncing` -> `P13 ok   the surface's writer runs: `; `blocked` for every reason of `sync_text.WAY_OUT` (not-a-branch, no-upstream, git-busy, nested-repo, staged, foreign-autosync, path-too-long, git-error) and `stopped` (`writer-stopped`) -> `P13 FAIL writer: ` and `preflight._check_writer` leaves `report.ok` False; `offline`, `conflict` and `None` (no writer) -> `P13 warn writer: ` and `report.ok` True. On the base: the nine blocked/stopped cases fail (`FAILED ...[blocked-not-a-branch-FAIL]` ... `[stopped-writer-stopped-FAIL]`), the ok and warn cases pass.
Code (`commands/preflight.py`): `warn=kind not in lines.FAILING_STATES`, `FAILING_STATES = ("blocked", "stopped")`.
Result: VERIFIED.

## Claim 4: `sync`, `status`, `seat` print the same line (SHA 2b67758)

Test `test_sync_status_and_seat_print_a_failing_writer_since_when` (head: passes; base: fails): a prepared `blocked (git-error)` entry with `failure {step 1, cycles 38, since AT}`; `chantier sync`, `seat` and `status` (in-process CLI, after `open`) each print a line starting `writer: blocked (git-error) since <hh:mm>, 38 cycles: <text>; for the Chief of Staff: `.
`test_a_failed_step_says_since_when_and_how_many_cycles` pins `git-error` (38 cycles), `path-too-long` (1 cycle, singular), `git-error` with a `failure` that has no `since` (old line `writer: blocked (git-error): boom; `), `git-error` with no `failure`, and `staged` with a `failure` (line unchanged). Head: pass; base: the first two fail.
Result: VERIFIED.

## Claim 5: the cause look and the refusal's added text (SHA 2b67758)

Reproduced by me, in a throwaway repo (`<scratch>/r5/surf`, `git init`, an empty commit, `projects/demo/changes/`), with `Repo._external(<surf>, "demo")` called by a small probe script:
- `git -C projects/demo rev-parse --show-toplevel` (plain) -> the surface's root: git reads the folder.
- Head, `GIT_DIR=<scratch>/r5/nowhere`:
  `ChantierError | <home>\...\r5\surf\projects\demo is not inside a git repository (the surface): git said: fatal: not a git repository: '<home>/.../r5/nowhere'`
- Base, same `GIT_DIR`: `ChantierError | <home>\...\r5\surf\projects\demo is not inside a git repository (the surface)` (no reason: the old text).
- Head, `GIT_CONFIG_GLOBAL=<scratch>/r5/bad.gitconfig` (a file `[core` + ` bad`):
  `... is not inside a git repository (the surface): git said: fatal: bad config line 1 in file <home>/.../r5/bad.gitconfig`
  (this case is named by the PR as tried; the tests hold the `GIT_DIR` and the dubious-ownership ones, not this one).
The text's start, the exception type (`ChantierError`) and the condition are unchanged: base and head share the same first part. `test_a_folder_git_cannot_read_says_what_git_said_after_the_same_text` (`git-dir-gone`, `dubious-ownership`) asserts the message starts `<project> is not inside a git repository (the surface): git said: fatal: `; head pass, base fail.
Candidate (a) per the spec's rule: `GIT_DIR` gone gives an empty answer with a non-zero exit in a folder that is inside a repository, so it reproduces the text; that does not prove the old process had it (the PR says so). The cause of 2026-11-27 was not tried against the real board process: not proved, as the spec expected.
The PR body says it honestly: Known gaps, first bullet: "is not proved. Tried: a `GIT_DIR` ... , a dubious-ownership refusal and a broken git configuration each reproduce the refusal's text; none was shown to be what the old process had. The refusal now carries git's own message, so the next occurrence says why."
Result: VERIFIED.

## The PR description against the diff (SHA 2b67758)

Command: `gh pr view 498 --json body,headRefOid` -> head `2b67758601a45109fb0330285eaffd216991ac8d`; `git diff origin/main...HEAD --stat`: 10 files, +373 -64.
- Changes list vs diff: `writer/cycle.py`, new `writer/failing.py`, `writer/lines.py`, `commands/preflight.py`, `core/repo.py`, `topics/writer.md`, `docs/planning-modes.md`, the three test files: the diff has exactly these. Matches.
- "Autonomous decisions": `_preconditions` no longer resets `told` (the diff removes `self.told = None` there); `Repo._external` reads `--show-toplevel` through `core.git.run` and the common-dir stays on `git()` (diff: yes). Matches.
- Blast radius 1, no `STATUS.json`, `types/` or `hooks/` change: the diff touches none. Matches.
- The before/after table: after-line shape equals `lines._blocked`'s; P13 `FAIL` and `preflight FAILED: start nothing` is the report wording the spec names (I ran `_check_writer` only; I did not run the whole `preflight` to its last line: the test host fails P1 itself, so that wording is not shown by me).
- Test plan says "they fail on the previous code": confirmed above (20 fail on base).
- Mermaid: `step below 4` / `step 4 and above` = `READ_STEPS_DONE = 4`. Matches.
- Local gates and CI: `gh pr checks 498`: `just check` macos, ubuntu, windows pass; `just eval-dry-run (ubuntu-latest)` pass; `just scenario (ubuntu-latest)` pass, all at runs of head 2b67758 (the PR's head is that SHA). The CR's gate is waived (O-11, stack; validated by CR-538); I ran no long gate.
- The "Test plan" checkboxes `Verified` and `CI green` are unchecked ("pending"): this verdict and CI above settle them; not a defect of the diff.
Result: no mismatch found.

## Not checked

- `just check` and `just eval-dry-run` were not re-run by me; cited from CI at the head and from the notes. I ran the three writer test files.
- Windows long gate: waived (stack).

VERIFIED
