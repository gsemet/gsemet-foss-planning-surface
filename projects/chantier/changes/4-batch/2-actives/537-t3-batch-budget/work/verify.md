# CR-537 verification

Head: a7c63f96fc3a3d4ed9ebe3dccf9e9c159dc73df0

PR https://github.com/gsemet/chantier/pull/519, head `a7c63f96fc3a3d4ed9ebe3dccf9e9c159dc73df0`
(`gh pr view 519 --json headRefOid` and `git rev-parse HEAD` in the worktree: equal). Every command
ran at that head: "head code" is `uv run --no-sync --project <worktree> chantier ...`; "base code"
is the main checkout at 5776b30, whose cost code has no diff from the CR's base fd348eb
(`git diff --stat fd348eb2 HEAD -- .../costs .../commands/cost` in the main checkout: empty). Real
reads of T3 Code's store were read-only (`costs/t3code.py` `open_store`: `mode=ro`; my own twin
builder also opened it `?mode=ro`); nothing was written into T3 Code's folder. Scratch projects
were under `<CR folder>/work/scratch/` (each its own `git init`) and removed at the end. No thread
id, session uuid, home folder or user name is quoted below (outputs grepped for uuid shapes, the
user name and `mcp:launch`: 0 matches in `verifier/evidence/`). Probe scripts:
`verifier/probe/twin.py`, `refusals.py`, `probe_close.py`.

## Gates

- CI at a7c63f9 (`gh pr view 519 --json statusCheckRollup`): `just check (ubuntu-latest): SUCCESS;
  just check (macos-latest): SUCCESS; just check (windows-latest): SUCCESS; just scenario
  (ubuntu-latest): SUCCESS; just eval-dry-run (ubuntu-latest): SUCCESS`.
- Long gate: waived for this CR (O-11, stack; validated by CR-548), so no `chantier gate` run here.
- Local (Driver, events.jsonl): `before first push at a7c63f9: just check: pass`, `just
  eval-dry-run: pass (26 of 26)`; `round 3 inspector APPROVE at head a7c63f96...`.

## Claim 0: the CR's tests pass at the head — PASS (a7c63f9)

```
uv run --locked --group dev pytest -q tests/test_cost_t3code.py tests/test_t3code_host.py
27 passed in 43.13s
(-n auto -rA: 20 cases of test_cost_t3code.py, among them test_two_foreman_threads_on_one_claude_session_price_it_once,
 test_two_chief_threads_on_one_claude_session_count_both_windows_once, the store missing/junk/locked/no_column cases,
 the antigravity/gone/not_stored/unpriced Driver cases, status --refresh x2, the unreadable-store budget cases x3,
 close x2, the old-words guards x2; 7 of test_t3code_host.py, test_t3code_board_griller_refuses_cleanly included: 27 passed in 16.21s)
uv run --locked --group dev pytest -q -n auto tests/test_costs.py test_cost_reading.py test_cost_receipt.py test_cost_switch.py test_cost_copilot.py
51 passed in 79.53s
git diff --quiet origin/main...HEAD -- <those five files> tests/cost_world.py   -> exit 0 (unchanged by the CR)
```

## Claim 1: real `cost` on the live batch-33 (t3code) prints a figure; the Foreman equals the Claude path to the cent — PASS (a7c63f9)

Real read-only run, head code, live record (host t3code), saved in
`verifier/evidence/t3-live-cost-explain-a7c63f9.txt`:

```
chantier --project <planning>/projects/chantier cost --batch batch-33 --explain   exit=0
batch-33: at least $179.173 over 4650 priced model calls; unknown: a worker's thread: its Claude transcript is gone
Foreman: $11.362 (387 calls, share not measured)
Driver T3 Code task: $37.702 (1394 calls, share not measured)
Worker chantier:coder: $63.344 (1261 calls, share not measured)
...
Orchestration (steering + Drivers): not measured (no parent link on this host)
Chief of Staff, steering the batch (outside the budget): $5.44 since the batch opened (187 calls)
Chief of Staff, whole session: at least $32.72, ...; compactions: not measured on this host; unknown: the Chief of Staff's thread: provider antigravity: no transcript chantier reads
On T3 Code: only the threads of the Claude provider are read; ...
```

(The transient `unknown: a worker's thread: its Claude transcript is gone` was gone on the next run a
minute later: a just-started worker; shown as a floor, not $0.00.)

