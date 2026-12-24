# CR-670 verification: NOT VERIFIED

Head: 99729292a57244b20e3d861bf76a03594d9c1177

Failed: C1 `test_live_link.py` breaks at this head (16 errors; 17 pass on the base), so `just check` cannot be green.
UNVERIFIED: C7 the `status` link test's pass (CI pending); C9 the search for the board's keys (not re-run).
open: C1

Base: 19ec4d0d4c14f5e401eebcbe253d15a7e3a8ef41. All claims judged at 9972929. PR 713 (draft), head checked equal.
Way out used: the CR changes what these checks cover (lease texts, `foreman set`), so I ran the changed tests and `test_live_link.py` only. No suite, fast gate, lint or types.
In the outputs, `<scratch>` and `<worktree>` stand for local paths.

## C1. Every `check` job green at the head (spec, Gates): FAILED (9972929)

`uv run --no-sync --project . python -m pytest -p no:cacheprovider -q --tb=short skills/chantier/scripts/cli/tests/test_live_link.py`, in the worktree:

```text
skills\chantier\scripts\cli\tests\test_live_link.py:89: in _batch
    assert code == 0 and out[0].endswith(", lease 1 until 00:10:00"), err
E    +  where False = ...'took CR-101 (1 of 4 slots held), lease 1 until 00:10:00 UTC'.endswith
1 passed, 16 errors in 11.42s
```

The same module on the base's code: `17 passed in 8.84s`. So the failure is the CR's.
Cause: `test_live_link.py:89` still expects the take line without ` UTC`; the CR did not edit that file (line 47's comment has the old form too). The Coder's `check-changed` selected 48 of 274 files and reported a pass.
Way to close (not done, I edit no code): line 89 expects `, lease 1 until 00:10:00 UTC`.

Forge at the head, `gh pr checks 713`, last read before this file: both `just eval-dry-run` pass; every `just check` job and `just scenario` pending. CI is the Driver's to judge.
Long gate: none at this head. Not run: the head has to move for C1.

## C2. `foreman set` records this session's thread id on T3 Code, and says so (9972929)

By hand: `verifier/hand.py <worktree> <scratch folder>`, a scratch git repository with its own planning folder and config home for each case, the CLI from the head (`uv run --no-sync --project <worktree> chantier`), `CHANTIER_HOST=t3code`, made-up `T3CODE_THREAD_ID=mcp:11111111-2222-3333-4444-555555555555`; the session's own variables are dropped.

Another id:

```text
$ chantier foreman set local_typed_wrong --epoch 2 --batch batch-01
error: Foreman n°2 of batch-01 cannot be claimed: the batch is at Foreman n°0; stop now
[exit 3]
batch.json foreman=None; `foreman` event sessions=[]
$ chantier foreman set local_typed_wrong --epoch 1 --batch batch-01
foreman mcp:11111111-2222-3333-4444-555555555555 epoch 1
recorded this session's own thread id ($T3CODE_THREAD_ID), not local_typed_wrong
next: $CHANTIER brief foreman --batch batch-01 --epoch 1
[exit 0]
batch.json foreman='mcp:11111111-2222-3333-4444-555555555555'; `foreman` event sessions=['mcp:11111111-2222-3333-4444-555555555555']
$ chantier foreman get --batch batch-01
mcp:11111111-2222-3333-4444-555555555555 epoch 1
```

The same id: no extra line.

```text
$ chantier foreman set mcp:11111111-2222-3333-4444-555555555555 --epoch 1 --batch batch-01
foreman mcp:11111111-2222-3333-4444-555555555555 epoch 1
next: $CHANTIER brief foreman --batch batch-01 --epoch 1
```

Typed value kept, no extra line, record and event equal to it: own id empty (`local_typed_wrong`); `CHANTIER_VIA_SERVER=1`, a Board's client (`local_typed`); `CHANTIER_HOST=claude` with an own id `uuid-own` (`local_typed`). No `board.json` was left by any run.

The `CHANTIER_VIA_SERVER` branch goes beyond the spec's text and agrees with its "through a profile ... records the typed value": `board/cli_run.py` `child_env` strips only `FORWARDED_ENV`, so the child keeps the server's `T3CODE_THREAD_ID` (read in code).

## C3. Every lease time the CLI builds says `UTC` (9972929)

Same scratch run:

```text
$ chantier take CR-101 --epoch 1 --batch batch-01
took CR-101 (1 of 2 slots held), lease 1 until 03:03:25 UTC
$ chantier lease CR-101 --batch batch-01
lease 1 of CR-101: live until 03:03:25 UTC (renewed 02:53:25 UTC)
$ chantier take CR-101 --note resume: probe --epoch 1 --batch batch-01
error: CR-101 is held: lease 1 live until 03:03:25 UTC; once the host shows its holder ended, ...
[exit 3]
$ chantier access claim CR-101 --epoch 1 --batch batch-01
claim: refused: CR-101 is held: lease 1 live until 03:03:25 UTC; ...
```

`handoff CR-101` ends with the same `live until ... UTC` line.
The not confirmed, ended, `claim lost` and `holds lease` forms: the changed tests (C4) pass at the head.
`grep -rnE "\b(hms|hm)\b"` over the package: every lease text goes through `leases.hms`/`hm`; the TUI shows time left, not a clock time.

## C4. The new or changed tests fail on the base's code (9972929 over 19ec4d0)

The head's six changed test files over `git archive 19ec4d0d`, `PYTHONPATH` on that copy (`chantier.__file__` checked to be the copy's). Selected: `test_access.py`, `test_lease_commands.py`, `test_leases.py`, the new host-row test, the new `foreman set` test.

