# T3 Code prices the batch, and close refuses an unknown final cost

## Goal

On T3 Code, a batch run by a Foreman is priced, whichever of the two forms of the Foreman's thread
id the record holds. `close` behaves as its rail says on every host: it does not close a batch whose
final cost it cannot price. It says why and what to do. A batch that can never be priced is closed
with one explicit flag, on the user's yes only, and the batch's record says so.

## What was found

Seen in eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03, findings 2 and 3,
`evals/results/real-foreman-2026-12-03-run7.md`). Checked again in the run's batch record, in the
Foreman's own transcript, read-only in T3 Code's store, and in the code at `2bb3153c`.

**The id.** `references/foreman.md` (Start) asks for `foreman set <session id>` and then
`foreman transcript <uuid>`, and points at `host own-session-id`. The `t3code` row
(`references/hosts/t3code.json`) says `$T3CODE_THREAD_ID`, and nothing on its form. That variable
holds `mcp:<uuid>`. The Foreman read it, ran `foreman set mcp:<uuid>`, then ran
`foreman transcript <uuid>` with the prefix cut off: the card asked for a uuid. The CLI usage lines
in `commands/seat.py` say `<uuid>` and `<session-uuid>` too.

**The lookup.** T3 Code's store holds the thread as `mcp:<uuid>` (1 row) and has no row for the bare
id. `T3Store.parts` and `T3Store.thread_of` (`costs/t3code.py`) try the exact thread id, then the
Claude session uuid. Both miss, so `cost` says
`no priced calls in the Foreman transcripts: the Foreman's thread: not in T3 Code's store`. In the
same store, thread ids also exist as a bare `<uuid>`, `mcp:launch:<hex>`,
`import:claudeAgent:<uuid>` and `thread:delegated-task:…`.

**The close.** `final_rows` (`commands/close_archive.py`) refuses a batch it cannot price, except on
T3 Code: it lets `T3Unknown` go up, and `_close_cost` (`commands/closing.py`) turns it into
`Spent: unknown: <cause>`. `close --yes` then closes with `cost_usd` null. CR-537 (`t3-budget`)
built it that way, and `docs/planning-folder.md` says so. This CR reverses that one behaviour.

## What changes

### 1. The id is fixed at its source

- `skills/chantier/references/foreman.md`, the Start line: `foreman transcript <uuid>` becomes
  `foreman transcript <your transcript id>`. The pointer to `$CHANTIER host own-session-id` stays.
- `skills/chantier/references/hosts/t3code.json`, row `own-session-id`: one more sentence in
  `means`. It says that wherever chantier asks for the session id or the transcript id
  (`foreman set`, `foreman transcript`, `seat take`), it is `$T3CODE_THREAD_ID` whole, its `mcp:`
  prefix included, never shortened to the uuid. The other hosts' rows do not change.
- `commands/seat.py`: the two usage texts of `foreman transcript` (`<uuid>`, `<session-uuid>`)
  say `<transcript id>`. `tests/test_rail_refusals.py` expects the first of them and follows.

The CLI does not rewrite or refuse the id it is given: it records what the session passes.

### 2. The cost lookup finds a bare id, by exact match only

`costs/t3code.py`, `T3Store.thread_of` and `T3Store.parts`. The order is:

1. the thread whose id is exactly the recorded id (today);
2. the thread whose Claude session uuid is the recorded id (today);
3. new: when neither matched, the thread whose id is exactly `mcp:` followed by the recorded id.

Step 3 returns what step 1 would return for that thread: all its provider parts, and its
`mcp:`-prefixed id from `thread_of`, so the tasks that thread started (its Drivers) are found.

Nothing else is tried: no `LIKE` on thread ids, no other prefix (`mcp:launch:`, `import:…`,
`thread:…`), no part of an id, no stripping of a recorded prefix. An id that already starts with
`mcp:` is looked up as it is. The store stays opened read-only, with the same two tables.

Every reader of this class gets it: `cost`, `status --refresh`, `pause`, `close`, the budget check,
the Chief of Staff's thread, and the eval audit (`evals/kit/audit.py` reads the store through it).
The record is not rewritten.

### 3. `close` refuses a final cost it cannot price

On every host, with or without `--yes`, when the final cost cannot be priced, `close` exits 2 and
touches nothing. On T3 Code this now includes a steering thread that cannot be read (`T3Unknown`:
thread not in the store, store missing, locked or not as read, transcript gone, another provider).

The refusal names the cause and what to do, in one message of this content:

