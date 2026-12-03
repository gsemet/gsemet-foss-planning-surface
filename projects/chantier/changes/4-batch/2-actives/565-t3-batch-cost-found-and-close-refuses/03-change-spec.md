# T3 Code prices the batch, and close refuses an unknown final cost

## Goal

On T3 Code, a batch run by a Foreman is priced, even when the record holds the Foreman's thread id
without its `mcp:` prefix. `close` behaves as its rail says on every host: it does not close a batch
whose final cost it cannot price. It says why and what to do. A batch that can never be priced is
closed with one explicit flag, on the user's yes only, the batch's record says so, and no page then
shows a cost as final.

## What was found

Seen in eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03, findings 2 and 3,
`evals/results/real-foreman-2026-12-03-run7.md`). The run's commands ran a cached `uvx` build of
`55ae4bba` (built 2026-12-02T15:59Z); only its cards were read at `36f7d4b`. What follows was checked
in the run's batch record, in the Foreman's own transcript, read-only in T3 Code's store, and in the
current code (`0abd6260`).

**The id.** `references/foreman.md` (Start) asks for `foreman set <session id>` and then
`foreman transcript <uuid>`, and points at `host own-session-id`. The `t3code` row
(`references/hosts/t3code.json`) says `$T3CODE_THREAD_ID`, with nothing on its form. In run 7 that
variable held `mcp:<uuid>`. The Foreman ran `foreman set mcp:<uuid>`, then `foreman transcript
<uuid>` with the prefix cut off: the card asked for a uuid. The usage texts of `foreman transcript`
in `commands/seat.py` say `<uuid>` and `<session-uuid>` too.

**The lookup.** T3 Code's store holds the thread as `mcp:<uuid>` and has no row for the bare id.
`T3Store.parts` and `T3Store.thread_of` (`costs/t3code.py`) try the exact thread id, then the Claude
session uuid. Both miss, so `cost` says
`no priced calls in the Foreman transcripts: the Foreman's thread: not in T3 Code's store`. Not
every thread id has a prefix: the same store holds bare `<uuid>` ids beside `mcp:<uuid>`,
`mcp:launch:<hex>`, `import:claudeAgent:<uuid>` and `thread:delegated-task:…`.

**The close.** `final_rows` (`commands/close_archive.py`) refuses a batch it cannot price, except on
T3 Code: it lets `T3Unknown` go up, and `_close_cost` (`commands/closing.py`) turns it into
`Spent: unknown: <cause>`. `close --yes` then closes with `cost_usd` null. CR-537 (`t3-budget`)
built it that way, and `docs/planning-folder.md` and `docs/use-cases.md` say so. This CR reverses
that one behaviour.

## What changes

### 1. The id is asked for whole

- `skills/chantier/references/foreman.md`, the Start line: `foreman transcript <uuid>` becomes
  `foreman transcript <your transcript id>`. The pointer to `$CHANTIER host own-session-id` stays.
- `skills/chantier/references/hosts/t3code.json`, row `own-session-id`: one more sentence in
  `means`. It says that wherever chantier asks for the session id or the transcript id
  (`foreman set`, `foreman transcript`, `seat take`), it is `$T3CODE_THREAD_ID` exactly as the
  variable prints it, any prefix such as `mcp:` kept, never shortened and never added to. The
  sentence does not say that every id has a prefix. The other hosts' rows do not change.
- `commands/seat.py`: the placeholders of the two usage texts of `foreman transcript` (`<uuid>`,
  `<session-uuid>`) become `<transcript id>`. `tests/test_rail_refusals.py` expects the first of
  them and follows.

This CR does not change what `foreman transcript` records or refuses. The CR
`watcher-lines-start-a-watcher`, chained after this one (`order after`), does: it records the
session's own id whole when it is given a bare part of it. That CR also owns run 7's finding 7.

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
One recorded steering thread that cannot be read is enough, a replaced Foreman's included, as
`steering_reads` judges today. A T3 Code steering thread on a provider other than Claude can never
be priced, so its close always takes the flag of section 4.

The refusal names the cause and what to do, in one message of this content:

