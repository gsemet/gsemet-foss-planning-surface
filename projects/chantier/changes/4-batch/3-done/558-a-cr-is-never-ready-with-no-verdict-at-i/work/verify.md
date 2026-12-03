# Verify CR-558 — a CR is never ready with no verdict at its head after a restack

Head: 366767ed2ede54b0345e55ece7479a335a3c47cd

Move verified: the stack-driver's restack of the CR's one commit, `2c4ce9c` (old base `55ae4bb`, main) to
`366767e` (new base CR-556's head `c83fb21`), kind `conflict`, resolved in `topics/conflicts.md` and
`tests/test_brief_bytes.py`. Judged in the CR's worktree, clean, `git rev-parse HEAD` = the SHA above.
The previous `verify.md` (VERIFIED at `2c4ce9c`) is read; its claims are re-judged at this head or carried
below with the proof of why they still hold.

## Claim 0 — the CR's change to the code and the cards is the one judged at 2c4ce9c, bar the resolved hunks (judged at 366767e)

Commands (the changed lines only, `+`/`-` lines of each commit's own patch):
- `git diff 55ae4bb 2c4ce9c -- skills/chantier/scripts/cli/src | grep -E '^[+-][^+-]'` against
  `git diff c83fb21b 366767e -- skills/chantier/scripts/cli/src | grep -E '^[+-][^+-]'`: `cmp` says identical
  (29 lines): `commands/crs.py`, `declare/delivery.py`, `status/ready_line.py` carry the same change as at `2c4ce9c`.
- the same pair on `skills/chantier/references/stack-driver.md`: the same changed lines (one `+` line, md5 equal).
- `git range-diff c83fb21b..HEAD 55ae4bb..2c4ce9c`: the only differences are the two files the resolver named,
  `topics/conflicts.md` and `tests/test_brief_bytes.py`, plus context lines taken from CR-556 (its
  "(started with `brief <role> <cr>`, unchanged)" wording, which the CR-558 commit no longer rewrites).

## Claim 1 — `status` names a missing verdict at a ready CR's head (judged at 366767e)

Probe `<work>/verifier/probe.py` (the real `ready_lines` through the tests' own `_batch`/`_cr`/`_event` builders;
a ready CR, head `abc1234…`, PR recorded, a gate pass and a verdict VERIFIED at the old head `FROM` only), run
with the worktree's source (`PYTHONPATH=<W>/skills/chantier/scripts/cli/src;.`, the probe prints `code: worktree`);
output in `<work>/verifier/evidence/probe-head.txt`:

```
[no carry] handed back: 🟢 ready to merge CR-1 the-slug https://github.com/o/r/pull/11 | owed before the merge: no verdict VERIFIED at abc1234 | long gate CR-1 at abc1234: passed | `help merge`
[carry at head] handed back: 🟢 ready to merge CR-1 the-slug https://github.com/o/r/pull/11 | long gate CR-1 at abc1234: passed | `help merge`
[VERIFIED at head] handed back: 🟢 ready to merge CR-1 the-slug https://github.com/o/r/pull/11 | long gate CR-1 at abc1234: passed | `help merge`
[NOT VERIFIED at head] handed back: 🟢 ready to merge CR-1 the-slug https://github.com/o/r/pull/11 | owed before the merge: no verdict VERIFIED at abc1234 | long gate CR-1 at abc1234: passed | `help merge`
[release CR with PR] handed back: 🟢 ready to merge CR-1 the-slug https://github.com/o/r/pull/11 | long gate CR-1 at abc1234: passed | `help merge`
```
Seven characters of the head; the icon and word (`ready to merge`) unchanged; the item is listed for the two
cases with no verdict at the head and not for a carry, a VERIFIED, or a release CR with a PR.

Before (the main checkout, `55ae4bba` = the old base, `evidence/probe-before.txt`, `code: main checkout`): the
same five lines, none with an `owed before the merge: no verdict` item.

The head's tests of this item pass (Claim 4).

## Claim 2 — a second `--conflict` ship at the same head voids nothing more (judged at 366767e)

Same probe, events `ship --conflict` at A, `verdict VERIFIED` at A, `carry` at A (`verdict_from` = old), then a
second `ship --conflict` (A = `a`×40, B = `b`×40), the real `conflict_cut`, `judged_verdict`, `carry_at`:

```
HEAD 366767e   second --conflict ship at same head A: cut=0 verdict=set carry=set
HEAD 366767e   second --conflict ship at new head B:  cut=3 verdict=None carry=None
BEFORE 55ae4bba second --conflict ship at same head A: cut=3 verdict=None carry=None
BEFORE 55ae4bba second --conflict ship at new head B:  cut=3 verdict=None carry=None
```
The first `--conflict` ship at a head still cuts (cut=0 is that first ship's own index; a new head cuts again, as
before); the same head again cuts nothing more.

## Claim 3 — help text, the cards and the byte budget (judged at 366767e)

- `chantier ship --help` with the worktree's source: `--conflict  the rebase this ship follows resolved a conflict
  (whoever resolved it): the first ship with \`--conflict\` at a head cuts, so no pass and no verdict from before
  carries, here or later; a later one at the same head cuts nothing more; the ship event records \`conflict: true\``.
  (The main checkout's text, before: "no pass and no verdict from before carries, here or later; …".)
- `git diff c83fb21b HEAD -- skills/chantier/references`: `topics/conflicts.md` now reads "…takes `--conflict`:
  the first such `ship` after the resolved rebase voids every earlier pass, verdict and carry, so gate and verifier
  run again; the same head shipped again with `--conflict` voids nothing more. The same head shipped again without
  the flag clears nothing." (the CR-556 `(started with … unchanged)` bullets survive the resolution untouched);
  `stack-driver.md`'s `Never:` list gains "cut a `ship` output with `tail`, `head` or any filter: read it whole; its
  `off:` and `carried:` lines are the record's facts;". No other card, `roles.yaml` or agent file changed
  (`git diff c83fb21b HEAD --stat` lists the nine files of the commit).
- Byte budget, `pytest tests/test_brief_bytes.py -s` at the head: `brief-bytes role=stack-driver bytes=7848`,
  `cr-driver bytes=8299`, `release-driver bytes=7668`. The limit, after CR-556's own raise to 7,800 on this base:
  `"stack-driver": 7_900` (7,848 fits; the line adds 128 bytes, and 7,800 would fail). The test's docstring names
  CR-558. A deviation from the specification's arithmetic, noted and not a failure: "the line's bytes rounded up to
  the next 100" on CR-556's 7,800 would give 8,000; the resolver took the smallest figure that holds (7,900), which
  is the stricter limit, the measured figure under it, and keeps the guard's purpose. `cr-driver` 8_300 and
  `release-driver` 7_700 are CR-556's, unchanged by this CR.

## Claim 4 — the tests, at the head and on the old code (judged at 366767e)

- At the head (worktree source): `pytest tests/test_ready_line.py tests/test_carry_restack.py tests/test_judge.py
  tests/test_brief_bytes.py tests/test_card_homes.py tests/test_card_names.py` → `142 passed in 39.51s`.
- The same command with the main checkout's code (`55ae4bba`, the old base; the head's tests run against it) →
  `7 failed, 135 passed`: `test_ready_line.py::test_a_ready_cr_with_no_verdict_at_its_head_owes_one[cr0, cr3, cr4,
  cr6]`, `test_carry_restack.py::test_a_second_conflict_ship_at_the_same_head_voids_nothing_more[aaaa…-True]`, and
  `test_judge.py::test_a_stack_crs_judge_ends_with_the_stacks_step[crs0, crs1]` (those two tests, edited by this CR to hold a VERIFIED verdict, fail on the old code with `assert ([] == ['next: note to the stack driver agent-s: CR-3 … ready with a PR, not stacked yet …'])`; I did not trace why, and they pass at the head). The cases that expect no item or a void pass on both, as they should.
- The resolver's fast gate: `work/conflict-resolver/conflicts.md`: `just check` 3530 passed, 39 skipped; read, not
  re-run (CI's `just check` below covers the full run at this head).

## Claim 5 — the PR's checks and the long gate (judged at 366767e)

- `gh pr view 541 --json headRefOid,isDraft,baseRefName`: `headRefOid` `366767ed2ede54b0345e55ece7479a335a3c47cd`,
  draft, base `chantier/batch-33/cr-556-a-worker-gets-its-brief-unchanged-from-e`.
- `gh pr checks 541`: `just check` macos 12m10s, ubuntu 3m51s, windows 16m31s, `just eval-dry-run` 1m37s,
  `just scenario` 7m37s: all pass.
- The long gate, run here (no pass at this head existed, the earlier one was at `2c4ce9c`):
  `chantier gate CR-558 scenario`, log `work/gates/20261202-220134.log`, first line
  `gate CR-558 branch chantier/batch-33/cr-558-a-cr-is-never-ready-with-no-verdict-at-i head 366767ed2ede54b0345e55ece7479a335a3c47cd`,
  last line `result: pass at 366767ed2ede54b0345e55ece7479a335a3c47cd`; nine units, every check ok; three units
  (`stack`, `release`, `surface-board`) over their time budget (`WARN … over its budget`), a time warning on this
  machine that the gate does not fail on and that no check of this CR touches.
- `just eval-dry-run` at `2c4ce9c` (`work/gates/eval-dry-run-2c4ce9c.log`: `dry run: 31 of 31 cases as expected`)
  is carried from `2c4ce9c`: the `src/` change is byte-identical (Claim 0); CI's `just eval-dry-run` is green at this
  head (above).

Not checked: the scenario was not extended with a second same-head `--conflict` step (the specification allows it
only where a step exists); no screenshot is owed (no pane or `STATUS.json` field changed). The scratch probe's
folder holds no secret and no home path (`probe-head.txt`, `probe-before.txt` print `worktree`/`main checkout`).

VERIFIED
