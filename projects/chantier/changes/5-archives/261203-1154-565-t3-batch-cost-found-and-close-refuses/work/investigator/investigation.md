# CR-565 investigation

Code read at `0abd6260` (the branch's head, same as `origin/main`; worktree clean before and after).
Source paths are relative to `skills/chantier/scripts/cli/src/chantier/`, test paths to
`skills/chantier/scripts/cli/tests/`.

The cached build run 7 served (`55ae4bba`) and this head differ, in the files the specification
touches, only in: `references/foreman.md` (a later line, not the transcript line),
`references/hosts/t3code.json` (other rows and marks, not `own-session-id`), and
`commands/closing.py` (`pause` only). `costs/`, `commands/cost/`, `close_archive.py`,
`commands/seat.py`, `history.py` and `status/` are identical.

## How it was checked

- Reading the current code.
- Throwaway in-process probes on prepared states (made-up ids, temp folders; the file is removed):
  today's `close` and `cost` behaviour. Marked **[probed]** below. The rest is **[read]**.
- Direct read-only SQL on this machine's T3 Code store (not through new code).
- `test_brief_bytes.py` for the foreman brief only (passed). No other test, lint or gate was run.

## "What was found": every claim holds

| Claim | Holds | Where |
| --- | --- | --- |
| The card asks `foreman transcript <uuid>` and points at `host own-session-id` | yes [read] | `references/foreman.md:8` |
| The t3code row says `$T3CODE_THREAD_ID`, nothing on its form | yes [read] | `references/hosts/t3code.json`, `own-session-id` |
| `seat.py` usage texts say `<uuid>`, `<session-uuid>` | yes [read] | `commands/seat.py:35`, `:64` |
| Lookup tries exact thread id, then Claude session uuid; a bare id of an `mcp:` thread misses with the quoted message | yes [probed] | `costs/t3code.py:111`, `:123` |
| The store holds several id shapes | yes [SQL]: `thread:delegated-task:`, `import:claudeAgent:`, bare uuid, `mcp:`, `mcp:launch:` | store |
| `final_rows` lets `T3Unknown` up; `_close_cost` writes `Spent: unknown`; `close --yes` closes with `cost_usd` null and the cause | yes [probed] | `commands/close_archive.py:95-106`, `commands/closing.py:250-259` |

No `mcp:<uuid>` thread in this store also has a bare-id row. Run 7's Foreman id (from the committed
results file): bare form 0 rows; `mcp:` form 1 Claude row, transcript on disk, 9 tasks it started.
So evidence 8 looks satisfiable.

## Per section: verdict, smallest change, what it touches

### 1. The id asked whole: premises hold

Change: `foreman.md:8` (`<uuid>` to `<your transcript id>`), one addition to `own-session-id.means`,
the two placeholders in `seat.py`.

- `test_host_rows.py`: 2 to 4 `means`, each at most 160 characters, no dates or "proved/untested"
  words. The spec's content written out in full is longer than 160: compress it, or use two entries
  (the row has 2, so there is room).
- Foreman brief: 6907 bytes of 7000 (`test_brief_bytes.py`), the placeholder adds 14.
- Tests: `test_rail_refusals.py:146`; evidence 7 check (new, e.g. beside
  `test_the_old_t3_cost_words_are_gone` in `test_cost_t3code.py`); `test_card_homes.py`,
  `test_brief.py`, `test_host_rows.py` must stay green.
- Already right, leave: `references/topics/direct-mode*.md` say `<your transcript id>`;
  `commands/cost/command.py` already hints `$T3CODE_THREAD_ID`.
- Scenario, docs: no line found that becomes false.

### 2. Lookup: holds, with one trap

**Trap:** `parts()` falls back to `[Part(CLAUDE_PROVIDER, ident)] if self.thread_of(ident)`. Adding
step 3 only in `thread_of` would make `parts` treat the bare thread id as a Claude session uuid.
Smallest change: put the session-uuid match in a helper; in both functions: exact id, then session
uuid, then `"mcp:" + ident` (not when `ident` starts with `mcp:`). `parts` returns that thread's real
parts, `thread_of` the `mcp:` id. No `LIKE`.

- Readers that get it with no change: `claude_paths` and `steering_reads` (`commands/cost/t3rows.py`),
  `_t3_chief` (`commands/cost/sessions.py`), `evals/kit/audit.py` (`T3Walk`).
- A record holding both forms does not count twice (paths merged; `TaskWalk` keeps `seen`).
- Tests: `test_cost_t3code.py` with `t3_world.py` (`T3World.threads`, `.tasks`, `STEER`).
- Scenario, docs: none.

### 3. `close` refuses: premises hold