Reference: `twin.py` maps the live record's T3 steering threads to their Claude sessions with its own
read-only sqlite3 query (not the CR's reader): `foreman threads: 2 distinct Claude sessions: 1`,
`chief threads: 1 Claude parts: 1`, and writes a Claude-recorded twin (host claude, the one
session). Run back to back, twice:

```
== run 1 base/claude twin       Foreman: $11.362 (387 calls, 100%)   CoS steering $5.44 (187) / grill $9.18 (244) / whole $32.72
== run 1 head/t3code live       Foreman: $11.362 (387 calls, 6%)     CoS steering $5.44 (187) / grill $9.18 (244) / whole at least $32.72 (+ antigravity unknown)
== run 1 head/claude twin       Foreman: $11.362 (387 calls, 100%)
== run 2 (same three)           Foreman: $11.362 / $11.362 / $11.362, 387 calls each
```

Equal to the cent and to the call: the double-counted first stint of 4fdc959 ($11.964 vs $10.510 in
`verifier/matrix-r2.md`) is gone.

Claude Code unchanged: base vs head on the twin, byte for byte (`verifier/evidence/base-*.txt`,
`head-*.txt`):

```
cost : IDENTICAL (6 lines) exit 0/0
cost --by cr: IDENTICAL (5 lines) exit 0/0
cost --summary: IDENTICAL (8 lines) exit 0/0
cost --explain: IDENTICAL (9 lines) exit 0/0
```

Copilot unchanged: twin with host copilot and a real Copilot session of this machine as Foreman:

```
copilot cost : IDENTICAL exit 4/4
copilot cost --explain: IDENTICAL exit 4/4
error: copilot-session-usage found no priced call for session <id>
```

(this machine's Copilot sessions hold no priced call; the priced Copilot path is
`tests/test_cost_copilot.py`, unchanged and passing above.)

## Claim 2: a thread on another provider reads `unknown` with its cause, never $0.00 — PASS (a7c63f9)

Real: the live Chief of Staff thread has an antigravity part (claim 1's run):
`Chief of Staff, whole session: at least $32.72, ...; unknown: the Chief of Staff's thread: provider antigravity: no transcript chantier reads`.
Prepared (Driver wholly on antigravity):
`test_a_driver_thread_not_priced_makes_the_spend_a_floor_with_its_cause[_antigravity-unknown: a Driver's thread: provider antigravity: no transcript]` PASSED.

## Claim 3: `status --refresh` records spent_usd; budget check reads it; unreadable store prints `spend not refreshed: …; budget checked on …` — PASS (a7c63f9)

Scratch copy of the live record (host t3code), `budget_usd` set on the copy only (never the live
record), real store, head code:

```
chantier status --refresh --batch batch-33        exit=0
... budget $181.33 of $1000 ...
record: spent_usd 181.3338 spent_at 2026-12-02T03:25:06Z budget 1000.0 unpriced {}; CR-537 cost_usd 16.9073, CR-524 (no Driver) None
budget set to 50 on the copy: chantier round CR-539 --note probe --lease 1     exit=5
error: budget spent: $181.47 of $50.0; only the user raises it (`order budget`)
```

Store made unreadable (`CHANTIER_T3CODE_DATA` aimed at a missing folder; in-project scratch copy,
budget 1000):

```
chantier status --refresh --batch batch-33        exit=4
spend not updated: no priced calls in the Foreman transcripts: T3 Code's store is not found (T3 Code's user data folder, or CHANTIER_T3CODE_DATA)
chantier round CR-539 --note probe --lease 1      exit=0
spend not refreshed: no priced calls in the Foreman transcripts: T3 Code's store is not found (T3 Code's user data folder, or CHANTIER_T3CODE_DATA); budget checked on $181.53 (0 min old)
record after: spent_usd 181.5311 (unchanged, the last recorded figure)
```

The locked and junk variants: `test_an_unreadable_t3_store_checks_the_budget_on_the_last_recorded_figure[None-locked / _junk / _no_store]` PASSED.

## Claim 4: `close` on a prepared t3code batch: summary lines, receipt, cost_usd; no old text left — PASS (a7c63f9)

`probe_close.py` on the tests' prepared t3code world (made-up ids), `close --yes`:

```
steering readable: exit=0
final cost, up to now (nothing runs):
Total: $0.13, no budget
Foreman $0.07 (50%), Drivers $0.06 (50%), workers $0.00 (0%)
Most: CR-101 at least $0.04, agents not tied to a CR $0.03, CR-102 unknown
...
cost_usd: 0.1302 | cost_cause: None | cost_receipt keys: ['drivers', 'models', 'outside', 'split', 'steering']
steering thread gone from the store: exit=0
Spent: unknown: the Foreman's thread: not in T3 Code's store
cost_usd: None | cost_cause: the Foreman's thread: not in T3 Code's store
cost_receipt: {"steering": {"usd": null, ..., "none": "the Foreman's thread: not in T3 Code's store"}, ..., "unknown": ["the Foreman's thread: not in T3 Code's store"]}
```

Old text at the head:

```
git grep -n "not measured on T3 Code yet" a7c63f96 -- skills docs
a7c63f96:skills/chantier/scripts/cli/tests/test_cost_t3code.py:313: assert "not measured on T3 Code yet" not in ...   (the guard itself, only)
git grep -n "prices: not used on T3 Code" a7c63f96 -- skills docs     -> exit 1 (none)
docs/hosts.md:48: "...another provider is shown as unknown; the headless board Griller is not implemented on T3 Code yet."
```

## Claim 5: store missing / locked / changed refusals on one line; `prices:` set and unset — PASS (a7c63f9)

`refusals.py`, head code, scratch t3code copy, prepared stores (made-up ids) in the scratch folder:

```
missing: chantier cost -> exit=4
error: no priced calls in the Foreman transcripts: T3 Code's store is not found (T3 Code's user data folder, or CHANTIER_T3CODE_DATA)
changed: chantier cost -> exit=4
error: no priced calls in the Foreman transcripts: T3 Code's store is not as chantier reads it: no column provider in orchestration_v2_projection_provider_threads
not a database: chantier cost -> exit=4
error: no priced calls in the Foreman transcripts: T3 Code's store cannot be read: DatabaseError: file is not a database
locked: chantier cost -> exit=4
error: no priced calls in the Foreman transcripts: T3 Code's store is locked
```

Exit 4 where the spec wrote 2: in the PR's Known gaps (first bullet).

`prices:` on the real store (scratch copy; `verifier/evidence/p0.txt`, `p1.txt`), the second with a
root `chantier.yaml` giving `claude-sonnet-5-5` 1 $/MTok for each token kind:

```
no prices:                                    prices set:
batch-33: $182.030 over 4729 model calls      batch-33: $420.650 over 4729 model calls
Foreman: $11.362 (387 calls)                  Foreman: $64.752 (387 calls)
Worker chantier:coder: $63.344 (1261 calls)   Worker chantier:coder: $65.569 (1261 calls)
Chief of Staff, steering: $5.44 (187 calls)   Chief of Staff, steering: $29.29 (187 calls)
```

The project's entry ranks above the built-in table on T3 Code. A model with no price:
`test_a_driver_thread_not_priced_makes_the_spend_a_floor_with_its_cause[_unpriced-3 calls of claude-made-up-9 not priced]` PASSED (hint `claude-made-up-9 has no price: add it under prices: in chantier.yaml`).

## Claim 6: the PR description — PASS (a7c63f9)

`gh pr view 519 --json body`: renders (sections, mermaid, the Details fold); consistent with the
20-file diff (`git diff --stat origin/main...HEAD`): reader, t3rows, sessions, closing/close_archive,
playbook line, docs and the one AGENTS.md clause all named; "byte-identical" for Claude Code proven
in claim 1; "Review: approved at a7c63f9" matches events.jsonl (`round 3 inspector APPROVE at head
a7c63f96...`); Known gaps names exit 4 vs 2, the untested task-thread-on-a-priced-session
under-count, other providers, the web Costs page, orchestration, the waived long gate. No id, uuid,
home folder or user name (grep: only the generic `~/.t3/userdata`). No image. Remark, not a
failure: "the first manager stint is priced once: `$10.743 (360 calls)`" quotes the whole Foreman
line at an earlier moment of the live batch (it grows); the claim it supports, equality with the
Claude path, holds at $11.362 / 387 calls (claim 1). The unchecked "CI green" box is stale-safe
(CI is green at the head).

VERIFIED
