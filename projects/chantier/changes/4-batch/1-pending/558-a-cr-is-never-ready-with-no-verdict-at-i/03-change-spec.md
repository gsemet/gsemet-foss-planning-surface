# A CR is never ready with no verdict at its head after a restack

## Goal

A CR that is handed back `ready` must never reach the user's merge with no verdict VERIFIED at its
head, and the steering session must see the gap before it asks. In eval run 6, CR-102's stack
driver re-shipped with `--conflict` twice after the Verifier's verdict. `conflict_cut` voids every
earlier pass, verdict and carry; the patch-ids were identical after the rebase, but `ship` printed
`off: no long gate passed at bab09c6` and no `carried:` line, the driver cut that output with
`tail`, and the PR merged with no VERIFIED verdict at its head (audit C7).

`handback ready` already refuses a missing verdict (`handback_refusals`, `commands/driver_checks.py`), so the route to `ready` with no verdict is a `ship` after the hand-back: a stack driver's re-`ship` records a new `head` while the status stays `ready`. Whether run 6's two `--conflict` ships were at one head or two is not proved by the repository (the audit's C7 text and the events of the run were not kept); item 1 catches both, item 2 only the same-head case.

Three small changes, one for each link of that chain: the `handed back:` line names the missing
verdict; a second `--conflict` ship at a head that already had one stops voiding; the stack
driver's card forbids cutting a `ship` output.

## What changes

### 1. The `owed before the merge` clause names a missing verdict

File: `skills/chantier/scripts/cli/src/chantier/status/ready_line.py`, function `owed()`.

- For a CR whose record status is `ready` and whose `head` is recorded, `owed()` adds one item,
  `no verdict VERIFIED at <head7>` (seven characters, as the gate item's `{c.head[:7]}`), when
  neither of these covers the head: the last verdict recorded at the head is `VERIFIED`, or a
  `carry` event with a `verdict_from` is recorded at the head. That is the test
  `status/advice.py` already makes in `_verified` (`last_verdict(events, head) == "VERIFIED"` or
  `carry_at(events, head, "verdict_from")`), so the `handed back:` line and `next` agree. Reuse
  those two functions from `commands/crs.py`; do not copy the logic.
- No git, no forge: the line is read from the record and the events only, as `ready_line.py`'s
  docstring says. A carry that git proved by exact patch-ids is the `carry` event `ship` recorded;
  where it is recorded at the head, the item is not listed (answer Q2). `owed()` never proves a
  carry itself.
- A release CR with a PR recorded (`c.kind == "release" and c.pr`) is exempt: its hand-back needs
  no verdict (`prepared` in `commands/driver.py`'s `handback`, `handback_refusals`).
- The item sits with the other items of the clause (`owed before the merge: …; …`), after the
  long-gate item and before the orders' items, one wording for every CR. Its wording is settled (answer Q5): no `(<who>)` suffix.
- Nothing is run: no verdict, no verifier, no ask, no merge decision. The CLI lists, the steering
  session judges (answer Q3). The verdict test is `handback`'s, not cut-aware at the same head (answer Q6).
- Rails and the `batch:` line are unchanged: a ready CR that owes only a verdict still prints
  `ready to merge`'s icon and word as today; the clause is what the user and the steering session
  read. (No `batch:` figure counts verdicts.)

### 2. A second `--conflict` ship at the same head voids nothing more

File: `skills/chantier/scripts/cli/src/chantier/commands/crs.py`, function `conflict_cut()`; its
docstring says so.

- Today `conflict_cut` returns the index of the CR's last `ship` event with `conflict: true`.
  After the change it returns the index of the last such event whose head no earlier `ship
  --conflict` of the CR already had (`same_head`, the full SHA or a recorded prefix). A `--conflict`
  ship at a head that already had one does not move the cut.
- Consequence, with no other change: a verdict, a gate pass or a carry recorded after the first
  `--conflict` ship at a head survives a second `--conflict` ship at that head. `carry_at`,
  `judged_gate`, `judged_verdict` and `_voided` (`commands/driver_checks.py`) all go through
  `conflict_cut`, so the one change covers them.
- Unchanged (answer Q1): the first `--conflict` ship at a head still voids every earlier pass,
  verdict and carry, as the safe default; a `--conflict` ship at a new head (a new rebase) is a new
  cut; the same head shipped again without the flag clears nothing, as today.
- `ship` itself: unchanged but for this. It still skips `ship_carry` when `--conflict` is given and
  still records `conflict: true` on the event. The `--conflict` help text in
  `declare/delivery.py` ("no pass and no verdict from before carries, here or later") is changed
  to say that the cut is made by the first ship with `--conflict` at a head, and a later one at the
  same head cuts nothing more.

### 3. The cards

- `skills/chantier/references/topics/conflicts.md`: the bullet "Every `ship` after a rebase with
  a resolved conflict … takes `--conflict`: it voids every earlier pass, verdict and carry …" says
  that the cut is made by the first `ship` after the resolved rebase only: the same head shipped
  again with `--conflict` voids nothing more. Its next sentence ("The same head shipped again
  without the flag clears nothing") stays true and stays.
- `skills/chantier/references/stack-driver.md`: one line in its `Never:` list: never cut a
  `ship` output with `tail` or `head` (or any filter): read it whole; its `off:` and `carried:`
  lines are the record's facts. The card's byte budget: the stack-driver brief is limited by
  `BRIEF_BYTES["stack-driver"]` in `tests/test_brief_bytes.py` (7,400); if the line pushes the
  brief over, raise that figure by the line's bytes rounded up to the next 100 and name this CR in
  the test's docstring, as the earlier raises do. No other card changes; `cr-driver.md`'s
  counterpart is not asked for.
- Repository text stays in English; no new help topic; `roles.yaml` and the agents' files are
  untouched (a role's contract lives in the cards). `topics/conflicts-early-push.md` was checked and is unchanged. Same-file items, whichever merges first: CR-552 (`status/ready_line.py`), CR-553 and CR-554 (`test_brief_bytes.py`), and the inbox CR on T3 waits (`stack-driver.md` and the byte measures): the byte raise is relative (this line's bytes, rounded up to the next 100), so it survives any order.

## Decisions of `02-answers.md`

- Q1 Scope is the three points above and nothing else. `conflict_cut` still voids a verdict at the
  first ship after a resolved rebase (the safe default); the idempotence rule stops only a second
  `--conflict` ship at the same head from voiding again.
- Q2 The owed line names the missing verdict by head, seven characters; a carry that git proves
  by exact patch-ids still covers the head and lists nothing.
- Q3 Nothing is auto-run (no auto verdict); the CLI advises, the steering session judges.
- Q4 Tests are parametrized on a prepared state: a verdict at the old head plus a restack, with
  and without a carry.
- Q5 (taken for the owner) The item reads `no verdict VERIFIED at <head7>`, no suffix.
- Q6 (taken for the owner) The verdict test stays `handback`'s (not cut-aware at the same head).
- Q7 (taken for the owner) A second `--conflict` ship at the same head prints no extra line.

The owner's order of 2026-12-02 stands for the whole CR: fix, then run again, with solid support
of T3 Code. No questions are put to the owner; the open points below go to the Chief of Staff.

## Out of scope

- No auto-run of a verifier or of a verdict (answer Q3). No refusal added to `handback`, `ship`, `stack
  --out-of-draft` or the merge path, and no change to `rails.py`, `judge` or `next` wording: the
  request asks for a line only.
- No change to what a clean restack carries (`ship_carry`, `carry_reason`, the patch-id proof) and
  none to `--conflict` on a new head: a second `--conflict` ship at a different head is a new cut,
  as before. Run 6's own sequence (two `--conflict` ships at two heads after a clean patch-id
  match) is caught by item 1's line, not by item 2.
- No change to the web board, the pane or `STATUS.json` fields (the clause is in the `status` line
  only); no screenshot is owed.
- No new CLI command, no change to the forge, to git or to the hub.

## Evidence

Tests are few, parametrized and fast, calling the CLI in-process on a prepared state
(`skills/chantier/scripts/cli/tests/`).

1. `test_ready_line.py` (the `owed` clause): one parametrized test on a ready CR built with
   `_cr`/`_event`: the head `HEAD` after a restack, a `verdict` event VERIFIED at `FROM`:
   - no carry: the line holds `owed before the merge: … no verdict VERIFIED at abc1234`;
   - a `carry` event at `HEAD` with `verdict_from=FROM`: no such item;
   - a `verdict` VERIFIED recorded at `HEAD`: no such item;
   - a `verdict` NOT VERIFIED at `HEAD`: the item is listed;
   - a release CR with a PR: no such item.
   The item shows seven characters of the head.
2. `test_carry_ship.py` or `test_carry_restack.py` (one parametrized test on the events): `ship
   --conflict` at head A, a verdict VERIFIED at A, then a second `ship --conflict` at A: the verdict
   still stands (`judged_verdict`, `carry_at`, and `driver_checks._verdict_missing` return what
   they did before the second ship); the same events with the second `--conflict` ship at a
   head B: the verdict is voided, as before.
3. The scenario (`scenario/run_scenario.py`, which already ships with `--conflict` and checks the
   refusal `does not carry: the rebase resolved a conflict`) keeps passing; add its second
   `--conflict` ship at the same head only if a step already exists there to extend.
4. `just check` passes on Linux, macOS and Windows; `test_brief_bytes.py` passes (item 3's byte
   figure). The CLI change is under `src/`, so the Driver also runs `just eval-dry-run`, and the
   long gate `scenario` covers the PR.
5. The two cards are read by their tests (`test_card_homes.py`, `test_card_names.py`); a guard of a
   shipped file reads it at the head under test.
