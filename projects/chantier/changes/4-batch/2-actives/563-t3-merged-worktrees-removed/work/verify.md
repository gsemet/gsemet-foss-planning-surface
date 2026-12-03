# CR-563 verify

Head: 5f9ac1c1ad8ca04c0cd253566c5329c6c3d4dc43

Base: `0abd6260f56d0dfb950978a7dd407309fe5732a6`. Every claim below was judged at 5f9ac1c. Paths
under `verifier/` are in this work folder.

**Result: the code does what the specification says, and the posted description now holds.**
This is a second pass on the description alone. Claims 1 to 8 are carried from the first pass at the
same head; no test or gate was rerun. Claims 9 to 13 were judged in this pass.

## 1. A repeated `order merged` records nothing: proved

*carried from 5f9ac1c: head unchanged*

Command: `python verifier/flow.py head <worktree> <scratch>` (real CLI, throwaway git repository,
bare origin, parallel batch, host `t3code`, real worktrees). Output:
`verifier/evidence/flow-head-5f9ac1c.txt`.

- Running batch, CR-101 and CR-102, with and without `--epoch`: `CR-101 already merged`, exit 0, no
  `[chief-of-staff→foreman]` line; `batch.json: sha256 2cad1d01513e -> 2cad1d01513e identical`,
  `events.jsonl: 0348fd7f1ddd -> 0348fd7f1ddd identical`; `files of the planning folder changed:
  none`; orders and events counts unchanged.
- Paused batch, CR-101, CR-102, CR-104, both forms: the same
  (`e544ad66f9cc -> e544ad66f9cc`, `b0b19fe0c3a8 -> b0b19fe0c3a8`, `changed: none`).
- With `--epoch` only the read-only `next:` line follows (the spec allows it).
- Final record: `O-1 drop`, `O-2..O-4 merged`, one per first merge.
- Base, same flow (`verifier/evidence/flow-base-0abd626.txt`): each repeat adds an order and an
  event (14 orders in the end, against 4) and prints `order O-k: merged ...` without `--epoch`.

## 2. Existing refusals stay: proved

*carried from 5f9ac1c: head unchanged*

Same output, running and paused, files identical each time:

- `--epoch 99` on a merged CR: `error: stale Foreman: ... now at Foreman n°1; stop now`, exit 3.
- `CR-999`: `error: unknown CR CR-999 in batch batch-01`, exit 1.
- cancelled CR-103, both forms: `error: cannot mark cancelled CR-103 merged`, exit 2.
- Same lines and exit codes at base.
- Abandoned CR: not run; `check_merged` is unchanged
  (`git diff 0abd626..HEAD -- .../commands/orders_merged.py` prints nothing).

## 3. A first `order merged` is unchanged: proved

*carried from 5f9ac1c: head unchanged*

Normalised `diff` of the base and head flow outputs (hashes, scratch name, trash date stripped):
the only differences are the base's extra orders, events, order lines, `+N more` counts and later
`O-k` numbers. First merge in both forms and the last merge (cleanup of three worktrees and
branches, `paused batch-01`) print the same lines. After it:
`worktrees left: none; chantier branches left: none`.

## 4. The new test fails at base on the repeat, passes at head: proved

*carried from 5f9ac1c: head unchanged*

- Head: `pytest test_batch_end_routes.py test_batch_end.py test_cost_reading.py` → `51 passed`.
- Base source (`PYTHONPATH` to the main checkout's `src`, head's test;
  `verifier/evidence/new-test-on-base.txt`): `2 failed, 13 deselected`, both at line 120,
  `assert lines[0] == f"{cr_id} already merged"`. The cleanup assertions before it passed.

## 5. With `merge_done`'s clearing removed, the test fails on the cleanup half: proved

*carried from 5f9ac1c: head unchanged*

Scratch copy of the head source, clearing removed (`verifier/evidence/new-test-no-clearing.txt`):
`2 failed, 13 deselected` at line 104, the merged CRs' `agent` still held. Matches the PR's quote.

## 6. `tidy.py`, `rails_release.py`, `watcher-events.md` unchanged: proved

*carried from 5f9ac1c: head unchanged*

`git diff --stat 0abd626..HEAD -- <the three, and orders_merged.py>` prints nothing. The diff is
eight files, each named by the PR's Changes.

## 7. Cost-test setup change: proved

*carried from 5f9ac1c: head unchanged*

Base `test_cost_reading.py` against the head source (`verifier/evidence/old-cost-test-on-head.txt`):
`1 failed, 9 passed`, on `"- [x] Merged" in page`. It relied on the repeat's `order` event.

## 8. Gates: cited, not rerun

*carried from 5f9ac1c: head unchanged*

