# CR-703 Resume a batch on another host: full pass

Result: VERIFIED
Head: 8a783c2c4e3ba159ba10bf9b8d74b1089d465e90
open: none
Not proved (no claim id, declared by the PR): a real batch moved from Claude Desktop to T3 Code.

## How it was proved

- `flow` = real CLI on scratch projects with made-up ids: `probe_full.py flow`, full output in
  `verifier/flow-8a783c2.txt` (projects m: claude to t3code, r: t3code to claude, d: direct,
  b: broken `chantier.yaml`). Every command exit 0 unless said.
- `tests` = `<worktree>/.venv/Scripts/python.exe -m pytest` on test_host_move.py,
  test_watcher_line_seat.py, test_cost_{copilot,reading,receipt,shares,switch,t3code,trend}.py,
  test_costs.py, test_driver_elsewhere_cost.py, test_close_stopped_unreadable.py,
  test_park_close.py, at 8a783c2: `232 passed in 79.29s`. Run here because the CR changes what
  these checks cover (the card's way out); not the suite, the fast gate or the scenario.
- New tests fail on the base: the head's test files copied into a detached worktree of 27bee4cc,
  `chantier.__file__` confirmed from that base: `20 failed, 53 passed` (test_host_move.py and
  test_watcher_line_seat.py). Passing there: same host, Board, refused epoch, old record, and the
  unchanged watcher cases. Failures read for C1 (`KeyError: 'host'` on the claim), C6 (`Foreman
  transcript not found`), C7 (`'claude' == 't3code'`), C10 (`host: claude (batch-01)`), C11 (no
  `activity CR-101 not measured`; close refused).
- Before and after: `verifier/evidence/before-after.md`.

## Claims

C1: VERIFIED at 8a783c2. `foreman set s-typed --epoch 2` (flow m and r) prints one `host: batch-01 moved from claude to t3code` (r: `from t3code to claude`), the warning, and a `next:` naming `brief foreman` and the new host. Record after: `host`, 20 min / 40 min, coder `t3-coder` / `claude-coder` (old host's agent gone), one `host` event `{host, old, epoch 2}`, the earlier claim given the old host.
C2: VERIFIED at 8a783c2. After the move, m: `host start-driver` prints `host: t3code (batch-01)` with the `delegate_task` row, `brief foreman --epoch 2` holds `=== host rows: t3code`, `team: coder agent=t3-coder`. r: the Claude Code `Agent` row, `=== host rows: claude`, `claude-coder`, 40 min.
C3: VERIFIED at 8a783c2. In m, `foreman transcript made-up-claude-native` from T3 prints `transcript made-up-t3code-foreman` then `recorded this session's own thread id ($T3CODE_THREAD_ID), not made-up-claude-native`; `status` there prints `watch: not running: for the Foreman, start in the background: <CLI> watch --after 1`. In project k, Chief's session: `foreman watch: not running`, then `foreman watch: running` once the Foreman thread's `watch --after 1` ran (`verifier/watcher-takeover-8a783c2.txt`). On the base the same status said `watch: not running: for the Chief of Staff`.
C4: VERIFIED at 8a783c2. tests `test_a_claim_from_the_other_host_moves_the_batch[claude-t3code]` and `[t3code-claude]`: a Foreman stint and a Driver on each host cost the sum of the four (`10 model calls`, money equal to 10 calls, no `unknown` or `at least`), first claim recorded with no host, `close --yes` exit 0.
C5: VERIFIED at 8a783c2. tests `test_a_claim_that_does_not_move_the_batch`, 7 rows: same host twice and Board and refused epoch (exit conflict) print no `host:` or `warning:` line; Copilot either side and the Chief's claim print the one `stays on` line; `host`, `timing`, `playbook` unchanged in all. flow d: Chief's claim from T3 prints `host: batch-01 stays on claude: a batch does not change host in direct mode`, record unchanged. Also the real-CLI host matrix `verifier/matrix-r2.md`, 6 of 6 cells and 2 shipped-default cells, carried from 51d3b37: only `scenario/run_scenario.py` changed since.
C6: VERIFIED at 8a783c2. tests `test_a_transcript_two_hosts_stints_reach_is_priced_once`: the Claude transcript reached by a claude and a t3code stint costs `3 model calls`, its own count.
C7: VERIFIED at 8a783c2. flow m and r (no user model): `warning: no user file sets a model for any role on <new host>`. tests `test_the_warnings_of_a_move[a-model-set]`: no warning. flow b: the claim passes (exit 0), `warning: the configuration cannot be read for t3code, so the batch keeps the shipped team and timing of t3code: chantier.yaml:2: ...`; record holds no timing and no team. File restored, `take CR-101` shows `steering wake 30 min`, T3 Code's shipped value (user file: t3code 20 min, claude 40 min).
C8: VERIFIED at 8a783c2. tests: the cost files pass. `git diff 27bee4cc..HEAD` on them touches two files, fixture lines only (`set_host` replaces a hand-written `host`), no expected figure or text.
C9: VERIFIED at 8a783c2. Long gate: `work/gates/20261229-024717.log`, first line `gate CR-703 ... head 8a783c2c4e3ba159ba10bf9b8d74b1089d465e90`, last `result: pass at 8a783c2...`; `handoff CR-703`: `[x] long gate passed`; PR 766 `just scenario (ubuntu-latest)` and both `just eval-dry-run` SUCCESS. Fast gate, not run here: `work/gates/check-changed-r2.txt` (`origin/main`, `5497 passed, 39 skipped`, exit 0, on the round 2 tree) and `work/coder/r3.md` (`check-changed HEAD` pass). PR 766's three `just check` jobs at this head were still in progress at 02:41 UTC: owed to CI, the Driver waits for them before the PR is called ready.
C10: VERIFIED at 8a783c2. flow m (T3 session, claude batch) and r (claude session, t3code batch), before the claim: `host start-foreman` prints `host: <calling host> (this session)` with its row; `brief foreman` exit 0 with `=== start`, that host's rows, team and timing (`--offered` accepted on T3); `host start-driver` stays on the batch's host; `batch.json` sha256 unchanged. Batch's host for a Copilot session (flow m, r) and a direct batch (flow d); for the recorded Foreman, tests `test_before_the_claim_the_foreman_is_started_the_calling_sessions_way` (2 passed). On the base, `brief foreman --offered` from T3 was refused, exit 2.
C11: VERIFIED at 8a783c2. tests `test_a_t3_driver_still_held_after_a_move_to_claude_code`: `status --refresh` prints `activity CR-101 not measured`, no `stopped from outside`; `pause` refused (`live CR-101`), passes once merged; `close --yes` refused with the held id and `no transcript found`, both ways out; after `agents set CR-101 - --epoch 2` neither is named.
C12: VERIFIED at 8a783c2. flow m, `set`: `foreman ... epoch 2`, `recorded ...`, `host: ...`, `warning: ...`, `next: ...` last. Project k with its board up, Chief's takeover, `transcript`: `transcript made-up-chief-thread`, `recorded ...`, `steering direct: ...`, CR-702's instruction line, `progress link: ...`, `watch: not running: ...` last.
C13: VERIFIED at 8a783c2, read at head. CONSTITUTION.md `brief` (lines 672-674: calling session's host when the batch can move there, records none of it) and `host` (744-745: the `start-foreman` case); docs/hosts.md:55 paragraph "A batch that changes host"; docs/agents-and-models.md:116, 146, 205 "until it moves to another host" (also docs/use-cases.md:199, docs/tutorial-claude-code.md:232-233). The diff adds no new exception to CONSTITUTION.md and no card or host row change.

## Probe housekeeping

One scratch board (project k) stopped by `board.stop` (answered `stopping: true`; no `board` entry
left in its `board.json`, address no longer answers); the watcher task stopped; no probe process
left. Scratch projects and the base worktree removed. No file of the CR's worktree changed.
