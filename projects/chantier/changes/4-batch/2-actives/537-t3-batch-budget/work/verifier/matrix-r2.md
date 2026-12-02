# CR-537 matrix probe, round 2

Head: 4fdc959c88b6367f26a103cc9c9c91e8165c3b98

Matrix probe of the committed worktree (not pushed), the spec's "Host and default matrix". Every
command ran with the worktree's code (`uv run --no-sync --project <worktree> chantier ...`) unless it
says "base code": the main checkout at 5776b30, whose cost code (`commands/cost/`, `costs/`) has no
diff from the CR's base fd348eb (`git diff --stat fd348eb2 5776b305 -- .../commands/cost .../costs`:
empty). Real reads of this machine's T3 Code store are read-only (`open_store`:
`sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True, ...)`, `costs/t3code.py`); nothing
was written into T3 Code's folder. The scratch projects were under `<CR folder>/work/scratch/`
(each its own `git init`), removed at the end. Session uuids, thread ids, the home folder and the
user name are left out or replaced by `<id>`; the outputs were checked for them (a grep for uuid
shapes and the user name: 0 matches).

Short checks at 4fdc959:

```
uv run --no-sync --project . pytest tests/test_cost_t3code.py tests/test_t3code_host.py tests/test_cost_copilot.py tests/test_cost_reading.py tests/test_cost_receipt.py tests/test_cost_switch.py tests/test_costs.py -q
76 passed in 42.78s
git diff --quiet origin/main...HEAD -- tests/test_costs.py tests/test_cost_reading.py tests/test_cost_receipt.py tests/test_cost_switch.py tests/test_cost_copilot.py tests/cost_world.py
-> unchanged by the CR (they pass at 4fdc959 as written before it)
```

## Cell 1: Claude Code, unchanged — PASS (4fdc959)

