## Summary

On T3 Code, a batch of change requests could end with no price at all: the Foreman (the session that steers the batch) recorded its thread id without its `mcp:` prefix, so the cost lookup found no thread, and `close` then closed the batch anyway with its cost shown as unknown. This makes the id be asked for whole, lets the lookup find the thread from the bare form, and makes `close` refuse, on every host, a final cost it cannot price.

## Deliverables

What `close` does now, when the batch's final cost cannot be priced:

| Command | Before | After |
| --- | --- | --- |
| `close`, `close --yes` (Claude Code, Copilot) | refused, no way to close | refused (exit 2), with the cause, what to do and the flag below |
| `close --yes` (T3 Code, unreadable steering thread) | closed, `Spent: unknown` | refused (exit 2), same message |
| `close --unpriced` | no such flag | the check: what goes, `Spent: unknown: <cause>`, nothing touched |
| `close --unpriced --yes`, only on the user's yes | no such flag | closes; the record says the final cost is unknown |
| `close --unpriced` on a batch that can be priced | no such flag | refused, nothing touched |

What the record keeps after `close --unpriced --yes`:

```text
batch-NN.json   cost_usd: null
                cost_cause: <what failed and whose transcript it was; no path, no id>
                closed_unpriced: {cause: <the same>, declared: <close time>}
batch-NN.md     Closed with its final cost unknown, on the user's word: <cause>
each CR page    <last figure>, the last figure recorded, not final: the final cost is unknown.
STATUS.json     final_cost: false, final_cost_unknown: true
```

A CR page with no figure recorded reads `The final cost is unknown; no figure was recorded.`

How the T3 Code lookup finds a recorded id, in order, by exact match only:

```mermaid
flowchart LR
    id[recorded id] --> a{thread with this id?}
    a -- no --> b{thread whose Claude session is it?}
    b -- no --> c{thread with id mcp: + it?}
    c -- no --> d[not in T3 Code's store]
    a -- yes --> t[that thread, its tasks included]
    b -- yes --> t
    c -- yes --> t
```

The table was run on made-up batches, before at `0abd626` and after at `7831e88`. The lookup was also run, read only, on a real T3 Code store, with a steering thread id taken without its `mcp:` prefix: at `0abd626` it matched nothing; at `7831e88` it finds the thread and prices its own transcript (89 model calls, none unpriced). It also finds the 9 tasks the thread started, their transcripts on disk; their cost was not priced in this check.

## Blast radius

Grade: 2. `close` changes for every host and the batch record gains one key; a plain revert restores the previous behaviour.

## Autonomous decisions

- The lookup adds only the `mcp:` prefix, by exact match, and guesses nothing else: one wrong form of the id must not lose a run's cost, and any wider matching could price the wrong thread.
- A T3 Code steering thread on a provider other than Claude can never be priced, so its close now takes the flag.
- `--unpriced` is refused on a batch whose cost can be priced, a floor (`at least $x`) included.
- `foreman transcript` records and refuses what it did before: only the texts that ask for the id change.
- After an unpriced close, the archived pages keep the last recorded figure, marked as not final.
- What an unpriced close records about the failed pricing is the error's second, public wording, with no path, id or helper output, never the error's own text.
- With the current Claude Code Foreman's transcript gone, the existing "something still runs" check keeps refusing, with or without the flag: the flag passes the pricing refusal and nothing else.

## Known gaps

- On Claude Code, a batch whose current Foreman's transcript file is gone still cannot be closed: the "something still runs" check refuses before pricing, and `--unpriced` does not pass it.
- A priced close whose Chief of Staff session (the user-facing session) cannot be read still prints and records that error's raw text, which can hold a transcript's path. Unchanged by this change.
- With `close --stopped`, the record still keeps the full transcript path of an agent declared stopped, an unpriced close included. Unchanged by this change.
- The first line of the closed batch's Markdown record reads `final cost <cause>` for an unknown cost, with no word saying "unknown" before the cause. The line under Cost says it in full; wording only, left as it was.
- A subagent's metadata file that is valid JSON but not an object, beside an unreadable subagent transcript, now stops the command with a Python error instead of the transcript's message. An edge case left as it is.
- A published cause that names a subagent whose type starts with a vowel reads "a Explore subagent's transcript". Wording only.
- No real T3 Code batch was closed end to end with this build.
- Two docstrings in `evals/kit/audit.py` still write the command as `foreman transcript <uuid>`. Wording only, outside what this change touches.

<details>
<summary>Details</summary>

## Changes

- Foreman card and T3 Code host row: the id is `$T3CODE_THREAD_ID` exactly as printed; the `foreman transcript` usage texts say `<transcript id>`.
- T3 Code store lookup: exact thread id, then Claude session uuid, then `mcp:` followed by the id.
- `close`: one refusal for every pricing error, the `--unpriced` flag, `closed_unpriced` in the record.
- Pricing errors: a public wording beside the full one; transcript read errors move to their own module (`costs/transcript_errors.py`).
- Status pages: `final_cost_unknown`.
- The Chief of Staff's cost reading moves to its own module (`commands/cost/chief.py`) to keep files under the size limit.
- Close card, Chief of Staff card, protective rules, use cases, planning-folder and cost docs, scorecard, scenario and tests follow.

## Human decisions

- `close` refuses a final cost it cannot price, and one explicit flag, used only on the user's yes, closes the batch anyway.

## Impacts

- A batch that closed silently with an unknown cost on T3 Code now needs the user's yes.
- On T3 Code, a script that ran `close --yes` on a batch with an unreadable steering thread now gets exit 2; Claude Code and Copilot already refused such a batch.
- No visual change.

## Test plan

- [x] New or changed tests at `7831e88`: with the code of `0abd626`, 15 fail and `test_cost_receipt.py` cannot be imported; outside that file, 10 of the 25 new or changed cases pass there by design (guards)
- [x] Local gates at `7831e88` (Windows): `just check` (3629 passed, 39 skipped), `just eval-dry-run` (34 of 34); `just scenario` passed on the same file contents before the commit
- [x] Evidence: before at `0abd626`, after at `7831e88`
- [x] Review: approved at `7831e88`
- [x] Verified at `7831e88`
- [x] CI green at `7831e88`

## Internal references

- CR-565 `t3-batch-cost-found-and-close-refuses`.
- The findings come from `evals/results/real-foreman-2026-12-03-run7.md` (findings 2 and 3).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
