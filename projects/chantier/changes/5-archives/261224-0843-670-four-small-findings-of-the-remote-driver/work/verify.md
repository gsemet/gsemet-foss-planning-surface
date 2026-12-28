# CR-670 verification: VERIFIED

Head: f4072470a3c7f4bd59bd46a4ff19b8a1ce2c45fe

UNVERIFIED: C1 every `check` job green at the head (CI run 51506392538 queued, 8 jobs pending; all green at ea66ce2).
UNVERIFIED: C9 the search for the board's keys (not re-run).
open: none

Delta pass on the restack ea66ce2 (base 19ec4d0) to f407247 (base 83f1879). The CI is the Driver's to judge.
No Windows long gate run at this head, by me or in the handoff: see "Long gate" below.
In the outputs, `<scratch>` and `<worktree>` stand for local paths.

## The move (f407247)

`git range-diff 19ec4d0..ea66ce2 83f1879..f407247`: commit 2 is identical (`=`). Commit 1 differs only where the base moved: `seat.py` keeps the base's `import re` beside the CR's `import os`, and `test_help_topics.py` keeps the base's `TOPICS_TOTAL` and comments, with `REFERENCES_TOTAL` going from 729_700 to 730_100.
The new figure is needed and tight: `git ls-tree -r -l` of `skills/chantier/references` sums to 729623 bytes at 83f1879 and 730092 at f407247.
The base's 13 new commits change no line that matches `leases.`, `hms(`, `hm(`, `foreman set`, `T3CODE_THREAD_ID` or `write guard` (`git diff -G... 19ec4d0 83f1879`: empty).

Way out used: the CR changes what these checks cover, and the restack resolved a conflict in one of them, so I ran only these, in the worktree. No suite, fast gate, lint or types.

```text
$ uv run --no-sync --project . python -m pytest -p no:cacheprovider -q --tb=short test_help_topics.py::test_the_cards_stay_within_their_totals test_watcher_line_seat.py::test_foreman_set_records_the_t3code_thread_id test_host_rows.py
43 passed in 14.37s
```

`git status --short` after it: empty.

## C1. Every `check` job green at the head (spec, Gates): UNVERIFIED (f407247)

`gh pr checks 713`, last read before this file: 5 `just check`, 2 `just eval-dry-run`, `just scenario (ubuntu-latest)`, all pending; run 51506392538 queued. Their green is not claimed.
At ea66ce2: `gh run list --commit ea66ce2...` gives run 51498151545 `completed`, `success`; the Driver's note reads the 8 jobs as pass.

## Long gate

Not run by me. `handoff CR-670` at f407247 shows `[ ] long gate passed`, and lease 1 `ended at 04:04`. The pipeline's job is pending (C1).
The Windows local run is owed in a stack by the top CR only. The record has CR-671 (`working`, no PR) and CR-672 above this one; `gh pr list --base <this branch>` is empty, and PR 714 (CR-672) targets `main`. Whether CR-670 is the top that owes it now is for the Driver and the Foreman.

## C2. `foreman set` records this session's thread id on T3 Code, and says so (f407247)

Judged again: the base changed `seat.py`. `verifier/hand.py <worktree> <scratch folder>`: a scratch git repository and config home for each case, the CLI from the head, `CHANTIER_HOST=t3code`, made-up `T3CODE_THREAD_ID=mcp:11111111-2222-3333-4444-555555555555`; the session's own variables dropped.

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

The same id typed: `foreman mcp:... epoch 1` then `next:`, no extra line.
Typed value kept, no extra line, record and event equal to it: own id empty (`local_typed_wrong`); `CHANTIER_VIA_SERVER=1` (`local_typed`); `CHANTIER_HOST=claude` with an own id `uuid-own` (`local_typed`). No `board.json` left by any run.
The `CHANTIER_VIA_SERVER` branch goes beyond the spec's text and agrees with its "through a profile ... records the typed value" (carried from 9972929: `board/cli_run.py` `child_env`, read in code).

## C3. Every lease time the CLI builds says `UTC` (f407247)

Same scratch run:

```text
$ chantier take CR-101 --epoch 1 --batch batch-01
took CR-101 (1 of 2 slots held), lease 1 until 04:21:35 UTC
$ chantier lease CR-101 --batch batch-01
lease 1 of CR-101: live until 04:21:35 UTC (renewed 04:11:35 UTC)
$ chantier take CR-101 --note resume: probe --epoch 1 --batch batch-01
error: CR-101 is held: lease 1 live until 04:21:35 UTC; once the host shows its holder ended, ...
[exit 3]
$ chantier access claim CR-101 --epoch 1 --batch batch-01
claim: refused: CR-101 is held: lease 1 live until 04:21:35 UTC; ...
$ chantier handoff CR-101 --batch batch-01
...
lease 1 of CR-101: live until 04:21:35 UTC (renewed 04:11:35 UTC)
```

The not confirmed, ended, `claim lost` and `holds lease` forms: carried from 9972929: the move changes no lease code or test.

## C4. The new or changed tests fail on the base's code (ea66ce2)

carried from ea66ce2: the CR's tests are unchanged by the move (range-diff), and the base changed no lease, `foreman set` or write-guard line.

`test_live_link.py` over `git archive 19ec4d0`: `1 passed, 16 errors`; at ea66ce2: `17 passed` (`verifier/base_live_link.py`).
The six other changed test files: base `8 failed, 49 passed, 29 errors`; head 9972929 `86 passed`. Errors: the `leased` fixture, `test_leases.py:46`, the take line without `UTC` (read on one; the strings behind it are not each shown to fail). Failures: `test_access.py` (5), `test_lease_commands.py` (1), the host-row test (1), `foreman set[another]` (1).

## C5. The T3 Code host rows say where the write guard runs (f407247)

Judged again: the base changed another row of `t3code.json`.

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

The reading against `hooks/register.tsx` and `docs/proofs/t3code.md`: carried from 9972929: neither changed.

## C6. `status` code is unchanged (f407247)

`git diff --stat 19ec4d0 f407247 -- .../chantier/status .../tests/test_status_index_services.py hooks types`: empty.

## C7. The `status` link test passes unchanged (ea66ce2)

carried from ea66ce2: neither the CR nor the move changes the test or the `status` code (C6). Its pass is the `just check` jobs' at ea66ce2, run 51498151545, `success`. Not run by me.

## C8. Spec items left as they were (f407247)

`git diff --stat 83f1879 f407247`: the same 12 files; no `hooks/`, `types/`, other host's row or `clients/tui/times.py`.

## C9. PR body, finding 4: "a search of the tracked planning files found neither of the running board's keys": UNVERIFIED

carried from 9972929: the move does not touch it.

Not re-run: it means reading the live board's keys. It is the specification's observation of 2026-12-23 (its line 82, narrower: neither key is in the one file the search found besides test data).
