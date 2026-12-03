# CR-561 verification

Head: 4fd8da44df36a2359c043e37bbce28e877529392

Verifier, first verification of this CR. Host: Windows 11 (the machine the long gate and Windows
coverage run on). Every claim below was judged at `4fd8da4` (the pushed head, `git rev-parse HEAD`
in the worktree, PR 546, base main, stacked on CR-560's `a9707e08`). The "before" is `a9707e08`
detached in a worktree of my own (`chantier.worktrees/verify-561-base`, left in place, untracked
files removed). Captures are text, in `work/verifier/evidence/` (called `evidence/` below); the
script that produced the command captures is `work/verifier/probe_capture.py` (it drives the
project's own test world, `stack_world.started`, through `chantier(...)`, and writes the output to a
file because the test's own capture reads stdout). The change's own patch: `git diff a9707e08 4fd8da4`
(20 files).

## Claims

### C1. `pause` cleans the batch's merged CRs and prints the lines before `paused` (4fd8da4)

Command: `probe_capture.py::test_2_pause_uncleaned` (two CRs merged in the record, never cleaned),
`pause --epoch 1`. Evidence: `evidence/before-base-a9707e08.txt`, `evidence/after-head-4fd8da4.txt`.

Before (base `a9707e08`): `paused batch-01: cost to date below`, `report: ...`, `Spent: ...`; no
`cleanup:` line; state `CR-101 ... worktree,branch exist=(True, True); CR-102 ... (True, True)`.

After (head):
```
$ pause --epoch 1   -> exit 0
   cleanup: CR-101 worktree <tmp>/proj.worktrees/batch-01-CR-101 and branch chantier/batch-01/cr-101-end-0 removed
   cleanup: CR-102 worktree <tmp>/proj.worktrees/batch-01-CR-102 and branch chantier/batch-01/cr-102-end-1 removed
   paused batch-01: cost to date below
   report: <tmp>/proj/.agents/changes/4-batch/STATUS.md
   Spent: unknown (no Foreman transcript recorded)
   state: batch status = paused | ... exist=(False, False); ... exist=(False, False)
```
No `next:` retro line. PASS.

### C2. The stack flow of the eval run: last `order merged` cleans nothing; `agents set stack -` cleans, does not pause; `pause` finds them gone (4fd8da4)

Command: `probe_capture.py::test_1_stack_flow` (stack batch, 2 CRs taken, stack agent `stack-1`).
Evidence: same two files.

Both base and head: the last `order merged CR-102` prints `every CR is merged or cancelled, not
paused: stack driver stack-1; ...` and cleans nothing (state `exist=(True, True)`).

Before (base): `agents set stack - --epoch 1` prints one line `stack → None`; state unchanged; `pause
--epoch 1` prints no `cleanup:` line; worktrees and branches stay `(True, True)`.

After (head):
```
$ agents set stack - --epoch 1   -> exit 0
   stack → None
   cleanup: CR-101 worktree <tmp>/proj.worktrees/batch-01-CR-101 and branch chantier/batch-01/cr-101-end-0 removed
   cleanup: CR-102 worktree <tmp>/proj.worktrees/batch-01-CR-102 and branch chantier/batch-01/cr-102-end-1 removed
   state: batch status = running | CR-101: ... exist=(False, False); CR-102: ... exist=(False, False)
$ pause --epoch 1   -> exit 0
   cleanup: CR-101 worktree and branch already gone
   cleanup: CR-102 worktree and branch already gone
   paused batch-01: cost to date below
$ agents set stack - --epoch 1   (paused batch)   -> exit 0
   stack → None
```
No `still held`, no `next:` line, the batch still `running` after the clear, `paused` after
`pause`; a paused batch's clear prints only its one line. PASS.

### C3. `agents set stack -` prints only its one line when the batch has not ended (4fd8da4)

Command: `probe_capture.py::test_6_stack_clear_running` (second CR not merged; then all merged with
an order pending). Evidence: `evidence/after-head-4fd8da4.txt`, section 6:
`agents set stack - --epoch 1 (second CR not merged)` -> `stack → None` only;
`agents set stack - --epoch 1 (order pending)` -> `stack → None` only; the worktrees stay
`(True, True)`. Same as the base's output. Also `pytest tests/test_batch_end_routes.py::
test_the_stack_drivers_clear_says_one_line_when_the_batch_has_not_ended[not-merged|pending|paused]`
PASSED (`evidence/after-batch-end-tests.txt`). PASS.

### C4. A refused `pause` cleans nothing and prints no `cleanup:` line (4fd8da4)

Command: `probe_capture.py::test_3_pause_refusals`. Evidence: `evidence/after-head-4fd8da4.txt`,
section 3: with CR-102 live, `pause --epoch 1` -> exit 2, `ERR error: cannot pause batch-01: live
CR-102, ...` (text unchanged from base), state both CRs `(True, True)`; with a stack driver recorded
-> exit 2, `... stack driver stack-1`, state `(True, True)`. Tests
`test_a_refused_pause_cleans_nothing[not-merged|order|stack]` PASSED. PASS.

### C5. An order added between `pause`'s two checks refuses with the refusal's text, cleanup lines kept in front (4fd8da4)

Command: `uv run --locked --group dev pytest -v -p no:cacheprovider
skills/chantier/scripts/cli/tests/test_batch_end_routes.py skills/chantier/scripts/cli/tests/test_batch_end.py`
(39 items), log `evidence/after-batch-end-tests.txt`: `test_pause_cleans_the_merged_crs_outside_the_lock_before_it_pauses[race]
PASSED` (it patches `tidy.clean_merged` to add an order after the cleanup, asserts `cannot pause`
and `orders pending O-` in the error, `cleanup:` before `cannot pause`, batch still running).
Last line `39 passed in 36.33s`. I read the code too: `closing.pause` does `_pause_refusals` under
lock 1, `tidy.clean_merged` outside the lock on the entries as checked, `_pause_refusals` again under
lock 2 (re-raising `"\n".join([*lines, str(e)])`), then `record_pause`. PASS.

### C6. `order merged` clears the agent of a handed-back change CR only (4fd8da4)

Command: `probe_capture.py::test_4_order_merged_agent` and `::test_7_last_merge_and_history`.
Evidence: `evidence/after-head-4fd8da4.txt` sections 4 and 7, `evidence/before-base-a9707e08.txt`.

Section 4 (three CRs, each with an agent; CR-101 handed back, CR-102 not, CR-103 a release CR, CR-103
also handed back):
- Before (base): after `order merged`, CR-101 `agent=agent-CR-101`, CR-102 `agent=agent-CR-102`,
  CR-103 `agent=agent-CR-103`; events: the three `agent` events only.
- After (head): CR-101 `agent=None` and a fourth event `event agent cr=CR-101 agent=None`;
  CR-102 (not handed back) `agent=agent-CR-102`; CR-103 (release) `agent=agent-CR-103`, status `queued`
  ("the procedure goes on with a new Release driver").

Section 7 (two CRs, last `order merged` ends the batch):
- handed back, base: `cleanup: CR-101 kept: agent agent-x still held`, CR-101 stays `(True, True)`;
  head: `cleanup: CR-101 worktree ... and branch ... removed`, both CRs `(False, False)`, batch `paused`.
- not handed back, base and head: `cleanup: CR-101 kept: agent agent-x still held`, then the closing
  `kept: remove them once their Driver has ended, or on the user's word at `close`, which names them`,
  CR-101 `(True, True)`.

History kept (`activity`/`cost` ignore an event with no id): `test_order_merged_clears_the_agent_of_a_cr_that_handed_back_only[handed-back|not-handed-back|release]`
PASSED; it compares `cost.breakdown._cr_agents` and `activity._event_ages` before and after the
merge (equal). The `cost` command itself needs a Foreman transcript in this world (`cost --by cr`
exit 2, "no Foreman transcript recorded", identical before and after), so the history claim rests on
those two readers and the test, not on the printed command. PASS.

### C7. The rails: no `--force`, a dirty worktree is kept with git's text, the others removed, the batch still pauses (4fd8da4)

Command: `probe_capture.py::test_5_dirty` (CR-101's worktree has an untracked file). Evidence:
`evidence/after-head-4fd8da4.txt` section 5:
```
$ pause --epoch 1   -> exit 0
   cleanup: CR-101 worktree <tmp>/proj.worktrees/batch-01-CR-101 not removed: fatal: '<tmp>/proj.worktrees/batch-01-CR-101' contains modified or untracked files, use --force to delete it
   cleanup: CR-102 worktree <tmp>/proj.worktrees/batch-01-CR-102 and branch chantier/batch-01/cr-102-end-1 removed
   kept: remove them once their Driver has ended, or on the user's word at `close`, which names them
   paused batch-01: cost to date below
   state: batch status = paused | CR-101: ... exist=(True, True); CR-102: ... exist=(False, False)
```
Base: `pause` removed nothing. `tidy._cleanup` is the old `endpause._cleanup` moved as is (`git diff
a9707e08 4fd8da4 -- .../commands/tidy.py .../commands/endpause.py`: the same `refusal("worktree",
"remove", ...)` and `refusal("branch", "-D", ...)`, no `--force`). On this Windows machine,
`test_a_worktree_with_a_file_held_open_is_kept_and_the_batch_is_paused` PASSED (not skipped) and the
rewritten `test_a_merged_cr_whose_driver_is_still_held_is_kept_and_the_batch_is_paused` PASSED
(`evidence/after-batch-end-tests.txt`); at the base, the rewritten test fails
(`evidence/before-base-new-tests-fail.txt`: `1 failed, 25 passed`; `test_batch_end_routes.py` cannot
import `chantier.commands.tidy`). PASS.

### C8. The Verifier wiring: brief row on t3code and claude, wrapper, copilot untouched, roles (4fd8da4)

Commands and evidence:
- `probe_capture.py::test_8_verifier_brief_row` (the batch record's `host` set to each host, then
  `brief verifier CR-101`), `evidence/after-head-brief-verifier.txt`: on `claude` and on `t3code` the
  brief's `=== host rows:` section has `stop-own-background-task: Stop a background task of one's own
  (untested)` first, then `end-turn-background`. t3code means: "A child whose provider is Claude stops
  a background `Bash` or `PowerShell` task, or a `Monitor`, with `TaskStop` and the id the start
  returned." / "On another provider, use its own background-task stop tool (e.g. `manage_task` `kill`
  on Antigravity)." / "The Verifier stops its probe app before its verdict; a Driver stops its CI
  watch before its hand-back." claude: "The Driver agents and the Verifier list `TaskStop` in their
  tools for it." copilot: row kept on `execute`, second line names the Verifier. The card line is
  present in the brief (`card line present: True`).
- `evidence/after-wrappers.txt`: `git diff --stat a9707e08 4fd8da4 -- agents com.github.copilot` ->
  `agents/verifier.md | 2 +-` only, the Copilot wrapper not in it; the one change is `tools: Bash,
  PowerShell, Read, Write, Grep, Glob` -> `..., Glob, TaskStop`; the two wrappers' bodies after the
  front matter are identical (`bodies identical`).
- `just roles` (`evidence/after-head-just-roles.txt`): `roles: 18 roles, 15 wrappers on 2 hosts agree`,
  exit 0.
- `just check` (`evidence/after-head-just-check.txt`): ruff format/check, mypy, `uv lock --check`,
  biome, `3590 passed, 39 skipped in 159.60s`, release notes ok, `exit 0`; it includes
  `test_roles_data.py`, `test_host_rows.py`, `test_brief_bytes.py` (verifier limit 6,400),
  `test_plugin_files.py`, `test_card_homes.py`.
- Card: `skills/chantier/references/verifier.md` carries one paragraph before the `verdict` step that
  names the `stop-own-background-task` row, the confirmation (port no longer answers, or PID gone) and
  the report to the Driver in the verdict note with text, address and PID (read in
  `git diff a9707e08 4fd8da4 -- skills/chantier/references/verifier.md`). PASS.

### C9. Harness side: the scenario's direct unit and the eval kit (4fd8da4)

- Long gate `scenario`, already passed at this head: log `work/gates/20261203-004910.log`, first line
  `gate CR-561 branch chantier/batch-33/cr-561-end-of-batch-cleanup-runs-from-pause-and head
  4fd8da44df36a2359c043e37bbce28e877529392`, last line `result: pass at 4fd8da44df36a2359c043e37bbce28e877529392`
  (not rerun). The change to the direct unit (`hold_agent`, `scenario/run_scenario.py`) is part of that run.
- `just eval-dry-run` at the head (`evidence/after-head-eval-dry-run.txt`): `dry run: 33 of 33 cases as
  expected`, `exit 0`.
- PR 546's checks at the head `4fd8da44...` (`gh pr view 546`): `just check` ubuntu, macos and windows
  SUCCESS, `just scenario (ubuntu-latest)` SUCCESS, `just eval-dry-run` SUCCESS. PASS.

### C10. Docs and AGENTS.md (4fd8da4)

`git diff a9707e08 4fd8da4 -- AGENTS.md skills/chantier/references/topics/cleanup.md`: AGENTS.md's batch-end
clause now lists `pause` and `agents set stack -` (the second "cleans and does not pause") and says
`order merged` clears the recorded agent of a merged CR that was handed back; the rest of the clause is
unchanged. `topics/cleanup.md` names the three routes, the new meaning of `kept:`, `already gone` on a
second run, and the read-only holder query (Windows `Get-CimInstance Win32_Process ... ExecutablePath
-like '<worktree>\.venv\*'`; macOS and Linux `ps -eo pid,ppid,args | grep -F "<worktree>/.venv/"`),
"Never stop or kill a holder". `docs/batch-lifecycle-texts.md` and `docs/tutorial-claude-code.md:190`
still say the same true thing (read). PASS.

## Not provable here (UNVERIFIED, not failing the verdict)

- A real Verifier on a live host (T3 Code, Claude Code) stopping a real probe server with `TaskStop`
  and the folder then removing: the host rows are marked `untested`; only the wiring (brief, wrapper,
  roles, card text) is shown.
- A probe server holding a worktree's `.venv\Scripts\python.exe` on Windows: only the file-held-open
  test stands in (it passed on this Windows machine); no real probe was started.
- The Copilot Verifier's stop (no `TaskStop`; its row is only reworded).

## Notes for the Driver (not failures)

- The PR description's Test plan still says "the `scenario` long gate is still to run at this head";
  it passed at `4fd8da4` (log above). The `Evidence` and `Verified` boxes are for after this note.
- A Verifier probe named in the brief's own text could not be exercised: I started no probe app and
  no background task during this verification, so nothing needed stopping.
- A base worktree of my own is left at `chantier.worktrees/verify-561-base` (detached `a9707e08`, its
  `.venv` untracked).

VERIFIED
