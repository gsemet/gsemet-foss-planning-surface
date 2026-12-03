# T3 Code leaves no merged worktree; a repeated merge records nothing

## Goal

At the end of a batch on T3 Code, a merged CR whose Driver has handed back leaves no worktree and
no branch. A second `order merged` on a CR already merged says so and records nothing.

Source: eval run 7 (real-foreman, T3 Code, Windows, stack batch, 2026-12-03, frozen head
`36f7d4b`), findings 4 and 10 of `evals/results/real-foreman-2026-12-03-run7.md` (PR #552).

## Why CR-561 did not apply in run 7 (proven, answers Q1)

**The run did not execute CR-561's code. It executed a cached build made before CR-561 existed.**
Neither T3 Code, the stack mode nor the delegated-task agent ids are the cause.

From the run's record (`events.jsonl`, `batch.json` before `close`, and the transcripts):

- The five CR leases had ended, each at its Driver's hand-back, all before the merge: CR-103
  01:10:49Z, CR-102 01:13:00Z, CR-101 01:13:13Z, CR-104 01:20:05Z, CR-105 01:23:34Z.
- The Chief of Staff ran `order merged` (no `--epoch`) for the five at 01:29:04 to 01:29:06Z, with
  no stack driver recorded (cleared at 01:28:37Z).
- CR-561's `merge_done` (`rails_release.py`), given an ended lease, sets `agent` to none and logs
  an `agent` event. No such event was logged, and the five merged entries kept their `agent`.
- The end-of-batch cleanup ran, printed `cleanup: <cr> kept: agent thread:delegated-task:… still
  held` for the five, and the batch paused.
- Every call was `uvx --from <chantier checkout> chantier --skill <checkout>/skills/chantier …`
  (plugin mode: the sandbox project is not chantier).

From the machine's uv cache, read on 2026-12-03 after the run:

- `uvx --offline --from <chantier checkout>` still serves a build with no `commands/tidy.py` and
  a `merge_done` that does not clear the agent.
- That build was made on 2026-12-02 at 15:59Z. The timestamp uv stores with it is the checkout's
  `pyproject.toml` modification time, unchanged since: the checkout then moved to `36f7d4b` with
  no rebuild.
- Every `.py` file in it equals the source tree at `55ae4bba` (no difference). CR-561
  (`1fb9d3eb` in the run's head, `309b2113` on `main`) is not in it.
- The cards were read live from the checkout (`--skill`), so the run mixed new cards with old code.

On `main`, read from the code, the run's record shape is handled: `merge_done` clears the agent of
each CR whose lease ended, and `commands/tidy.py` then removes its worktree and branch. **No change
to the cleanup is owed.** What this CR adds for finding 4 is the test that holds this.

The stale build itself is the inbox item `plugin-mode-uvx-build-stays-stale-when-c`. This CR does
not fix it (question 1).

## What changes

### CLI: a repeated `order merged` records nothing (finding 10, answers Q3)

Today `orders_apply._merged` answers `<cr> already merged`, but `orders._ordered` then calls
`_record_order` all the same. In run 7 that added O-6 to O-10, each with an `order` event.

When `order merged` names a CR whose status is already `merged`:

- it prints `<cr> already merged` (the text is unchanged) and exits 0;
- it records nothing: no entry in the batch's `orders`, no event, `batch.json` unchanged;
- it prints no `[chief-of-staff→foreman] order O-k: …` line, since there is no order to name;
- this holds in both forms (with and without `--epoch`), on a running and on a paused batch.

The check is made under the batch lock, as today (`check_merged`, `orders_merged.py`). Existing
refusals stay: a stale epoch, an unknown CR, a cancelled or abandoned CR. The read-only `next:`
line that `next_lines.order` adds for the steering session may still follow. A first
`order merged` is unchanged, and so is every other order kind.

Files: `skills/chantier/scripts/cli/src/chantier/commands/orders.py` (`_ordered`) and, as needed,
`orders_apply.py` (`_merged`) and `orders_word.py` (`Word`).

### Cards and docs

- `skills/chantier/references/topics/order-verbs.md`, the `order merged <cr>` line: on a CR already
  merged nothing is recorded and there is no line to send.
- `scenario/README.md`, the line "`order merged <cr>` twice": the second also records nothing. In
  `scenario/run_scenario.py`, the matching check also asserts that the second call adds no order.
  Check that no later step of that unit relies on the order numbers.
- `references/topics/watcher-events.md` ("`already merged` is harmless") stays true.

### Test (answers Q4)

One test in `skills/chantier/scripts/cli/tests/test_batch_end_routes.py` (parametrized with the
existing helpers `started`, `handed_back`, `merge`, `exists`), in run 7's record shape:

- a stack batch with real worktrees, its record's host `t3code`, steered by a Foreman;
- each CR with a recorded agent of the form `thread:delegated-task:…`, handed back (lease ended),
  ready;
- the stack driver cleared before the merge;
- `order merged` for every CR, bottom first, without `--epoch` (the Chief of Staff, as in the run).

It asserts: each merged CR's `agent` is none; every worktree and branch is gone; no `kept:` line
and no `still held`; the batch is paused. Then it repeats `order merged` for every CR, with and
without `--epoch`, and asserts: exit 0, `<cr> already merged`, no order line, and the batch's
`batch.json` and `events.jsonl` byte-identical to before the repeat.

Before the fix the test fails on the repeat (orders are added). Its cleanup assertions already pass
on `main` (question 4).

## Rails kept (answers Q2)

`commands/tidy.py` is not changed: no `--force`; a CR whose Driver has not ended, or whose worktree
is dirty, is kept and named; only the batch's merged CRs; chantier stops no process. The existing
tests of these rails stay green.

## Out of scope

- The stale plugin-mode `uvx` build (`plugin-mode-uvx-build-stays-stale-when-c`).
- The eval's launch steps (`eval-launch-syncs-the-frozen-checkout`).
- The audit's J14 check (`evals/kit/audit.py`): unchanged.
- A release CR whose release PR merged and is queued again (question 3).
- Repairing records already written by the old build.
- Run 7's other findings.

## Evidence

- The new test fails at the PR's base on the repeated-merge assertions and passes at the head.
- Once, not committed: with the agent-clearing lines of `merge_done` removed, the same test fails
  on the cleanup assertions. The PR quotes that output.
- The PR body states the cause above, so a reader does not take finding 4 as a code defect fixed
  here.
- `just check` and `just eval-dry-run` at the head; the long gate as AGENTS.md says for a change to
  the CLI and the cards (the pipeline's `just scenario (ubuntu-latest)`, and the local Windows run
  where the batch's mode owes it).

## Questions for the Chief of Staff

1. **The next eval run would fail J14 again.** On this machine `uvx --from <checkout>` still serves
   the build of `55ae4bba`, so a re-run would also test none of the CLI changes merged since
   (CR-561, the stack upkeep, the stack-overdue watch, the board's start fix, among others). This
   CR does not change that, and `eval-launch-syncs-the-frozen-checkout` covers the checkout's
   `.venv`, not this build. Take `plugin-mode-uvx-build-stays-stale-when-c` into batch-33, or give
   the eval launch a step, before the re-run? Recommended: yes, one of the two, with a check at
   launch that the build `uvx` serves is the head under test.
2. **Run 7's other findings were observed on that old build.** Should each CR filed from them be
   checked against `main` before it is built? Recommended: yes.
3. **A release CR is not covered by Q3.** After its release PR merges, the CR is `queued` again,
   not `merged`, so (read from `check_merged` and `release_merged`, not tried) a second
   `order merged` records again. Recommended: leave it out here and file it.
4. **Q4 "fails before the fix"** holds for the test as a whole through the repeated merge only,
   since `main` already cleans. Is the once-only removal of `merge_done`'s clearing enough proof
   for the cleanup half? Recommended: yes.