A Claude-recorded batch (scratch `twin1`: a copy of the live batch-33 record with `host: claude` and
each steering T3 thread id replaced by its Claude session uuid read from T3's store; one Foreman
session, the Chief of Staff's Claude session). Same command, base code vs head code, outputs
compared byte for byte:

```
cd <scratch>/twin1; for a in "" "--by cr" "--summary" "--explain": base `chantier cost $a` vs head `chantier cost $a`, cmp
cost : IDENTICAL (6 lines)          exit 0 / 0
cost --by cr: IDENTICAL (5 lines)   exit 0 / 0
cost --summary: IDENTICAL (8 lines) exit 0 / 0
cost --explain: IDENTICAL (9 lines) exit 0 / 0
head output (cost --explain):
batch-33: $10.510 over 350 model calls
Foreman: $10.510 (350 calls, 100%)
Chief of Staff, steering the batch (outside the budget): $5.07 since the batch opened (173 calls)
Chief of Staff, grill and specifications with the user (outside the budget): $9.18 since the batch opened (244 calls, 0 spec-writers, 0 spec critics)
Chief of Staff, whole session: $32.35, context 203,546 tokens; not counted: 4 compactions since the batch opened, which leave no record (about $0.12 each)
```

## Cell 2: Copilot, unchanged — PASS (4fdc959)

Scratch `copilot`: the record with `host: copilot` and the Foreman set to a real Copilot session of
this machine (`~/.copilot/session-state`). Base vs head:

```
cd <scratch>/copilot; base `chantier cost --explain` exit=4; head `chantier cost --explain` exit=4; cmp -> IDENTICAL
error: copilot-session-usage found no priced call for session <id>
```

This machine's Copilot sessions hold no priced call, so the priced Copilot path is shown by
`tests/test_cost_copilot.py`, unchanged by the CR and passing at 4fdc959 (above).

## Cell 3: T3 Code, thread on the Claude provider — FAIL (4fdc959)

Real read-only run on this machine's T3 store, the live batch-33 recorded on `t3code`:

```
chantier --project <planning>/projects/chantier cost --batch batch-33 --explain
batch-33: $152.415 over 3923 model calls
Foreman: $11.854 (374 calls, 8%)
Driver T3 Code task: $32.823 (1202 calls, 22%)
Worker chantier:coder: $52.339 (1034 calls, 34%)
...
Orchestration (steering + Drivers): not measured (no parent link on this host)
Chief of Staff, steering the batch (outside the budget): $5.07 since the batch opened (173 calls)
Chief of Staff, grill and specifications with the user (outside the budget): $9.18 since the batch opened (244 calls, 0 spec-writers, 0 spec critics)
Chief of Staff, whole session: at least $32.35, context 203,546 tokens; compactions: not measured on this host; unknown: ...antigravity...
On T3 Code: only the threads of the Claude provider are read; ...
exit=0
```

Claude threads are priced from their Claude transcripts (cost, `--by cr`, `--explain` all exit 0;
per-CR lines with Driver context).

Same dollars as the Claude path on the same transcript:

- Chief of Staff: equal to the cent. T3 path `$5.07 / $9.18 / at least $32.35` (the `at least`
  for the antigravity part); Claude path on the same Claude session (twin, base and head code):
  `$5.07 / $9.18 / $32.35`.
- Foreman: NOT equal. The batch records two Foreman T3 threads; both resolve, in T3's store, to
  one and the same Claude session (one transcript file). The T3 path reads that file once per
  thread, and the second thread's window starts at the batch's opening (`steering_windows` gives a
  Foreman's first stint `since = created`), so the first stint is counted twice. Captured back to
  back:

```
T3 path (head, live batch-33, host t3code): chantier cost
Foreman: $11.964 (379 calls, 8%)
Claude path (base code, the one Claude session, host claude): chantier cost   [scratch twin1]
Foreman: $10.510 (350 calls, 100%)
each T3 Foreman thread's window priced on its shared transcript (head's steering_windows + session_costs):
foreman thread 0: windows 1, open from batch start: True, open end: False; main row $1.454 29 calls
foreman thread 1: windows 1, open from batch start: True, open end: True; main row $10.510 350 calls
distinct Claude sessions of the 2 Foreman threads: 1
```

$11.964 = $10.510 + $1.454: the T3 path overstates the Foreman line, and the batch's spend and
budget figure, by the first stint ($1.454, 29 calls) whenever two recorded steering threads share
one Claude session, as here. (A Claude-recorded record carrying the same uuid twice is itself
counted twice by the base code, $20.800 / 690 calls, so that is not the reference; the transcript's
true spend since the batch opened is the single-session figure.) Not the same dollars to the cent.

## Cell 4: T3 Code, thread on another provider (antigravity) — PASS (4fdc959)

Real: the live Chief of Staff's T3 thread has an `antigravity` part and a `claudeAgent` part
(providers read from the store: `['antigravity', 'claudeAgent']`). The real run above prints
`Chief of Staff, whole session: at least $32.35, ...; unknown: the Chief of Staff's thread: provider antigravity: no transcript chantier reads`:
a floor with the cause, no $0.00. A Driver thread wholly on antigravity (prepared world,
`tests/test_cost_t3code.py::test_a_driver_thread_not_priced_makes_the_spend_a_floor_with_its_cause[_antigravity]`,
passed at 4fdc959): batch `at least $...` with `unknown: a Driver's thread: provider antigravity: no transcript`,
and the CR's line `CR-...: unknown (`, never $0.00.

## Cell 5: T3 Code, store missing, locked or changed — PASS (4fdc959)

Scratch `t3nop` (a copy of the live record, host t3code), `CHANTIER_T3CODE_DATA` aimed at prepared
stores in the scratch folder (written with `tests/t3_world.py`'s `write_store`):

```
missing: chantier cost
error: no priced calls in the Foreman transcripts: T3 Code's store is not found (T3 Code's user data folder, or CHANTIER_T3CODE_DATA)
exit=4
changed (no column provider): chantier cost
error: no priced calls in the Foreman transcripts: T3 Code's store is not as chantier reads it: no column provider in orchestration_v2_projection_provider_threads
exit=4
not a database: chantier cost
error: no priced calls in the Foreman transcripts: T3 Code's store cannot be read: DatabaseError: file is not a database
exit=4
locked (another connection holds BEGIN EXCLUSIVE): chantier cost
error: no priced calls in the Foreman transcripts: T3 Code's store is locked
exit=4
missing: chantier status --refresh
spend not updated: no priced calls in the Foreman transcripts: T3 Code's store is not found (T3 Code's user data folder, or CHANTIER_T3CODE_DATA)
```

Each a refusal with its cause on one line, no id. Exit 4 (EXIT_EXTERNAL), where the spec's section 2
says exit 2: already noted for Known gaps by the round-1 Inspector; not a matrix cell.

## Cell 6: `prices:` none set — PASS (4fdc959)

The live project sets no `prices:` (batch record `prices`: none) and the real run above prices
every Claude model with the built-in table (cell 3's output, no `has no price` line). A model not in
the table is counted unpriced and named: prepared world,
`test_a_driver_thread_not_priced_makes_the_spend_a_floor_with_its_cause[_unpriced]` (passed at
4fdc959): `3 calls of claude-made-up-9 not priced` and
`claude-made-up-9 has no price: add it under prices: in chantier.yaml`. This machine's real
transcripts hold no model outside the table, so this half has no real-store run.

## Cell 7: `prices:` set — PASS (4fdc959)

Two scratch copies of the live record (host t3code), read against the real store, the second with a
root `chantier.yaml` giving `claude-sonnet-5-5` a price of 1 per million for each of the five token
kinds:

```
no prices: chantier cost                    with prices: chantier cost
Foreman: $11.964 (379 calls)                Foreman: $62.684 (379 calls)
Driver T3 Code task: $33.230 (1211 calls)   Driver T3 Code task: $147.997 (1212 calls)
Worker chantier:coder: $53.591 (1067 calls) Worker chantier:coder: $53.591 (1067 calls)
Worker chantier:investigator: $1.510        Worker chantier:investigator: $1.510
Chief of Staff, steering: $5.07             Chief of Staff, steering: $26.36
```

The Sonnet-only lines (Foreman, Chief of Staff) take the project's price; the Opus-only lines
(coder, investigator) keep the built-in one: the project's entry ranks above the built-in table on
T3 Code, as on Claude Code.

## Result

NOT VERIFIED: cell 3 fails (the Foreman's shared Claude session is counted twice on T3 Code:
$11.964 against $10.510 on the Claude path for the same transcript). All other cells pass.
