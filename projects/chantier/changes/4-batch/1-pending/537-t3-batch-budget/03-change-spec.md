# Measure and report a batch's spend on T3 Code

## Goal

On T3 Code, chantier measures what a batch spends, per CR and for the batch, and reports it as it
does on Claude Code: the cost lines, the budget check, the STATUS files, `close`'s receipt. Where
a provider gives nothing to read, the figure is `unknown` with its cause, never `$0.00`. The batch
is only measured and reported: nothing cuts a batch by itself when the budget is passed (answer 2,
budget-Q1; the budget's existing checks, the same on every host, do not change).

Short name: `t3-budget`.

## What was found (read at `b600ec4f`, 2026-12-01)

These facts are why the change is small. The implementer re-checks them first (see "Open
questions" and "Known gaps" for what to do if one no longer holds).

- T3 Code keeps its state in a SQLite file in its user data folder (`~/.t3/userdata/statev2.sqlite`
  here). Its table `orchestration_v2_projection_provider_threads` ties each T3 thread (the id in
  `$T3CODE_THREAD_ID`, the id chantier records as a session on `t3code`) to the provider's own
  thread: the column `provider` or `driver` (`claudeAgent`, `antigravity` on this machine) and, in
  its `payload_json`, `nativeThreadRef.nativeId`.
- For a `claudeAgent` thread, `nativeId` is the Claude Code session uuid, and the transcript
  `~/.claude/projects/<slug>/<nativeId>.jsonl` exists: 139 of 139 such threads on this machine.
  That is the transcript `chantier/costs/transcripts.py` already reads (`transcript_path` finds a
  uuid under any slug), with the subagents folder beside it. The id a thread has in T3 and the
  uuid of its transcript differ, which is why the host row refused cost.
- A thread of another provider (`antigravity`: 7 threads here) has no transcript under
  `.claude/projects`. Nothing was checked for any other provider (Codex or others): none is on this
  machine's store.
- T3's own usage data (`usage-scan-cache-v17.json`) is a cache of the same Claude transcripts it
  scans (its keys are paths under `.claude/projects`, with `p: "claude"`): T3 reads the same
  source. `usage-model-rates.json` is a 4 MB public price table, not chantier's.
- A thread started by `delegate_task` (a Driver, a Verifier...) is a thread of its own, tied to its
  parent thread by T3's table `orchestration_v2_projection_subagents` (`origin: app_owned`,
  `child_thread_id`); a subagent of the Claude provider itself is `origin: provider_native` and
  its calls are in the parent transcript's `subagents/` folder, which the CLI already reads.
- Today the CLI says it cannot: `cost_rows` raises `cost pricing is not yet implemented for T3
  Code (multi-provider transcripts)` (`commands/cost/sessions.py`), `chief_read` returns
  `not measured on this host`, `close` writes `Spent: not measured on T3 Code yet` and a null
  `cost_usd` with the cause `not measured on T3 Code yet` (`commands/closing.py`,
  `commands/close_archive.py`, `history.py`), and `price_table` reads no price on `t3code`
  (`commands/cost/pricing.py`, `playbook/lines.py`).

## What changes, area by area

### 1. A read-only reader of T3 Code's store (new, in `chantier/costs/`)

A small module, named by the implementer (say `costs/t3code.py`), that maps a recorded T3 thread
id to what the cost code needs:

- `T3 thread id → (provider, Claude session uuid)`, from the table above, opened **read-only**
  (`file:…?mode=ro`, the standard library's `sqlite3`: no new dependency, no write, no WAL
  checkpoint forced). It reads no message, no text, no other table than the two named here.
- The store's folder: `CHANTIER_T3CODE_DATA` when set, else `~/.t3/userdata`, as
  `CHANTIER_CLAUDE_PROJECTS` does for the transcripts (`costs/transcripts.py`'s `projects_dir`). Taken
  as a default for the owner (see "Defaults taken").
- A thread whose provider is `claudeAgent` and whose transcript file exists: priced by the existing
  Claude reading (`session_costs`, its prices, its unpriced-model count, its windows), unchanged.
- Any other case is `unknown` with a one-line cause, never a zero and never a guess: the provider
  is not read (`antigravity`: `no transcript chantier reads`), the thread is not in the store, the
  transcript is gone, the store or a column is missing or not as expected (T3's store is its own
  and may change: the reader checks the table and the keys it uses, and says
  `T3 Code's store is not as chantier reads it: <what is missing>`), the store is locked.
- Each batch session id (steering, Chief of Staff, the Driver threads) goes through this one
  reader, so the cause of an `unknown` names the thread's role, not its id in any text printed
  into a public item.

### 2. The cost commands on `t3code` (`commands/cost/`)

- `cost_rows` (`sessions.py`): on `t3code`, each steering session id is resolved by the reader,
  then read as a Claude transcript with the batch's prices. The refusal `cost pricing is not yet
  implemented for T3 Code (multi-provider transcripts)` is removed. When a steering session is
  `unknown`, `cost_rows` refuses as it does now for a batch with nothing to price (exit 2, the
  cause on one line, `no priced calls in the <transcripts>`), never a $0.00 total.
- Per CR: the CR's Driver is a thread of its own on T3 Code, not a subagent of the Foreman's
  transcript. Its spend counts for the CR when the record ties that thread to the CR
  (`CrEntry.agent`, or the session the CR's lease records: the implementer reads how a T3 Driver is
  recorded and uses that, adding no new record unless none exists, see "Open questions"). A
  Driver thread the record does not tie to a CR is counted in the batch and shown on the line
  `agents not tied to a CR`, and the CR's own figure is then a floor, said so (`at least`), or
  `unknown` when none of the CR's threads can be read; never a lower figure shown as the whole.
- The Chief of Staff's session: `chief_read` stops answering `not measured on this host` on
  `t3code`; it reads the Chief of Staff's thread through the same reader. Compactions stay
  `not measured on this host` (the transcript of a T3 Claude thread keeps what Claude Code keeps,
  but nothing here was checked for it): the `_chief_unknown` wording for compactions stays on
  `t3code`.
- `price_table`: on `t3code` it reads the project's `prices:` and the built-in table like Claude
  Code (the models of a `claudeAgent` thread are Claude's), so a model with no price is counted
  and named as not priced, with the hint that names `prices:` in `chantier.yaml`. T3's
  `usage-model-rates.json` is not read (see "Out of scope").
- `orchestration` (`breakdown.py`) keeps `not measured (no parent link on this host)` on `t3code`
  (default taken, below): the Driver threads are not in the Foreman's transcript as subagents, so
  the Driver/worker split a Claude batch prints is not claimed. The by-role and by-CR lines print
  as on Claude Code.
- `cost --summary`, `cost --by cr`, `cost --explain`: print as on the other hosts; a note names
  what is not measured on T3 Code (compactions, cache expiry where `models` is absent).

### 3. The budget and the records

- `refresh_for_check` / `record_costs` (`commands/batch_status.py`) need no change of rule: with
  rows readable, `spent_usd`, `spent_at`, `unpriced` and each CR's `cost_usd` are recorded and the
  budget checks read them as on every host. When the spend cannot be read, the existing line
  `spend not refreshed: <cause>; budget checked on <the last recorded figure>` is printed; the
  cause names T3 Code's store when that is the reason.
- No new budget rule, no automatic stop or pause (answer 2). The wording of the existing budget
  refusals is untouched.

### 4. `close` and the archive

- `closing.py` (`_close_cost`) and `close_archive.py`: on `t3code`, the final cost rows, the
  `Spent:` summary lines and `cost_receipt` are produced as on Claude Code; the lines
  `Spent: not measured on T3 Code yet`, `final_rows`'s `d.host == "t3code"` early return and the
  `None if … k.d.host == "t3code"` in the archive are removed.
- A thread left `unknown` leaves `cost_usd` null with a cause that names the reason (`history.py`
  keeps its `cost_cause`, now with the reader's cause instead of `not measured on T3 Code yet`),
  and the receipt marks the part `unknown`, never `0`.
- `playbook/lines.py`: `prices: not used on T3 Code yet` becomes false and is removed (the
  prices of the Claude models are used).

### 5. Docs and cards (only where a sentence becomes false)

- `docs/hosts.md` (the T3 Code paragraph): `multi-provider transcript cost pricing … not
  implemented on T3 Code yet` becomes `the cost of a batch is read for threads on the Claude
  provider; a thread of another provider is shown as unknown`; the Griller half of the sentence
  stays.
- `docs/costs.md`: one sentence that on T3 Code the cost is read from the transcripts of the
  Claude provider's threads through T3's store, and that other providers are `unknown`.
- `skills/chantier/references/hosts/t3code.json`: no row is false today (its only `not
  implemented` line is the Griller's, which stays); a row `cost` is added only if the implementer
  finds a host capability row the cards read for cost. No other card changes.
- `AGENTS.md`: the CLI "reads the record and the planning folder only" claims and the list of
  what chantier reads outside the planning folder: this change makes chantier read T3 Code's store
  (a file outside the project, read-only). The rule `chantier writes only in the planning folder`
  stays true; the sentence that lists the CLI's reads gains one clause naming the read-only read of
  T3 Code's store by `cost` and `close`, with the user's answer (budget-Q1, 2026-12-01) as its
  source. This is the one rule edit, owed because the rule would otherwise be false.

### 6. Tests (existing files, parametrized)

- `tests/test_t3code_host.py`: `test_t3code_costs_and_board_griller_refuse_cleanly` and the
  closed-record test that expects `not measured on T3 Code yet` become false; they are rewritten,
  not left red. The Griller refusal half stays.
- One parametrized test, over a prepared T3 store built in `tmp_path` (the same two tables, a few
  rows) and a prepared `CHANTIER_CLAUDE_PROJECTS` folder with small transcripts (`tests/cost_world.py`
  has the helpers), one row per case:
  `claudeAgent` with its transcript → priced; `claudeAgent`, transcript missing → unknown, cause;
  `antigravity` → unknown, cause; thread not in the store → unknown; the store file missing → one
  line cause; a store without the expected column → `not as chantier reads it`; a Driver thread
  tied to a CR and one not tied → the CR line, the `agents not tied to a CR` line, the floor wording;
  a model with no price → counted unpriced with its hint; `close` on a t3code batch → a receipt
  and a `cost_usd`, and with an unreadable thread → null with its cause. The prepared store and
  transcripts are named in the test as prepared for the refusals and the broken inputs (a missing
  table, a missing file); the shape of the real store is guarded by the check below.
- The test of the store's shape reads the real schema's table and column names from the CLI's own
  constants, not from a copy in the test.

## Host and default matrix

| Cell | Result |
| --- | --- |
| Claude Code | unchanged |
| Copilot | unchanged (its own records carry the price) |
| T3 Code, thread on the Claude provider (`claudeAgent`) | priced from its Claude transcript |
| T3 Code, thread on another provider (`antigravity`, others not checked) | `unknown`, with the cause; never `$0.00` |
| T3 Code, store missing, locked or changed | `unknown` / refusal with the cause on one line |
| `prices:` in `chantier.yaml`, none set | the built-in Claude prices; a model not in the table is counted unpriced and named |
| `prices:` set | the project's entry above the built-in one, as on Claude Code |

## Decisions of `02-answers.md`

- **Answer 1 (the owner, 2026-12-01, verbatim):** « Il faut que l'on trouve le moyen de calculer le
  budget d'un batch dans T3: nouvelle CR à faire dans le prochain batch ». The means found is
  above: T3's store gives the thread's Claude transcript, which chantier already prices. Destination
  first `3-ready`, then the running batch-33 (the night's grill).
- **Answer 2, budget-Q1:** « Mesurer et rapporter ». Spend per CR and per batch measured and shown
  as on the other hosts, the budget followed; where a provider gives nothing, `unknown`, never `0`;
  no automatic cut. Sections 2 to 4.
- **Grilled enough** (2026-12-01), destination the running batch-33.
- **Defaults for the night:** an open point takes the cautious default, noted below; a card
  sentence only where an old one becomes false (section 5); the one rule edit is in `AGENTS.md`
  because it would otherwise be false; tests parametrized in existing files (section 6); a lead
  left unfound after a time-boxed look goes in Known gaps and the rest ships; no session id or
  private data in a public item (the PR text and every test fixture use made-up ids); the release
  CR-524 stays above this CR. Order: after CR-536 (the cost code; no overlap with the stack, the
  long gate top stays simple).

## Defaults taken for the owner (no answer; change them by saying so)

1. The store's folder: `CHANTIER_T3CODE_DATA`, else `~/.t3/userdata`.
2. T3's own price table and usage cache are not read: chantier's prices rule (the owner's `prices:`
   above the built-in Claude table).
3. `orchestration` stays `not measured` on `t3code`.
4. A Driver thread not tied to a CR is counted in the batch, not guessed onto a CR.
5. Compactions stay `not measured on this host` on `t3code`.

## Out of scope

- The inbox item `a-batch-s-host-cannot-change-claude-desk` (a batch recorded on `claude` and
  resumed on T3 Code does not count the Drivers started in their own threads): related, not merged;
  this CR measures a batch recorded on `t3code`. When both land, the same reader serves it, but
  this CR changes nothing for a batch recorded on `claude`.
- Reading T3's usage data (`usage-model-rates.json`, `usage-scan-cache-v17.json`), a T3 API or its
  MCP tools for usage: not needed, and the SQLite store is read only for the one mapping.
- Pricing the providers other than the Claude provider (their transcripts, their prices): `unknown`.
- Any automatic stop, pause or refusal when the budget is passed.
- The headless board Griller on T3 Code, per-agent context (`context_line`), liveness: unchanged.
- Writing anything in T3 Code's store or folder.
- New budget wording, new cost lines beyond `agents not tied to a CR`.

## Evidence that proves it

1. `just check` and `just test` pass on Linux, macOS and Windows (the prepared store is built with
   `sqlite3` in `tmp_path`, no T3 install needed), the cases of section 6 included. CLI `src/`
   changed: `just eval-dry-run` also passes.
2. One test builds its prepared store from the table and column names the reader's own constants
   name (never a second spelling in the test), so a rename in the reader fails the test. The long
   gate `scenario` passes at the PR's head (a CLI change owes it, as the rules say).
3. A real measurement, the proof the prepared tests cannot give: on this machine's T3 Code, a
   `$CHANTIER cost` run on a batch recorded on `t3code` (the running batch-33 or a closed one with
   its steering thread still in the store) prints a figure, and the same transcript priced by the
   Claude path (`chantier cost` on a Claude-recorded batch's transcript, or `costs.transcripts`
   directly on the mapped transcript) gives the same dollars to the cent. The PR's Deliverables
   quotes the lines with no thread id, no session uuid, no home folder or user name.
4. The same real run, on a batch with an antigravity thread (or by making the reader meet one):
   the line says `unknown` with its cause, not `$0.00`.
5. `$CHANTIER status --refresh` on a t3code batch with a budget records `spent_usd`, and a budget
   check reads it (an over-budget case refuses as it does on Claude Code); with the store made
   unreadable the printed line is `spend not refreshed: …; budget checked on …`.
6. `close` on a t3code batch (the prepared one of the tests): the `Spent:` lines, `cost_receipt`
   and `cost_usd` are present, and no `not measured on T3 Code yet` text is left under `skills/`
   or `docs/` (a check reads the files at the head).
7. The guards read the shipped files at the head under test, not a copy: the test of the sentence
   in `docs/hosts.md` and of `playbook/lines.py` (no `prices: not used on T3 Code yet`) reads those
   files from the checkout.

## Known gaps (to say in the PR if they still hold)

- Another provider than `claudeAgent` (Codex and others) was not seen in any store here; their
  rows are `unknown` by design, and the first real one decides whether a second reader follows.
- The shape of T3's store is T3's, not a published API: a T3 release may rename a table or key. The
  reader's refusal says so with the exact text and chantier never writes it.
- The Driver↔thread record on `t3code` is read by the implementer (open question 1); if a T3 Driver
  is not tied to its CR at all today, per-CR figures are floors or `unknown` until another change
  records it.

## Open questions for the Chief of Staff

1. How is a Driver started by `delegate_task` tied to its CR in the record on `t3code`
   (`CrEntry.agent`, its lease's session, or only its title)? I found a `CrEntry.agent` field and a
   `seat.json` session, but did not trace who writes either on T3 Code. If nothing ties them, is
   a new record (the Driver's thread id on the CR, written by `take`, by the Driver's own command)
   in or out of this CR? The default taken: no new record; per-CR figure is a floor or `unknown`.
2. Is reading a file of T3 Code outside the project (a read-only open of its SQLite store) acceptable
   under the "no fallback, no workaround" rule and AGENTS.md's list of what chantier reads? The spec
   adds the AGENTS.md clause (section 5) and takes it as the means found; say so if the owner
   prefers another source (a T3 MCP tool, none was found for usage).
3. Should the Foreman's orchestration ratio be measured on `t3code` once the Driver threads are
   tied to CRs (the parent links exist in T3's `subagents` table)? Default: not in this CR.