> `cannot close batch-01: its final cost cannot be priced (<cause>). Nothing was deleted.`
> Fix that cause and run `chantier close` again. Only on the user's yes, close it with its cost
> unknown: `chantier close --unpriced` shows what goes, then `chantier close --unpriced --yes`.

`<cause>` is the pricing error as printed today (for a T3 Code thread, with its `T3Unknown` text).

What is priced and what is not does not change:

- A floor (`at least $x`) is a priced cost: some calls of a model with no price, or a Driver's or a
  worker's thread that cannot be read, still closes with no flag. A batch with no priced call at all
  is not a floor: it is refused, as today.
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
folder, the user name) or a session id, and a Copilot one can hold the helper's last output line.
The cause that goes into the record, `batch-NN.md` and the `Spent:` lines names what failed and
whose transcript it was, with no path, no session or thread id and no helper output (for example
`the Foreman transcript is not found`). The same holds, on an unpriced close, for the cause of the
Chief of Staff's session in those lines and in `cost_receipt`. The refusal printed to the session
keeps the full text. T3 Code's own causes (`T3Unknown`) already hold neither.

### 5. The archived CR pages after an unpriced close

At `close`, `write_final_pages` (`status/write.py`) writes each CR's last `STATUS.md` and
`STATUS.json` as final: `final_cost` is true and `cr_markdown` (`status/markdown.py`) shows the
figure with no `so far`. With no final price, that figure is only the last one a heartbeat or a
pause recorded.

After `close --unpriced --yes`, every page that `close` writes this way:

- shows the last recorded cost figure (with `at least` when it was a floor), marked as the last one
  recorded and not final, the final cost being unknown; never the final form;
- says the final cost is unknown when no figure was ever recorded, in place of `No figure yet.`;
- has `final_cost: false` in `STATUS.json`, beside a new field `final_cost_unknown: true`
  (`status/views.py`, `cr_view`).

The pages of a priced close, a floor included, do not change. The CR board pane shows neither
field, so no pane screenshot is owed.

### 6. Cards, docs and scorecard

- `skills/chantier/references/topics/batch-close.md`: when `close` refuses because the cost cannot
  be priced, tell the user the cause and what can be done. `--unpriced` only on the user's yes to
  closing with the cost unknown: run `close --unpriced`, show the same bilan, ask, then
  `close --unpriced --yes`. A yes to "close the batch" given before the refusal is not that yes.
  Never `--unpriced` unasked.
- `docs/use-cases.md`: the sentence "On T3 Code, a steering thread `close` cannot read closes the
  batch with `Spent: unknown: <cause>`." is removed or replaced by the refusal and the flag. The
  sentence before it (`close` deletes nothing it cannot price) gets the exception: on your yes, with
  the cost recorded as unknown.
- `docs/use-cases-direct.md` and `docs/use-cases-foreman.md`: the same exception where they say
  that `close` needs a recorded steering transcript or refuses without one.
- `docs/planning-folder.md`: the sentence saying that on T3 Code an unreadable steering thread shows
  `Spent: unknown` and closes becomes false; replace it with the refusal and the flag.
- `docs/costs.md`, where it describes what `close` keeps in the record: `closed_unpriced`.
- `evals/SCORECARD.md`, row C14: "refused when it cannot", unless `--unpriced` on the user's word.
- The docstrings and the `close` help that describe the old behaviour (`commands/closing.py`,
  `commands/close_archive.py`, `history.py`, `declare/closing.py`, `status/write.py`).

## Which hosts measure the cost (from the code)

| Host | Final cost | Way to close when it cannot be priced |
| --- | --- | --- |
| Claude Code | measured from the transcripts | `--unpriced` |
| Copilot | measured by `copilot-session-usage` | `--unpriced` |
| T3 Code, steering thread on the Claude provider | measured through T3 Code's store | `--unpriced` |
| T3 Code, steering thread on another provider | never measured: no transcript chantier reads | `--unpriced` |

No host is unmeasured as a whole. The one case that can never be priced by design is the last row.
It closes today with no flag; after this CR it takes `--unpriced` and the user's yes, like every
unpriced close.

## The decisions of `02-answers.md`

