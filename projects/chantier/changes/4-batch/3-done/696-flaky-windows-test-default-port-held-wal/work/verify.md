# Verify CR-696, full pass

Result: VERIFIED (C1 to C5)
Head: 2e0134008d7b785883e21d32924c5a37c56e0f05
open: none

PR https://github.com/gsemet/chantier/pull/757, base `2bcd9780b09757d42143e721a444c1751525ccaf`. The PR's description was not judged (full pass).
Runs: Windows 11, 16 logical processors, CPU at 100 percent from other work, in one detached worktree (`build/v` of the CR worktree, removed at the end; the CR worktree is clean at the head). Scripts `runs.py`, `interfere.py`, `c4.py`, `probe_hold.py` and the raw logs `logs/`, `ci-logs/` are in `verifier/`. Pairs: `verifier/evidence/before-after.md`.

## C1: the race is reproduced before the fix

C1: VERIFIED. Judged at `2bcd9780b09757d42143e721a444c1751525ccaf`.

- Interference: `python -u verifier/interfere.py` (host background task, PID 13912): 5 threads, each `bind(("127.0.0.1", 0))`, held 0.3 s, replaced. Its count: 165 to 171 new ports each 10 s; ports seen 61393-65534, then 49152-65534.
- Command: `just test -k default_port_held`, 20 times (`python verifier/runs.py <tree> c1-base 1 20`), logs `logs/c1-base-01.log` to `-20.log`.
- Output: 20 runs of 20 exit 1. Case results: 44 failed, 56 passed. Every failed assertion is the first output line, with a port above the expected one: +1 (22), +2 (13), +3 (5), +4 (3), +5 (1). First run: `4 failed, 1 passed`, `got port 61701, expected 61700`.
- Also seen without this interference, under the machine's other load: run `base-nointerf-01` passed 5/5, `base-nointerf-02` gave `2 failed, 3 passed` (61203 for 61202, 61204 for 61203).

## C2: with the fix, the same runs pass

C2: VERIFIED. Judged at `2e0134008d7b785883e21d32924c5a37c56e0f05`.

- Same interference process, still running, then the same command 20 times (`runs.py <tree> c2-head 1 20`), logs `logs/c2-head-01.log` to `-20.log`.
- Output: 20 runs of 20 exit 0, each `5 passed`; 100 case passes, 0 failures, 0 skipped.
- The process was then stopped by its task id (`TaskStop bngvtev1a`); no process of PID 13912 nor with `interfere.py` in its command line was left.

## C3: the test still catches a wrong walk

C3: VERIFIED. Judged at `2e0134008d7b785883e21d32924c5a37c56e0f05` plus a temporary edit, never committed.

- Edit: `last += 1` to `last += 2` in `bind`, `board/binding.py` (`git diff`: that one line).
- Command: the same, 3 times (`runs.py <tree> c3-step2 1 3`).
- Output: each run `3 failed, 2 passed`: `case0`, `case1`, `case2` (one port held) fail with a port one above the expected one (for example 25752 for 25751); `case3` (two ports held) and `case4` (`--port`, no walk) pass, as they should with a step of two.
- Reverted with `git checkout -- .../board/binding.py`; `git status --porcelain` and `git diff --stat` then empty.

## C4: the diff touches only the helper

C4: VERIFIED. Judged at `2e0134008d7b785883e21d32924c5a37c56e0f05`.

- `git diff --name-status 2bcd9780 2e013400`: `M skills/chantier/scripts/cli/tests/test_board_web_commands.py`, one file (8 insertions, 6 deletions).
- `python verifier/c4.py <tree> <base> <head>` (top-level syntax nodes, source and decorators): `changed: ['_hold']`, `added: ['import random']`, `removed: []`, `test_a_default_port_held_walks_to_the_first_free_port_above_it (body and decorators) identical: True`. So the five cases and the assertions are unchanged.

## The specification's "What changes", on the helper

At `2e0134008d7b785883e21d32924c5a37c56e0f05`, `python verifier/probe_hold.py <head's test file>` (the head's `_hold`, real sockets, chosen first draw):

- First port taken, spare taken, second held port taken: each makes a second draw; the result is listening with the port above free; the port bound by the refused attempt can be bound again.
- `randrange(20000, 29999)` for one row and `(20000, 29998)` for two: the highest spare is 29999, so the whole run is in 20000-29999. 200 calls gave 198 different starts.
- Read in the diff: every bind of the run is inside the `try`, the docstring says why the ports are not the system's pick, signature and result unchanged.

## C5: the check jobs at the head, the five cases run

C5: VERIFIED. Judged at `2e0134008d7b785883e21d32924c5a37c56e0f05`.

- `gh pr view 757 --json headRefOid`: `2e0134008d7b785883e21d32924c5a37c56e0f05`. `gh pr checks 757`: `just check (ubuntu-latest)`, `(windows-latest, 1/2)`, `(windows-latest, 2/2)` pass (run 52087080792); `just scenario (ubuntu-latest)` and both `just eval-dry-run` pass.
- Job logs (`ci-logs/`): each checked out `Merge 2e01340... into 2bcd978...`. Ubuntu: `5366 passed, 71 skipped`. Windows 1/2: `2697 passed, 22 skipped`. Windows 2/2: `2701 passed, 17 skipped`.
- The logs are `pytest -q` and name no test, so the five are placed by collection: `just test --co --splits 2 --group N --splitting-algorithm duration_based_chunks` at the head (no test run): group 1 collects 2719 ids (= 2697 + 22) with `case0` to `case4`; group 2 collects 2718 (= 2701 + 17) with none of them; total 5437 (= 5366 + 71 on ubuntu).
- None of the five can be among the skips: `git grep -niE skip` over the test file and its `conftest.py` finds nothing (exit 1), and the test carries `parametrize` only. This rests on the source, not on a per-test line of the CI log.

## Gates

Not a claim of the specification.

- No local long-gate pass at the head: the last log, `work/gates/20261227-101831.log`, starts `gate CR-696 branch chantier/batch-37/cr-696-make-the-held-default-port-test-reliable head 2e0134008d7b785883e21d32924c5a37c56e0f05` and ends `stopped ... no pass` (`handoff CR-696`: `[ ] long gate passed`). I ran neither it nor the suite: the launching prompt forbade it.
- The pipeline's `just scenario (ubuntu-latest)` passes at the head (check list above). Whether a Windows run is still owed depends on this CR's place in the stack (AGENTS.md, "Windows coverage"), which I did not judge.