- `work/gates/just-check-5f9ac1c.log`: `3592 passed, 39 skipped`; its first line is the ruff
  command, not the SHA (the SHA is in its name and the Driver's note).
- `work/gates/eval-dry-run-5f9ac1c.log`: `dry run: 34 of 34 cases as expected`.
- `gh pr checks 553` at head 5f9ac1c: `just check` ubuntu, macos, windows pass; `just
  eval-dry-run` pass; `just scenario (ubuntu-latest)` pass, job 144104156394:
  `ok surface-board (github): 395/395 checks`.
- Review box: `log CR-563`: `r1 approved at 0abd626..., committed as 5f9ac1c...`.

## 9. The posted description is `pr-body.md`, and only the named parts changed: proved at 5f9ac1c

- `git rev-parse HEAD`, `git ls-remote origin <branch>` and `gh pr view 553 --json headRefOid` all
  give `5f9ac1c1ad8c...`; `git status --short` prints nothing.
- `diff` of `gh pr view 553 --json body` and `pr-body.md` (CR and trailing blank lines stripped):
  no difference.
- `verifier/evidence/pr-body-edit.txt` (the forge's last two body revisions): only the cached-build
  paragraph, the writer's Known gaps bullet, a new long-scenario bullet and the two boxes changed.
- Rendering: same sections and fold as before, read in the posted source; no image, no `STALE` or
  `UNVERIFIED` mark.

## 10. Cached-build paragraph: holds (the first pass's false sentence is gone), at 5f9ac1c

- "made before the change that clears a finished agent at merge existed":
  `git show 55ae4bba:.../chantier/rails_release.py | grep -A12 "def merge_done"` shows only
  `b.touch(c, status="merged")`; at the head it sets `agent=None` for an ended lease and calls
  `b.log("agent", c.id, agent=None)`.
- "Its end-of-batch cleanup therefore found every agent still held and kept the worktrees":
  `git show 55ae4bba:.../commands/endpause.py` has `_cleanup` (line 24; line 28
  `cleanup: {c.id} kept: agent {c.agent} still held`), run for every merged CR (line 81).
  `grep J14 evals/results/real-foreman-2026-12-03-run7.md`: all five merged CRs' worktrees and
  branches kept, each "its record still holds its Driver".
- Cached build equal to `55ae4bba`: carried from 5f9ac1c: head unchanged
  (`verifier/match_build.py`, `372 .py files; cached builds equal to it: [two archives]`). That `uvx`
  served it in the run, and that the run's record had no `agent` event: the specification's reading,
  not re-read here (the events file is not in the closed sandbox record).
- The new test's quote after it is unchanged (claim 5).

## 11. Known gaps, the last two bullets: hold, at 5f9ac1c

- "fail intermittently (`git rebase --continue` exits 128), on the base commit too": carried from
  5f9ac1c: head unchanged. `surface_writer` alone, git 2.56: `writer-only-head.txt` and
  `writer-repeat-base-0abd626.txt` hold passing runs and a run with `5/6 checks passed RAISED ...
  rebase --continue ... exit status 128`.
- "This change does not touch the writer": `git diff --stat 0abd626..HEAD` lists eight files, none
  of the writer's; the `scenario/run_scenario.py` hunk is in `forge_hub`'s `order merged` check.
- "The long scenario ran at this head on Linux in CI only": `just scenario (ubuntu-latest)`
  succeeded at the head; `work/gates/` holds only the eval-dry-run and `just check` logs, and the
  worktree's `scenario/results/` only the run below. My first pass ran `surface_writer` alone on
  Windows, not the long scenario.
- "On Windows only the unit that holds the edited check was run, on the same changes before they
  were committed, with the failure above": `scenario-20261203-083136-13660.md`: `unit surface-board
  on github: 392/394`, the two failures being the writer's conflict check and `surface_writer ran to
  the end` (exit 128). It started at 07:31:36Z; the commit is 07:50:21Z. Every changed file was last
  written by 07:14:18Z (`ls -l`), before the run started. `coder/r1.md` says the same.

## 12. `Verified at` and `CI green at` boxes: hold, at 5f9ac1c

- `CI green at 5f9ac1c`: `gh pr view 553 --json statusCheckRollup`: `just check` (ubuntu, macos,
  windows), `just eval-dry-run (ubuntu-latest)`, `just scenario (ubuntu-latest)`, all
  `COMPLETED` / `SUCCESS`, and no other check.
- `Verified at 5f9ac1c`: it was ticked and posted while the recorded verdict at that head was still
  `NOT VERIFIED`; this pass's `VERIFIED` makes it true.

## 13. The rest of the description: holds

carried from 5f9ac1c: head unchanged. The parts claim 9 shows unchanged were judged in the first
pass: the before/after block, scope and refusal bullets and test description (claims 1 to 5);
Changes (claim 6); gates and Review box (claim 8). A release queued again records a second
`order merged` (`verifier/evidence/flow-release-requeued-head.txt`); orders already recorded are not
repaired (no such code in the diff).

## Not done

- `just check`, `just eval-dry-run` and the long gate: not rerun (the order). The local Windows long
  gate of a stack batch belongs to its top CR; not judged here.
- No board or background task started in this pass.

VERIFIED