- **Q1** (findings 2 and 3; prove the cause first): "What was found"; sections 1 to 4.
- **Q2** (fixed at its source, and the lookup matches a bare id to the `mcp:` thread, exact match
  only; nothing else guessed; the store read-only): sections 1 and 2.
- **Q3** (refused when it cannot price, naming why and what to do; one explicit flag, on the user's
  yes, recorded in the batch; a floor is a priced cost). Confirmed by the owner on 2026-12-03: the
  refusal with one explicit way to close anyway is their decision, not a default taken for them.
  Sections 3 and 4.
- **Q4** (hosts not measured keep a way to close, stated from the code): the table above.
- **Q5** (taken for the owner: a T3 Code steering thread on another provider needs `--unpriced` and
  the user's yes): section 3 and the table.
- **Q6** (taken for the owner: `--unpriced` is refused on a batch that can be priced): section 4.
- **Q7** (taken for the owner: `foreman transcript` does not refuse or rewrite a bare id in this
  CR): section 1.
- **Q8** (taken for the owner: after `close --unpriced --yes`, the archived CR pages show the last
  recorded figure as not final, never as final): section 5.
- **Destination:** the running batch-33. **Spec critic:** yes.

## Out of scope

- The other findings of run 7. Finding 7 (the Foreman's watcher ended at once) belongs to
  `watcher-lines-start-a-watcher`.
- Correcting, refusing or warning on the id given to `foreman transcript`, and any matching of ids
  outside T3 Code's store lookup (watcher keys, `msg` audience, the direct-mode switch).
- Rewriting run 7's closed record, or any closed batch.
- Pricing providers other than Claude; a Driver's tie to its CR.
- `pause`, `status --refresh` and the budget checks: no new rule.
- The lists of merged CRs (the dashboard's index, the web board, the pane): they show the figure
  with no final mark today and do not change.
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
2. **Refusal.** A T3 Code batch with an unreadable steering thread, another provider's included:
   `close` and `close --yes` exit 2 with the cause and both commands of section 3, and the batch's
   files and CR folders are as before.
3. **Flag.** On that batch, `close --unpriced` writes nothing; `close --unpriced --yes` closes it,
   with `cost_usd` null, `cost_cause`, `closed_unpriced` and the line in `batch-NN.md`. On a priced
   batch and on a floor, `--unpriced` is refused and `close` without it passes. On a batch never
   steered, `--unpriced` is refused. With an agent still running, `--unpriced` does not pass it.
4. **Claude Code.** A batch with no steering transcript, and one whose recorded transcript is gone:
   refused without the flag, closed with it; neither `batch-NN.json` nor `batch-NN.md` holds the
   projects folder's path or the session id.
5. **Archived pages.** After an unpriced close, the `STATUS.md` of an archived CR with a recorded
   figure shows it as not final, with `final_cost: false` and `final_cost_unknown: true` in its
   `STATUS.json`; one with no figure says the final cost is unknown. After a priced close, the page
   shows the final form as today.
6. **Tests that become false are rewritten:**
   `test_close_of_an_unread_t3_steering_thread_keeps_a_null_and_the_cause`, the T3 close in
   `test_t3code_host.py` that closes with the store gone, and, where they need the new text or a new
   case, the `close` refusals of `scenario/run_scenario.py` and `scenario/README.md`.
7. **Shipped files at the head.** A check reads `references/foreman.md` and
   `references/hosts/t3code.json` from the checkout under test: the card holds no
   `foreman transcript <uuid>`; the `own-session-id` row names `$T3CODE_THREAD_ID` and says it is
   given exactly as the variable prints it, any prefix such as `mcp:` kept, never shortened and
   never added to. The card tests (`test_card_homes.py`, `test_brief.py`, `test_host_rows.py`) pass.
8. **The real store.** On the user's machine, read-only: the bare form of run 7's Foreman id resolves
   through the new lookup to the Claude session of its `mcp:` thread, and that transcript is priced
   if it is still on disk. If the thread or the transcript is gone, the PR's Known gaps say so. The
   PR quotes no thread id, session uuid, user name or home folder.
9. `just check` on Linux, macOS and Windows; `just eval-dry-run` (CLI `src/` changes); the long gate
   `scenario` at the PR's head.
