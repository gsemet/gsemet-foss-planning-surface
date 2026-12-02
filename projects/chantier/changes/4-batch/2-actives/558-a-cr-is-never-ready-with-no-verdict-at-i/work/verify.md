# Verify CR-558 — a CR is never ready with no verdict at its head after a restack

Head: 2c4ce9cf589314ae72b81a39041638bca242d96a

Verified in the CR's own worktree (clean, at that head; `git rev-parse HEAD` = the SHA above) and,
for the "before", in a detached worktree of `origin/main` (55ae4bba) under the scratch folder.
The scratch planning project is its own git repository; every call below names it by running with
it as the working folder (never the live project). Paths are shortened (`<scratch>`, `<W>`).

## Claim 1 — `status` names a missing verdict at a ready CR's head (judged at 2c4ce9c)

Prepared state (`<scratch>/mk.py`): CR-1 `ready`, head `abc1234…`, PR recorded, a long-gate pass at
the head, and a verdict VERIFIED only at the old head `def5678…` (the restack). Command, from the
scratch repo: `chantier status` (code of `<W>`), the `handed back:` line:

- no carry, no verdict at the head:
  `handed back: 🟢 ready to merge CR-1 the-slug https://github.com/o/r/pull/1 | owed before the merge: no verdict VERIFIED at abc1234 | long gate CR-1 at abc1234: passed | \`help merge\``
- a `carry` event at the head with `verdict_from=def5678…`: no item
  (`… /pull/1 | long gate CR-1 at abc1234: passed | …`)
- a `verdict` VERIFIED at the head: no item (same line as above)
- a `verdict` NOT VERIFIED at the head (after the old VERIFIED): the item is listed
  (`… | owed before the merge: no verdict VERIFIED at abc1234 | …`)
- a release CR (`kind: release`) with a PR: no item
  (`… | long gate CR-1 at abc1234: passed | …`)

Before (base code `55ae4bba`, same events, first case): `handed back: 🟢 ready to merge CR-1 the-slug
https://github.com/o/r/pull/1 | long gate CR-1 at abc1234: passed | \`help merge\`` — no item.
The item shows seven characters of the head; it sits after the long-gate clause position and before
the orders; the status icon and word are unchanged (`ready to merge`).

## Claim 2 — a second `--conflict` ship at the same head voids nothing more (judged at 2c4ce9c)

Events: `ship --conflict` at A, `verdict VERIFIED` at A, `carry` at A (`verdict_from` = old), then a
second `ship --conflict`. Probe `<scratch>/ev/probe.py` calling the real `conflict_cut`,
`judged_verdict`, `carry_at`, `driver_checks._verdict_missing` (A = `a`×40, B = `b`×40):

At head `2c4ce9c`:
```
second --conflict ship at A (same): cut=0 judged_verdict=set carry_at=set _verdict_missing=('', 'cccc…')
second --conflict ship at B (new):  cut=3 judged_verdict=None carry_at=None _verdict_missing=('refused: no verdict VERIFIED at bbbb… (the verdict VERIFIED at aaaaaaa does not carry: the rebase resolved a conflict) (the last verdict there: none)', '')
```
Before (same probe, `PYTHONPATH` on the base source):
```
second --conflict ship at A (same): cut=3 judged_verdict=None carry_at=None _verdict_missing=('refused: no verdict VERIFIED at aaaa… (the verdict VERIFIED at aaaaaaa does not carry: the rebase resolved a conflict) (the last verdict there: VERIFIED)', '')
second --conflict ship at B (new):  cut=3 judged_verdict=None carry_at=None _verdict_missing=(refused …, '')
```
So the same-head second ship no longer cuts; a ship at a new head B voids as before.

## Claim 3 — help text, cards, byte budget (judged at 2c4ce9c)

- `chantier ship --help` (head): `--conflict  the rebase this ship follows resolved a conflict (whoever resolved it): the first ship with \`--conflict\` at a head cuts, so no pass and no verdict from before carries, here or later; a later one at the same head cuts nothing more; the ship event records \`conflict: true\``.
- `git diff origin/main -- skills/chantier/references`: `topics/conflicts.md` says "the first such `ship` after the resolved rebase voids every earlier pass, verdict and carry … the same head shipped again with `--conflict` voids nothing more. The same head shipped again without the flag clears nothing."; `stack-driver.md` `Never:` list gains "cut a `ship` output with `tail`, `head` or any filter: read it whole; its `off:` and `carried:` lines are the record's facts;" (128 bytes with its newline). No other card, `roles.yaml` or agent file changed.
- Stack-driver brief measured by `test_brief_bytes.py -s`: base 7373 bytes, head 7501 (+128). `BRIEF_BYTES["stack-driver"]` 7400 → 7600 (128 rounded up to the next 100 = 200); 7501 > 7400, so the raise is needed, and the docstring names CR-558.

## Claim 4 — the new tests fail on the base code and pass at the head

At head (`<W>/skills/chantier/scripts/cli`): `pytest tests/test_ready_line.py tests/test_carry_restack.py tests/test_judge.py tests/test_brief_bytes.py tests/test_card_homes.py tests/test_card_names.py` → `128 passed in 21.36s`.

Head's four test files copied over the detached base, run against the base source: `5 failed, 92 passed`:
`test_ready_line.py::test_a_ready_cr_with_no_verdict_at_its_head_owes_one[cr0-events0-True]`, `[cr3-events3-True]`, `[cr4-events4-True]`, `[cr6-events6-True]`, and `test_carry_restack.py::test_a_second_conflict_ship_at_the_same_head_voids_nothing_more[aaaa…-True]` (the base's `status` prints no item; the base's same-head second ship voids). The cases that expect no item or a void pass on both, as they should.

## Claim 5 — the PR's checks and the long gate (cited, not rerun)

- `gh pr checks 541`: `just check` ubuntu 3m50s, windows 16m6s, macos 15m21s, `just eval-dry-run` 2m19s, `just scenario` 8m3s: all pass; `gh pr view 541` → headRefOid `2c4ce9cf589314ae72b81a39041638bca242d96a`, draft, base `main`.
- Local long gate `work/gates/20261202-210456.log`, first line: `gate CR-558 branch chantier/batch-33/cr-558-… head 2c4ce9cf589314ae72b81a39041638bca242d96a`; last line `result: pass at 2c4ce9cf589314ae72b81a39041638bca242d96a`.
- `work/gates/eval-dry-run-2c4ce9c.log`: `dry run: 31 of 31 cases as expected`.

Not checked: the scenario was not extended with a second same-head `--conflict` step (the spec allows
that only if a step already exists); no screenshot is owed (no pane or STATUS field changed).

VERIFIED
