# CR-565 verification

Head: 7831e8856656a8a9e3ee93d8c6b48410f4e1f9c4

Base: `0abd6260`. First verification. Result: **NOT VERIFIED**, on one sentence of the PR
description (claim D1). Every specification point that was run behaves as written at the head. No
code change is needed for D1: narrow the sentence and add a Known gap.

All claims below were judged at `7831e885`; "base" means `0abd6260`. Commands are
`chantier <args>` through the rig of [verifier/evidence/before-after.md](verifier/evidence/before-after.md)
(made-up batches in scratch repositories). Paths below are masked as `<world>`.

## Failed

### D1. "What gets recorded and published is a pricing error's second, public wording, with no path, id or helper output, never the error's own text." (PR, Autonomous decisions): FAILED as worded (7831e885)

- Command: Claude Code batch whose steering transcript has no priced call; `chantier pause --epoch 1`
  (through `order drop`, `cancel`, `order done`), then read the planning folder.
  [8-pause-keeps-error-text.txt](verifier/evidence/8-pause-keeps-error-text.txt)
- Output, head:
  `pause -> exit 0; planning files holding the transcript's full path: ['4-batch/STATUS.json', '4-batch/STATUS.md', '4-batch/batch.json']`
  `batch.json summary[0]: Spent: unknown (no priced calls in Foreman transcript: <world>\cp\p\uuid-fore.jsonl)`
- A batch must be paused before `close --unpriced`, so this is on the flag's own path. Those files
  are in the planning folder, which is published.
- Base gives the same output: not introduced by this change. The specification asks for no new
  rule on `pause`, and its public wording covers the close's record, `batch-NN.md` and `Spent:`
  lines, which pass (S4). The sentence says more than that.
- Known gaps names two other unchanged places that keep a path (priced close, `--stopped`), not
  this one.
- What fixes it: limit the sentence to what an unpriced `close` records, and add a Known gap for
  `pause`. Worth an item of its own: the path holds the home folder and the user name.

## Specification, run

### S1. Lookup of a recorded id: PASS (7831e885)

- `chantier cost`, `chantier status --refresh`; [1-lookup.txt](verifier/evidence/1-lookup.txt)
- Base, bare id recorded, `mcp:` stored: exit 4, `the Foreman's thread: not in T3 Code's store`.
- Head, same: `batch-01: $0.130 over 10 model calls`, the same as with the full id; `Driver T3 Code
  task: $0.065`; `record spent_usd: 0.1302`; the recorded id unchanged.
- Head, stored only as `mcp:launch:<id>`, `import:claudeAgent:<id>`, `acp:<id>`, `mcp:<id>-2`,
  `<id>-2`, `x<id>` or `MCP:<id>`: each still `not in T3 Code's store`. An exact thread id and a
  session uuid each win over the `mcp:` form. A prefixed id gets no second prefix.

### S2. Refusal of an unpriceable T3 Code batch: PASS (7831e885)

- `chantier close`, `chantier close --yes`; [2-3-refusal-flag.txt](verifier/evidence/2-3-refusal-flag.txt)
- Seven causes (thread gone, provider codex, store missing, store not as read, transcript gone,
  store locked, replaced Foreman). Base: `close --yes -> exit 0; closed=True; cost_usd=None`.
- Head: both exit 2, `cannot close batch-01: its final cost cannot be priced (...). Nothing was
  deleted.` then `Fix that cause and run chantier close again. Only on the user's yes ... chantier
  close --unpriced ... chantier close --unpriced --yes.`; `files unchanged=True (21 files), folders
  unchanged=True`.

### S3. The flag: PASS (7831e885)

- `chantier close --unpriced [--yes]`; files 2-3 and [3-flag-limits.txt](verifier/evidence/3-flag-limits.txt)
- Without `--yes`: `Spent: unknown: <cause>`, `ask the user, then chantier close --unpriced --yes`,
  files and folders unchanged. With it: `cost_usd=None`, `cost_cause`,
  `closed_unpriced={cause, declared}`, and under Cost `- Closed with its final cost unknown, on the
  user's word: <cause>`. Base: `unrecognized arguments: --unpriced`.
- Refused, files unchanged: a priced batch, a Driver-thread floor, a no-price-model floor, a
  never-steered batch (`the flag covers only a batch whose final cost cannot be priced`).
- Not passed: a running held agent, a recorded stack agent, a batch not paused, a CR still held.
  `--stopped agent-drv --yes` alone is refused for pricing; with `--unpriced` it closes.

### S4. Claude Code and Copilot; nothing private in what an unpriced close keeps: PASS (7831e885)

- [4-claude-copilot.txt](verifier/evidence/4-claude-copilot.txt),
  [5-pages-gaps.txt](verifier/evidence/5-pages-gaps.txt),
  [5b-t3-privacy.txt](verifier/evidence/5b-t3-privacy.txt),
  [7-real-pause-then-close.txt](verifier/evidence/7-real-pause-then-close.txt)
- No transcript recorded, a replaced Foreman's transcript gone, a direct batch's recorded
  transcript gone, corrupt transcripts, a bad `chantier.yaml`, four Copilot helper failures: head
  refuses without the flag and closes with it; `private strings in batch-01.json: []`,
  `in batch-01.md: []`. Base refuses with no way.