> `cannot close batch-01: its final cost cannot be priced (<cause>). Nothing was deleted.`
> Fix that cause and run `chantier close` again. Only on the user's yes, close it with its cost
> unknown: `chantier close --unpriced` shows what goes, then `chantier close --unpriced --yes`.

`<cause>` is the pricing error as printed today (for a T3 Code thread, with its `T3Unknown` text).

What is priced and what is not does not change:

- A floor (`at least $x`) is a priced cost: a model with no price, or a Driver's or a worker's
  thread that cannot be read, still closes with no flag.
- The Chief of Staff's session outside the budget never refuses the close.
- A batch that held no CR and that no session ever steered still closes with no flag
  (`never_steered`): there is nothing to price.

### 4. The flag `close --unpriced`

`declare/closing.py` adds `--unpriced` to `close`; `commands/closing.py` and
`commands/close_archive.py` act on it.

- On a batch whose final cost cannot be priced, `close --unpriced` (no `--yes`) is the check: it
  prints what `close` prints, with `Spent: unknown: <cause>` and the Chief of Staff's lines, touches
  nothing, and its last line asks the user, then `chantier close --unpriced --yes`.
- `close --unpriced --yes` closes the batch.
- It passes the pricing refusal and nothing else: a running agent, a CR still held, a batch not
  paused and the other refusals of `close` stand. It goes with `--stopped` when both are needed.
- On a batch that can be priced (a floor included), or that has nothing to price (`never_steered`),
  `--unpriced` is refused (exit 2), with or without `--yes`, nothing touched: the message says the
  flag covers only a batch whose final cost cannot be priced, and to run `close` without it.
- It covers every pricing refusal on every host, those that exist today with no way out included:
  no steering transcript recorded, no priced call, a transcript gone, and on Copilot a failed
  `copilot-session-usage` run or a call with no price.

**Recorded in the batch.** `batch-NN.json` keeps `cost_usd: null` and `cost_cause`, and gains
`closed_unpriced: {"cause": …, "declared": <the close time>}`, present only when the flag was used.
`batch-NN.md` gets one line under Cost that says the batch was closed with its final cost unknown
on the user's word, with the cause. `close --unpriced --yes` prints it too. `cost_receipt` is the
unread receipt (`unread_receipt`): `unknown` with the cause, never `$0.00`.

**No path or id in what is kept or published.** The record and `batch-NN.md` are published with the
planning folder. Several pricing errors outside T3 Code hold a transcript's full path (the home
folder, the user name) and a session id, and the Copilot ones hold a session id or the helper's last
output line. The cause that goes into the record, `batch-NN.md` and the `Spent:` lines names what
failed and whose transcript it was, with no path, no session or thread id and no helper output
(for example `the Foreman transcript is not found`). The same holds, on an unpriced close, for the
cause of the Chief of Staff's session in those lines and in `cost_receipt`. The refusal printed to
the session keeps the full text. T3 Code's own causes (`T3Unknown`) already hold neither.

### 5. Cards, docs and scorecard

- `skills/chantier/references/topics/batch-close.md`: when `close` refuses because the cost cannot
  be priced, tell the user the cause and what can be done. `--unpriced` only on the user's yes to
  closing with the cost unknown: run `close --unpriced`, show the same bilan, ask, then
  `close --unpriced --yes`. A yes to "close the batch" given before the refusal is not that yes.
  Never `--unpriced` unasked.
- `docs/planning-folder.md`: the sentence saying that on T3 Code an unreadable steering thread shows
  `Spent: unknown` and closes becomes false; replace it with the refusal and the flag.
- `docs/use-cases.md`, `docs/use-cases-direct.md`, `docs/use-cases-foreman.md`: where they say
  `close` deletes nothing it cannot price, add the exception (on your yes, with the cost recorded as
  unknown).
- `evals/SCORECARD.md`, row C14: "refused when it cannot", unless `--unpriced` on the user's word.
- The docstrings and the `close` help that describe the old behaviour (`commands/closing.py`,
  `commands/close_archive.py`, `history.py`, `declare/closing.py`).

## Which hosts measure the cost (from the code)

| Host | Final cost | Way to close when it cannot be priced |
| --- | --- | --- |
| Claude Code | measured from the transcripts | `--unpriced` |
| Copilot | measured by `copilot-session-usage` | `--unpriced` |
| T3 Code, steering thread on the Claude provider | measured through T3 Code's store | `--unpriced` |
| T3 Code, steering thread on another provider | never measured: no transcript chantier reads | `--unpriced` |

No host is unmeasured as a whole. The one case that can never be priced by design is the last row.
It closes today with no flag; after this CR it takes `--unpriced`, like the others.