Change: drop `except T3Unknown: raise` in `final_rows` (it is a `ChantierError`, so the generic
refusal, exit 2, takes it) and write the three-line message. Keep "Nothing was deleted." (the
scenario's `refused()` helper checks it, and no stdout). Remove the then dead `except T3Unknown` in
`_close_cost`, or reuse that branch for `--unpriced`.

| Statement | Holds |
| --- | --- |
| One unreadable steering thread is enough, a replaced Foreman's included | yes [read] (`steering_reads`) |
| One thread with a readable Claude part and an other-provider part is a floor, not a refusal | [probed] `cost` prints "at least" |
| Other provider alone: refused as "no priced calls" | [probed] on `cost` |
| Unpriced model, Driver thread gone or other provider: floor | yes [read] |
| No priced call at all: refused | yes [read] |
| Chief of Staff outside the budget never refuses | yes, except an invalid `chantier.yaml` (below) |
| `never_steered` closes with no flag | yes [read] (`core/steering.py:10`) |

**Not a floor today:** a corrupt or unreadable Driver transcript *file* (as opposed to a missing
thread) refuses the whole batch, with the full path [probed]. The spec says a Driver's *thread* that
cannot be read stays a floor and "what is priced does not change", so leave it; `--unpriced` covers it.

- Tests: `test_cost_t3code.py` `_closed` (about l.265-276),
  `test_close_keeps_a_t3_receipt_or_a_null_with_its_cause`,
  `test_close_of_an_unread_t3_steering_thread_keeps_a_null_and_the_cause` (rewrite);
  `test_t3code_host.py` about l.156-179 (closes with the store gone: rewrite).

### 4. `close --unpriced`: holds, except one point of evidence 4

Change: `declare/closing.py` (`--unpriced`, close help); `commands/closing.py` (`close`,
`_closing`, `_close_cost`); `commands/close_archive.py` (`final_rows`, `Closing.unknown` at l.53);
`history.py` (`close_record` l.83, `close_markdown` l.182; a helper like `stopped_agents` l.109 for
`closed_unpriced`); `commands/cost/receipt.py:22` (`unread_receipt`, docstring says T3 Code only).

- `Closing.unknown` must be set on every unpriced path: `close_record` writes
  `None if never_steered(d) or unknown else sum(rows)`, so a path that leaves it empty records `0`.
- The refusal of the flag on a priced or never-steered batch needs pricing to run first.

**Current Foreman's transcript gone (Claude Code): `--unpriced` cannot reach it.** `check_idle`
(`rails_idle.py:153`) refuses first: "something still runs: transcript <id> cannot be read" [probed].
`--stopped` does not take an unreadable one either (`rails_idle.py:139`). The spec says the flag
"passes the pricing refusal and nothing else", so this stays. "A transcript gone" is reachable for:
a replaced Foreman's transcript [probed: pricing refusal], a direct batch (the Chief of Staff's main
file is not judged) [read], T3 Code and Copilot [read]. Evidence 4's test must use one of those.

**Invalid `chantier.yaml`:** `price_table` raises, so `close` reports it as a pricing refusal
[probed]. On `--unpriced`, `chief_read` (`commands/cost/sessions.py:221`) calls `price_table` too and
would raise again [read, not run]: the unpriced path has to catch it.

**Causes that hold a path, an id or helper output** (never into the record, `batch-NN.md`, the
`Spent:` lines or the receipt):

- `costs/sessions.py` "transcript not found: {path}", "no priced calls in ... transcript: {path}";
- `costs/transcripts.py`: its errors carry `{path}:{line}` [probed on a corrupt record];
- `costs/copilot.py`: command name, return code with the last output line, 80 characters of a bad
  record, session id;
- `price_table`: several lines of config problems [probed];
- Chief of Staff: `chief_read` / `_t3_chief` return `str(e)` into `chief_line` and the receipt.

Safe: "no ... transcript recorded", "no priced calls in the ... transcripts", `T3Unknown.cause`.
Smallest safe design: an optional public cause on `ChantierError` (`core/errors.py`), set where
raised, with a generic default ("the cost cannot be read"); never derive it from `str(e)`. Note that
`closed_unpriced.cause`, `cost_cause` and the printed refusal then differ by design.

Existing leak, outside this CR: a *priced* close also prints the Chief of Staff's `str(e)`.
Worth one line in Known gaps, not a fix here.

- Tests: `test_cost_t3code.py`, `test_t3code_host.py`, `test_open_empty_batch.py` (about l.140-176
  never steered: flag refused; l.180-195 no steering transcript: extend with the flag); check
  `test_cost_receipt.py`, `test_cost_copilot.py`. `Closing` may be built directly in a test: search
  before adding a required field.
- Scenario `scenario/run_scenario.py`: `close_refusals` (about l.5519-5950): helper about l.5668,
  floor case l.5884, nothing priced l.5896, no Foreman transcript l.5910, Copilot l.5943;
  `close_batch` l.5953; never steered about l.8072. The other `close` checks found (about l.4723,
  5093, 6135, 10691) do not become false [read].
- `scenario/README.md`: the "closing on the user's word" coverage bullet (about l.693-715);
  `test_scenario_coverage.py` reads those bullets.