- Direct batch, gone: `cost_cause='the Chief of Staff transcript is not found'`.
- Batch paused by the CLI itself, then closed: `archived files scanned: 2; with private strings: {}`
  (the pause's own text does not reach the archives).

### S5. Archived pages: PASS (7831e885)

- `status --refresh`, then `close`; [5-pages-gaps.txt](verifier/evidence/5-pages-gaps.txt)
- Unpriced: `$0.04, the last figure recorded, not final: the final cost is unknown.`; `at least
  $0.01, the last figure recorded, not final: ... 1 calls of mystery-model not priced.`; `The final
  cost is unknown; no figure was recorded.`; each `final_cost=False final_cost_unknown=True`.
- Priced, times masked: `base == head`: pages, record keys, `batch-01.md`.
- Base, unreadable thread: the page reads `$0.04.` as final.

### S6. Tests: PASS (7831e885)

- pytest on the five changed test files; [9-tests.txt](verifier/evidence/9-tests.txt)
- Head: `124 passed`. Base code with the head's tests: `15 failed, 72 passed, 1 error` (the error:
  `test_cost_receipt.py` cannot be imported, so its 22 new cases are not collected).
- Outside that file, 10 of the 25 new or changed cases pass on base by design (guards). The PR's
  box "they fail on the previous code" is not ticked; narrow its wording when ticking it.

### S7. Shipped card, host row and usage texts: PASS (7831e885)

- `git diff 0abd6260 7831e885`; `pytest test_card_homes.py test_brief.py test_host_rows.py` -> `117 passed`
- `references/foreman.md`: `foreman transcript <your transcript id> --epoch <n>`
  (`$CHANTIER host own-session-id`). `references/hosts/t3code.json`: `$T3CODE_THREAD_ID` exactly
  as printed, any prefix such as `mcp:` kept, never shortened, never added to.
- `commands/seat.py`: the diff changes two usage strings to `<transcript id>`, nothing else.
- Docs, close card, Chief of Staff card, protective rules, scorecard and scenario say the same.

### S8. This machine's T3 Code store, read-only: PASS (7831e885)

- The head's `open_store()`; [6-real-store.txt](verifier/evidence/6-real-store.txt); counts only.
- Run 7's Foreman: `rows with the bare id as thread id: 0`; `head thread_of(bare) is the mcp:
  thread: yes`; `head parts(bare) == parts(full): yes`; `priced: yes ... priced calls: 89; unpriced
  calls: 0`; `tasks the thread started: 9`, transcripts on disk 9. Base: `parts(bare) empty: yes`.
- No chantier command ran on a real batch; nothing was written under T3 Code's folder by this check
  beyond what a read-only SQLite open does.

## PR description, other claims (7831e885)

- As posted (`pull_request_read` #558, head `7831e885`): matches `work/pr-body.md`.
- Renders: the mermaid block parsed and drawn with mermaid 11 (`mermaid rendered`); sections,
  table, code block and the fold read well formed. No image. No `STALE` mark.
- Table "Before" column: confirmed at base (S2, S3, S4). "After": S2, S3, S4.
- Record block: S3, S5. Its "each CR page" line is the form with a figure; a CR with none reads
  `The final cost is unknown; no figure was recorded.` (not failed).
- Lookup graph: matches `T3Store._resolve` and S1.
- Autonomous decisions: lookup (S1), codex thread (S2), floor refused (S3), usage texts only (S7),
  last figure not final (S5), current Foreman gone still refused (3-flag-limits, `current-gone`).
  The public-wording one fails (D1).
- Known gaps reproduced ([3](verifier/evidence/3-flag-limits.txt),
  [5](verifier/evidence/5-pages-gaps.txt)): current Foreman gone; priced close keeps the Chief of
  Staff's path; `--stopped` keeps the full path; `final cost <cause>` first line; non-object
  metadata -> `AttributeError`; `a Explore subagent's transcript`. "No real T3 Code batch closed
  end to end": none was closed here either.
- Blast radius, revert: the base code reads a folder the head closed with `--unpriced`: `validate
  -> exit 0`, `open -> exit 0` ([10](verifier/evidence/10-base-reads-head-records.txt)).
- Changes: against `git diff --stat` (39 files), no delivered change left unmentioned. Size limit:
  `commands/cost/sessions.py` was 397 lines of a 400 limit; now 145, `chief.py` 292.
- Impacts: S2, S4. "No visual change": no web client file in the diff.
- "Review: approved at `7831e88`": the batch's record (`handoff`): `r3 approved at 0abd6260...,
  committed as 7831e885...`.

## Gates (not re-run, on the delegator's word)

- `work/gates/prepush-just-check-7831e88.log`, first line `uvx ruff@0.17.5 format --check skills
  scripts`; `3629 passed, 39 skipped`.
- `work/gates/prepush-eval-dry-run-7831e88.log`, first line `uv run --locked python
  evals/kit/dry_run.py`; `dry run: 34 of 34 cases as expected`; `.exit` is `0`.
- `handoff CR-565`: `before first push at 7831e88: just check: pass`, `... just eval-dry-run: pass`,
  `CI: ... just scenario (ubuntu) pass` (CI not judged here). Its box `long gate passed` is not
  ticked: no `gate scenario` pass is recorded at this head.
- "`just scenario` passed on the same file contents before the commit": `work/scratch/r3-scenario.exit`
  is `scenario exit 0` (written 10:52); no changed file was modified after 10:29; commit 10:58. This
  rests on file times, the log records no tree hash.
