## Summary

On T3 Code, chantier could not tell what a batch had spent: `cost` refused, `close` wrote "Spent: not measured on T3 Code yet", and the budget check had nothing to read. This change measures the spend of a batch on T3 Code, per change request and for the batch, and reports it as on Claude Code: the cost lines, the budget check, the status files and the receipt written at close. Where a provider gives nothing to read, the figure is `unknown` with its cause, never `$0.00`. Nothing cuts or pauses a batch by itself when the budget is passed: the spend is measured and shown, and the budget's existing checks are unchanged.

## Deliverables

A T3 Code thread keeps no transcript of its own, but T3 Code's local store ties each thread to the Claude session behind it, and chantier already prices Claude transcripts. The new reader opens that store read-only and hands the transcript to the existing pricing:

```mermaid
flowchart LR
  rec["batch record: T3 thread ids"] --> rd["costs/t3code.py<br/>read-only store reader"]
  rd -->|"Claude provider + transcript found"| tr["costs/transcripts.py<br/>existing pricing"]
  rd -->|"other provider, missing, locked, changed"| unk["unknown + one-line cause"]
  tr --> rows["cost, status --refresh, close"]
  unk --> rows
  rows --> bud["spent_usd, budget check, receipt"]
```

What a batch recorded on T3 Code now prints (real, read-only run on this machine's T3 Code store; no ids, no paths):

| Part | Before | After (at `a7c63f9`) |
| --- | --- | --- |
| A Claude-provider thread | refused: "cost pricing is not yet implemented for T3 Code" | priced from its Claude transcript; one session shared by several threads is priced once over the merged windows |
| A thread on another provider (antigravity) | refused | `at least $32.35 …; unknown: the Chief of Staff's thread: provider antigravity: no transcript chantier reads` |
| A task thread the record does not tie to a change request | not read | counted in the batch on the line `agents not tied to a CR`; each change request's figure becomes `at least`, or `unknown` |
| Store missing, locked or changed | refused | one line: `T3 Code's store is not found`, `… is locked`, or `… is not as chantier reads it: <what is missing>` |
| `close` | `Spent: not measured on T3 Code yet`, null `cost_usd` | `Spent:` lines, the receipt and `cost_usd`; an unreadable thread leaves a null with its cause |

On the live batch, the first manager stint is priced once: `$10.743 (360 calls)`, equal to the same transcript priced directly by the Claude path (matrix probe of the earlier head `4fdc959` found the same stint counted twice, `$11.964`; fixed at `a7c63f9`).

The choices made:

- The store is read with the standard library's `sqlite3` in `mode=ro`: two tables, no message text, no new dependency, nothing written to T3 Code's folder. The folder is `CHANTIER_T3CODE_DATA` when set, else `~/.t3/userdata`.
- The reader names the table and keys it uses and checks they exist: T3 Code's store is its own, not a published API, so a rename shows as `not as chantier reads it`, never as a wrong figure.
- T3 Code's own price table and usage cache are not read: the project's `prices:` above the built-in Claude prices, as on Claude Code.
- No new record: `agents set` already records the T3 task id of each Driver, which leads to its thread and transcript.

## Blast radius

Grade: 2. The cost code is shared by every host, but a Claude Code or Copilot batch prints byte-identical output (checked old against new on a copy of a real record); the new reader runs only for a batch recorded on T3 Code. Rolling back is a revert of the change; the store is never written, so nothing is left behind.

## Autonomous decisions

- The per-change-request figure stays a floor (`at least`) or `unknown` while any task thread of the batch is not tied to a change request, rather than guessing a share. A part on another provider also makes figures a floor, because the store keeps no time per part.
- The orchestration split (manager against worker) stays `not measured` on T3 Code, and compactions stay `not measured on this host`: nothing here proves they can be read.
- A steering thread that cannot be read closes the batch with a null cost and its cause (`Spent: unknown: …`) instead of refusing the close, as the specification's section on `close` asks.
- One clause in `AGENTS.md` now names the read-only read of T3 Code's store by `cost`, `close`, `status --refresh` and `pause`, because the old list of what chantier reads would otherwise be false.

## Known gaps

- A batch on T3 Code with no readable steering thread exits 4 (the existing code of "no priced calls"), where the specification wrote 2; the code keeps today's behaviour.
- A task thread whose Claude transcript the steering threads already priced is counted only inside the steering windows; its later calls are counted nowhere. Not seen on the live store, and no test exercises it.
- Providers other than the Claude provider (Codex and others) were not seen in any store here; they read as `unknown` by design.
- The web client's Costs page does not show the receipt's new `unknown` key yet.
- The `orchestration` split is still `not measured` on T3 Code.
- The long end-to-end gate is not run on this change alone: it is validated once, on the change at the top of the stack this one belongs to.

<details>
<summary>Details</summary>

## Changes

- New `costs/t3code.py`: the read-only reader (`CHANTIER_T3CODE_DATA`, the two tables and keys it checks, the causes it returns).
- New `commands/cost/t3rows.py`: the T3 rows (each Claude transcript priced once over the merged windows of the threads that share it, unknown parts with their cause, the tied and untied task threads).
- `commands/cost/sessions.py`, `breakdown.py`, `command.py`, `pricing.py`, `receipt.py`, `rails.py`, `history.py`, `batch_status.py`: cost rows and the Chief of Staff's read on T3 Code, the `agents not tied to a CR` line, floors, `unknown` in the receipt, the Claude prices on T3 Code.
- `commands/closing.py`, `close_archive.py`: the T3 Code early returns are removed; `Spent:` lines, `cost_receipt` and `cost_usd` are produced.
- `playbook/lines.py`: `prices: not used on T3 Code yet` removed.
- `docs/hosts.md`, `docs/costs.md`, `AGENTS.md`: the sentences that became false, and the one rule clause.
- Tests: `tests/test_cost_t3code.py` and `tests/t3_world.py` (a prepared store built from the reader's own constants, small transcripts, made-up ids), and the two false tests of `tests/test_t3code_host.py` rewritten.

## Human decisions

- Measure and report a batch's spend on T3 Code as on the other hosts, and follow the budget; where a provider gives nothing, show `unknown`, never `0`.
- No automatic cut or pause when the budget is passed.

## Impacts

Users of T3 Code see real cost lines, budget checks and a receipt at close, and `unknown` with a cause where a provider cannot be read. Developers: the cost code reads one more source, T3 Code's store, read-only. No visual change; the table above is the before and after.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_cost_t3code.py` (priced, transcript missing, antigravity, thread not in store, store missing, changed or locked, tied and untied task threads, unpriced model, `status --refresh` with the store readable and unreadable, `close` with and without a readable thread, two threads on one session)
- [x] Local gates at `a7c63f9`: `just check` pass (3095 passed, 39 skipped); `just eval-dry-run` pass (26 of 26)
- [x] Evidence: after at `a7c63f9`, real read-only run (above); before at `fd348eb`, refused
- [x] Review: approved at `a7c63f9`
- [x] Verified at `a7c63f9`
- [x] CI green at `a7c63f9`: just check (ubuntu, macos, windows), just eval-dry-run and just scenario (ubuntu) pass

## Internal references

CR-537 t3-batch-budget.

</details>