### 5. Archived pages: premise holds

`write_final_pages` (`status/write.py:47`) sets `closing=True`; `status/views.py:125`
`"final_cost": d.closing`; `status/markdown.py:56-62`. So today an unpriced T3 close shows the last
heartbeat figure in the final form [read]. With no rows, `_final_pages` keeps each CR's recorded
`cost_usd` / `cost_unpriced`.

Change: pass an "unknown" flag to the final pages (a parameter, or a field that is not persisted);
`cr_view` gives `final_cost: false` plus `final_cost_unknown: true` (add the key only then, so priced
pages stay byte-identical); two new wordings in `cr_markdown`. Do not change what `d.closing` means:
`orders_apply.py` and `core/surface_batches.py` read it too. Nothing in `types/` or `hooks/` reads
`final_cost`: no `just mod`, no pane screenshot. Tests: new, with the close tests above.

### 6. Cards, docs, scorecard

- `references/topics/batch-close.md`;
- `docs/use-cases.md` about l.210-212; `docs/use-cases-direct.md:82`;
  `docs/use-cases-foreman.md` about l.99-102; `docs/planning-folder.md` about l.105-107;
  `docs/costs.md` about l.40; `evals/SCORECARD.md:50` (C14);
- also check, not named by the spec: `references/chief-of-staff.md:16,41`,
  `references/topics/refusals-to-say.md:8`, `docs/protective-rules.md` (near the `--stopped` row);
- stays true: `docs/batch-lifecycle-texts.md:183`;
- docstrings and help: `commands/closing.py`, `close_archive.py`, `history.py`,
  `declare/closing.py`, `status/write.py`, `receipt.py`.
- Eval runbooks (`evals/claude-planted/RUNBOOK.md`, `evals/copilot/RUNBOOK.md`) run `close --yes`: it
  now refuses a run it cannot price. That is intended; no edit required by the spec.

## Risks

1. Size limits (400 lines a file, 50 a function, `test_code_targets.py`): `status/views.py` is at
   399, `commands/cost/sessions.py` 397, `costs/transcripts.py` 386, `core/records.py` 384,
   `commands/closing.py` 361, `costs/sessions.py` 358. The change lands in four of them: expect to
   move code out first (e.g. the unpriced close into `close_archive.py`, 227 lines, or a new module).
   Ruff also caps arguments at 5 and `close()` is already long.
2. The `parts()` trap (section 2).
3. A path or id published through a cause (section 4): test it on every cause source, not only on
   the missing transcript.
4. `cost_usd: 0` recorded if `unknown` is not carried.
5. Stack: `watcher-lines-start-a-watcher` is chained after this CR and also touches
   `foreman transcript`; keep section 1 to the texts.
6. Gates: `just check`, `just eval-dry-run` (CLI `src/` changes), long gate `scenario` at the head.

## Questions only the user can answer

One, and the specification already gives a default, so it blocks nothing.

- On Claude Code, when the *current* Foreman's transcript file is gone, `close` stays refused by the
  "still runs" rail, with or without `--unpriced`: that batch still has no way to close, while the
  goal says "a batch that can never be priced is closed with one explicit flag". Keep it so
  (default, the spec's "nothing else"), or should `--unpriced` pass that one case too? If kept, name
  it in the PR's Known gaps.

## Evidence plan

Kind: CLI behaviour, shipped card and host row, record and generated pages. No UI, no screenshot.

| Spec evidence | Before | After | Technique |
| --- | --- | --- | --- |
| 1 lookup | bare id: "not in T3 Code's store" | same figure as the full id; task counted; look-alikes still miss; exact id and session uuid win | parametrized pytest on `t3_world` |
| 2 refusal | `close --yes` closes with null | exit 2, cause and both commands, files unchanged | pytest, snapshot of the batch folder |
| 3 flag | no flag | check writes nothing; `--yes` writes `closed_unpriced` and the line; refused on priced, floor, never steered; running agent not passed | pytest |
| 4 Claude Code | no way out | no transcript recorded, and a replaced Foreman's (or a direct batch's) gone: closed with the flag; no projects path or id in `batch-NN.json` / `.md` | pytest; assert on the file text |
| 5 pages | heartbeat figure in final form | not final, `final_cost_unknown`; no-figure wording; priced page unchanged | pytest on the archived `STATUS.md` / `.json` |
| 6 rewritten tests | pass on old behaviour | rewritten, green | `just test`, scenario |
| 7 shipped files | `<uuid>` in the card | check on the checkout's two files | pytest |
| 8 real store | bare form: 0 rows | resolves to the `mcp:` thread's Claude session, priced | the new `T3Store`, store opened read-only, on this machine; report counts and yes/no only, no id, no path |
| 9 gates | | `just check`, `just eval-dry-run`, scenario at the head | CI and local |

Cannot be shown: a real T3 Code batch closing end to end with this build (that is the next eval run);
Linux and macOS other than through CI.