## The decisions of `02-answers.md`

- **Q1** (findings 2 and 3; prove the cause first): "What was found"; sections 1 to 4.
- **Q2** (fixed at its source, and the lookup matches a bare id to the `mcp:` thread, exact match
  only; nothing else guessed; the store read-only): sections 1 and 2.
- **Q3** (refused when it cannot price, naming why and what to do; one explicit flag, on the user's
  yes, recorded in the batch; a floor is a priced cost): sections 3 and 4.
- **Q4** (hosts not measured keep a way to close, stated from the code): the table above.
- **Destination:** the running batch-33. **Spec critic:** yes.

## Out of scope

- The other findings of run 7. Finding 7 (the Foreman's watcher ended at once) fits the same bare
  id, since the watcher compares the recorded transcript with `$T3CODE_THREAD_ID`; section 1 removes
  the source, but nothing here changes the watcher or proves the finding closed.
- Any matching of ids outside T3 Code's store lookup (watcher keys, `msg` audience, the direct-mode
  switch).
- Rewriting run 7's closed record, or any closed batch.
- Pricing providers other than Claude; a Driver's tie to its CR.
- `pause`, `status --refresh` and the budget checks: no new rule.
- Anything written in T3 Code's store or folder.
- The lifecycle diagram (`docs/batch-lifecycle.svg`): "refused … or nothing can be priced" stays
  true without the flag.

## Evidence

Tests go in the existing files (`tests/test_cost_t3code.py` with `t3_world.py`,
`tests/test_t3code_host.py`, `tests/test_open_empty_batch.py`, `tests/test_rail_refusals.py`),
parametrized, on made-up ids.

1. **Lookup.** The store holds `mcp:<id>` and the record holds `<id>`: `cost` prints the same figure
   as with the full id recorded, and a task that thread started is counted. The store holds only
   `mcp:launch:<id>`, another prefix, or an id that merely contains `<id>`: still
   `not in T3 Code's store`. An exact thread id or Claude session uuid still wins over step 3.
2. **Refusal.** A T3 Code batch with an unreadable steering thread: `close` and `close --yes` exit 2
   with the cause and both commands of section 3, and the batch's files and CR folders are as before.
3. **Flag.** On that batch, `close --unpriced` writes nothing; `close --unpriced --yes` closes it,
   with `cost_usd` null, `cost_cause`, `closed_unpriced` and the line in `batch-NN.md`. On a priced
   batch and on a floor, `--unpriced` is refused and `close` without it passes. On a batch never
   steered, `--unpriced` is refused. With an agent still running, `--unpriced` does not pass it.
4. **Claude Code.** A batch with no steering transcript, and one whose recorded transcript is gone:
   refused without the flag, closed with it; neither `batch-NN.json` nor `batch-NN.md` holds the
   projects folder's path or the session id.
5. **Tests that become false are rewritten:**
   `test_close_of_an_unread_t3_steering_thread_keeps_a_null_and_the_cause`, the T3 close in
   `test_t3code_host.py` that closes with the store gone, and the `close` refusals in
   `scenario/run_scenario.py` and `scenario/README.md` that need the new text or case.
6. **Shipped files at the head.** A check reads `references/foreman.md` and
   `references/hosts/t3code.json` from the checkout under test: no `foreman transcript <uuid>`, and
   the row says the `mcp:` prefix is kept. The card tests (`test_card_homes.py`, `test_brief.py`,
   `test_host_rows.py`) pass.
7. **The real store.** On the user's machine, read-only: the bare form of run 7's Foreman id resolves
   through the new lookup to the Claude session of its `mcp:` thread, and that transcript is priced
   if it is still on disk. If the thread or the transcript is gone, the PR's Known gaps say so. The
   PR quotes no thread id, session uuid, user name or home folder.
8. `just check` on Linux, macOS and Windows; `just eval-dry-run` (CLI `src/` changes); the long gate
   `scenario` at the PR's head.

## Questions for the Chief of Staff

Each has the cautious default written above.

1. **A T3 Code steering thread on another provider** can never be priced. Today it closes with no
   flag. Default: it now needs `--unpriced` and the user's yes, like every unpriced close. The other
   reading of Q4 is that it keeps closing with no flag.
2. **`--unpriced` on a batch that can be priced.** Default: refused, as `--stopped` is for an agent
   that is not running, so the flag cannot throw away a figure.
3. **A bare id still recorded by mistake.** Q2 fixes the card and the row, and the cost lookup only:
   the Foreman's watcher and `msg` delivery would still not match it. Default: `foreman transcript`
   does not refuse or rewrite it in this CR.