```text
base: 8 failed, 49 passed, 29 errors in 119.39s
head: 86 passed in 92.31s
```

- Errors: the `leased` fixture, `test_leases.py:46`: `'took CR-101 (1 of 2 slots held), lease 1 until 00:10:00'.endswith(', lease 1 until 00:10:00 UTC')` is False (read on one of them). The strings behind that fixture are therefore not each shown to fail on the base.
- Failures: `test_access.py` (5, `UTC` missing), `test_lease_commands.py` stack number (1), the host-row test (1, the base row says there is no hook), `foreman set[another]` (1: `foreman s-typed epoch 1`).
- The other `foreman set` cells pass on the base by design (unchanged behaviour). `test_help_topics.py` only raises a ceiling: not run.

## C5. The T3 Code host rows say where the write guard runs (9972929)

```text
$ chantier host write-guard --batch batch-01
host: t3code (batch-01)
write-guard: The write guard (untested)
  A Claude-provider thread on a machine with the chantier plugin loaded guards an `Agent` worker: it starts in the first `writes:` folder (`worktree:` wins).
  As on Claude Code, a write outside the folders is refused: `refused: <path> is outside the folders this agent may write in (...); write there`.
  `writes:` paths must exist on the worker's machine: paths of another machine refuse every write there. Report the refusal, never work around it.
  No guard for a `delegate_task` child, another provider or a machine without the plugin: `writes:` is advisory, the card's rule alone covers it.
  This path was never tried for real here.
$ chantier host driver-start-folder --batch batch-01
host: t3code (batch-01)
driver-start-folder: A CR Driver's start folder (proved)
  With `isolation: "shared"`, a Driver starts in the parent checkout; it creates and works in the CR's git worktree as its card directs.
  A Driver is a `delegate_task` child: the write guard does not move its start folder (see `write-guard`).
```

Against `hooks/register.tsx` (read, not run): the `agent.spawn` hook reads the `writes:` line, starts the agent in the first folder or an existing `worktree:`, and `tool.call` denies with that text. Four `means` lines, mark `untested`, `docs/proofs/t3code.md` says what was reported and what is read from code only. The host-row test reads the shipped `t3code.json` (C4). `git diff --stat 19ec4d0 9972929 -- hooks types`: empty.

## C6. `status` code is unchanged (9972929)

`git diff --stat 19ec4d0 9972929 -- skills/chantier/scripts/cli/src/chantier/status skills/chantier/scripts/cli/tests/test_status_index_services.py`: empty. `server_line` is called only in `status/figures.py`.

## C7. The `status` link test passes unchanged: UNVERIFIED (9972929)

Unchanged (C6). Its pass is the `just check` jobs', pending at the last read; not run by me.

## C8. Spec items left as they were (9972929)

`git diff 19ec4d0 9972929 --stat`: 11 files; no `hooks/`, `types/`, other host's row or `clients/tui/times.py`.

## C9. PR body, finding 4: "a search of the tracked planning files found neither of the running board's keys": UNVERIFIED (9972929)

Not re-run: it means reading the live board's keys. It is the specification's observation of 2026-12-23. The description pass will need a proof or another wording.

## Note for the Driver (the description is not judged here)

`work/pr-body.md`, Deliverables, says "`status` is unchanged". Its code and its link are, but its output changes: a lease that is not confirmed now reads `lease not confirmed since 00:10 UTC (3 min ago)` there (`test_leases.py`, `test_status_names_a_lease_that_is_not_confirmed...`, in C4's head run). Suggested: "`status` keeps its read-only link; its lease lines say `UTC` like the others."
