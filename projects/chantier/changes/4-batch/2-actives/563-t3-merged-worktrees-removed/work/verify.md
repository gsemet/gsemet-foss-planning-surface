# CR-563 verify

Head: 5f9ac1c1ad8ca04c0cd253566c5329c6c3d4dc43

Base: `0abd6260f56d0dfb950978a7dd407309fe5732a6` (the main checkout, clean, read and run only).
Every claim below was judged at 5f9ac1c. Paths under `verifier/` are in this work folder.

**Result: the code does what the specification says. One sentence of the PR description is false
(claim 9), so the verdict is NOT VERIFIED. The fix is a description edit; no new head is needed.**

## 1. A repeated `order merged` records nothing: proved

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

Same output, running and paused, files identical each time:

- `--epoch 99` on a merged CR: `error: stale Foreman: ... now at Foreman n°1; stop now`, exit 3.
- `CR-999`: `error: unknown CR CR-999 in batch batch-01`, exit 1.
- cancelled CR-103, both forms: `error: cannot mark cancelled CR-103 merged`, exit 2.
- Same lines and exit codes at base.
- Abandoned CR: not run; `check_merged` is unchanged
  (`git diff 0abd626..HEAD -- .../commands/orders_merged.py` prints nothing).

## 3. A first `order merged` is unchanged: proved

Normalised `diff` of the base and head flow outputs (hashes, scratch name, trash date stripped):
the only differences are the base's extra orders, events, order lines, `+N more` counts and later
`O-k` numbers. First merge in both forms and the last merge (cleanup of three worktrees and
branches, `paused batch-01`) print the same lines. After it:
`worktrees left: none; chantier branches left: none`.

## 4. The new test fails at base on the repeat, passes at head: proved

- Head: `pytest test_batch_end_routes.py test_batch_end.py test_cost_reading.py` → `51 passed`.
- Base source (`PYTHONPATH` to the main checkout's `src`, head's test;
  `verifier/evidence/new-test-on-base.txt`): `2 failed, 13 deselected`, both at line 120,
  `assert lines[0] == f"{cr_id} already merged"`. The cleanup assertions before it passed.

## 5. With `merge_done`'s clearing removed, the test fails on the cleanup half: proved

Scratch copy of the head source, clearing removed (`verifier/evidence/new-test-no-clearing.txt`):
`2 failed, 13 deselected` at line 104, the merged CRs' `agent` still held. Matches the PR's quote.

## 6. `tidy.py`, `rails_release.py`, `watcher-events.md` unchanged: proved

`git diff --stat 0abd626..HEAD -- <the three, and orders_merged.py>` prints nothing. The diff is
eight files, each named by the PR's Changes.

## 7. Cost-test setup change: proved

Base `test_cost_reading.py` against the head source (`verifier/evidence/old-cost-test-on-head.txt`):
`1 failed, 9 passed`, on `"- [x] Merged" in page`. It relied on the repeat's `order` event.

## 8. Gates: cited, not rerun

- `work/gates/just-check-5f9ac1c.log`: `3592 passed, 39 skipped`; its first line is the ruff
  command, not the SHA (the SHA is in its name and the Driver's note).
- `work/gates/eval-dry-run-5f9ac1c.log`: `dry run: 34 of 34 cases as expected`.
- `gh pr checks 553` at head 5f9ac1c: `just check` ubuntu, macos, windows pass; `just
  eval-dry-run` pass; `just scenario (ubuntu-latest)` pass, job 144104156394:
  `ok surface-board (github): 395/395 checks`.
- Review box: `log CR-563`: `r1 approved at 0abd626..., committed as 5f9ac1c...`.

## 9. PR description: one false claim

**False:** "and the cached build lacks the cleanup command".

- The CLI has no cleanup command, at the head or at 55ae4bba: at the head `chantier tidy` →
  `invalid choice: 'tidy'` (same for `cleanup`); the commands declared under `.../declare` are the
  same at both commits for this, with no `tidy` or `cleanup` among them.
- The old build did have the end-of-batch cleanup:
  `git show 55ae4bba:skills/chantier/scripts/cli/src/chantier/commands/endpause.py` has `_cleanup`
  (`git worktree remove`, `git branch -D`, line 28 `cleanup: <cr> kept: agent <a> still held`),
  called by `end_of_batch`. That cleanup is what ran in run 7 and kept the five worktrees (spec,
  "Why CR-561 did not apply"; run 7 results, `FAIL [J14]`).
- What it lacks is the module `commands/tidy.py`, where CR-561 later moved that cleanup
  (`git ls-tree 55ae4bba .../commands` has no `tidy.py`; `git show 309b2113 --stat`).
- A reader would take it that the old build could not clean at all. Suggested text: "made before
  the change that clears a finished agent at merge existed, so its end-of-batch cleanup found every
  agent still held and kept the worktrees. That run's record lacks the event that change logs."
  ("this change" now reads as this PR.)

The rest holds:

- Cached build equal to `55ae4bba`: `python verifier/match_build.py <repo> <uv cache> 55ae4bba` →
  `372 .py files; cached builds equal to it: [two archives]`. That `uvx` served it in the run, and
  that the run's record had no `agent` event: carried from the specification's reading (the events
  file is not in the closed sandbox record; not re-read). The run's J14 line, "its record still
  holds its Driver", agrees.
- `55ae4bba` has no clearing in `merge_done`; `0abd626` has it and logs an `agent` event.
- Before/after block, scope and refusal bullets, test description: claims 1 to 5.
- Release queued again records a second `order merged`
  (`verifier/evidence/flow-release-requeued-head.txt`): `O-2: merged CR-102`, then
  `O-3: merged CR-102`.
- Orders already recorded are not repaired: no such code in the diff.
- Placeholders `Verified at` and `CI green at` are unchecked and still to fill. No image.

## 10. Known gap, the two `surface_writer` failures on Windows: holds, and now seen at base

- The Coder's transcript (`scenario/results/scenario-20261203-083136-13660.md` in the worktree):
  `392/394`; the edited check `[x] ... records no order`; the two `[ ]` are the conflict line and
  `surface_writer ran to the end` (`git rebase --continue`, exit 128).
- `surface_writer` alone (`python verifier/writer_only.py <checkout>`, git 2.56.0.windows.4) is
  intermittent. Head: 8/8 once, then 5/6 with the same exit 128 (`writer-only-head.txt`). Base:
  8/8 on three runs, then 5/6 with the same exit 128 and the same failed check
  (`writer-repeat-base-0abd626.txt`).
- So the failure is older than this CR. The PR's "it was not run on the base, so it is not shown to
  be older" is now out of date: worth updating in the same edit.

## Not done

- Whole `just check` and the long gate: not rerun (the order). The local Windows long gate of a
  stack batch belongs to its top CR; not judged here.
- No board or background task started by me; `writer_only.py` runs the scenario's own board, which
  it stops itself; no such process and no temp folder was left. `work/scratch` removed.

NOT VERIFIED
