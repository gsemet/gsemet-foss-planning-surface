# CR-607 verification

Head: 9c1d894a9fa83af979349b80b31a20320b18d744

Base: 232d91e5 (origin/main). PR https://github.com/gsemet/chantier/pull/626 (open, draft, head 9c1d894a).
`git rev-parse HEAD` in `<WT>` gave the head above; `git status --short` was empty.
Every claim below is judged at 9c1d894. None is carried.

## How the claims were run

The real CLI of `<WT>` (`<WT>/.venv/Scripts/python.exe`), never the prompt's `$CHANTIER` line, on
throwaway projects under `<CR>/work/scratch/v/` (own repository, bare origin, fake `gh`, own config
folder), driven by `work/verifier/harness/h.py` and `h_next.py`. Each project's long gate was named
`tests` and ran `git --version`: the only `gate` calls I made. I ran neither the CR's own gate, the
scenario nor the whole suite. Full logs: `work/scratch/v/{stack,parallel,nogate,release,next}.log`
(`<WT>` and `<CR>` below stand for the full paths).

Stack: A=CR-101, M=CR-103, T=CR-104 gated and verified, then X=CR-102 inserted between A and M,
M restacked onto X and T onto M by clean rebases, each shipped.

## 1. A top that crossed an inserted CR owes the run (VERIFIED)

`chantier ship CR-104 https://github.com/acme/demo/pull/42 --lease 1` (exit 0):

    carried: long gate and verdict from b3a98ec (clean rebase onto chantier/batch-01/cr-103-m-middle); run owed at f50963c: CR-102, CR-103 below since b3a98ec

`events.jsonl`, the `carry` of CR-104: `"gate_from": "b3a98ece...", "gate_across": ["CR-102", "CR-103"]`.
`chantier handoff CR-104`, the Driver's facts box, unchecked:

    [ ] long gate passed (carried from b3a98ec; run owed across CR-102, CR-103)

`chantier status --refresh --epoch 1`, the row, batch STATUS.md and STATUS.json:

    CR-104 working r0/3 .../pull/42 | long gate carried from b3a98ec; run owed (across CR-102, CR-103) | step: CI
    STATUS.md row: | carried from b3a98ec; run owed (across CR-102, CR-103) |
    STATUS.md step: - [x] Long gate carried from b3a98ec; run owed (across CR-102, CR-103)
    STATUS.json gate: "state": "carried", "owed_across": ["CR-102", "CR-103"], "owes_run": true

After `handback ... ready` (accepted; its `handback` event holds `gate_from` and the same `gate_across`):

    [driver CR-104->foreman] hand-back ready to merge, long gate and verdict carried from b3a98ec (...); run owed at f50963c: CR-102, CR-103 below since b3a98ec .../pull/42
    batch line: long gate owed: CR-104 (its Driver)
    handed back: ready to merge CR-104 t-top .../pull/42 | owed before the merge: its long gate passes at f50963c (its Driver) | long gate CR-104 at f50963c: not run (carried from b3a98ec across CR-102, CR-103) | `help merge`

`chantier next --epoch 1`, one due item and no other:

    due: CR-104 long gate owed at f50963c: its pass is carried from b3a98ec across CR-102, CR-103; take it back to run it (help local-gate)

`chantier judge CR-104 --local-gate --epoch 1`:

    local gate CR-104 at f50963c: not run (carried from b3a98ec across CR-102, CR-103)

`chantier judge CR-104 --epoch 1` (no flag): no local gate line.
`next <cr> --lease` (`next.log`, the top CR-103 of that world): before the restack,
`chantier next CR-103 --lease 1` gave `next: handback CR-103 ready ... --lease 1`; after the carry
across CR-102 it gave:

    next: the long gate at d770307: `gate CR-103 tests --lease 1`, or `--no-gate "<the project's rule>"` on the hand-back when the project's rules exempt CR-103

Then a real run clears it: `chantier gate CR-104 tests` -> `pass git --version at f50963c`; the box
reads `[x] long gate passed`, the row `long gate passed f50963c`, `long gate owed: none`, the due item
is gone (the stack's ask item is back), judge reads `local gate CR-104 at f50963c: passed`.
(The `take` before that gate was refused, `CR-104 still has an agent recorded (agent-4)`: the harness
had not cleared the scratch record; the gate ran from the worktree anyway.)

## 2. What git cannot read is shown owed, saying so (VERIFIED)

Same world, X's remote-tracking ref removed, T restacked and shipped:

    carried: long gate from f50963c and verdict from b3a98ec (...); what it crossed could not be read: origin/chantier/batch-01/cr-102-x-inserted cannot be read; run owed at 7063ce9
    carry event: "gate_across_unread"
    facts: [ ] long gate passed (carried from f50963c; what it crossed could not be read)
    row and STATUS.json: carried from f50963c; run owed (what it crossed could not be read), "owes_run": true
    long gate owed: CR-104 (its Driver)
    handed back: ... long gate CR-104 at 7063ce9: not run (carried from f50963c; what it crossed could not be read)
    due: CR-104 long gate owed at 7063ce9: its pass is carried from f50963c; what it crossed could not be read; take it back to run it (help local-gate)
    judge: local gate CR-104 at 7063ce9: not run (carried from f50963c; what it crossed could not be read)

## 3. A CR below the top names what it crossed and owes nothing (VERIFIED)

`chantier ship CR-103 .../pull/41 --lease 1`:

    carried: long gate and verdict from a4980b4 (clean rebase onto chantier/batch-01/cr-102-x-inserted); CR-102 below since a4980b4 (CR-104's run covers it)

    facts: [x] long gate passed carried from a4980b4 (clean rebase onto chantier/batch-01/cr-102-x-inserted), across CR-102
    row: long gate carried from a4980b4 (across CR-102)   STATUS.json: "owed_across": ["CR-102"], "owes_run": false
    handed back: ... long gate CR-103 at b21cb48: carried from a4980b4 (across CR-102)   (no owed item)

No due item for CR-103, not in `long gate owed:`; `judge CR-103 --local-gate` adds no clause for CR-103.

## 4. A restack onto a moved default branch stays carried as before (VERIFIED)

Parallel batch, main moved, CR-101 rebased and shipped (`parallel.log`):

    carried: long gate and verdict from 0fc4908 (clean rebase onto main)
    facts: [x] long gate passed carried from 0fc4908 (clean rebase onto main)
    STATUS.json: "text": "carried from 0fc4908", "owed_across": [], "owes_run": false
    judge CR-101 --local-gate: local gate CR-101 at 6971468: passed (carried from 0fc4908)

The `carry` event has no `gate_across` key.

## 5. `--no-gate` where a long gate is named (VERIFIED)

`chantier handback CR-102 ready .../pull/41 --no-gate "docs only" --lease 1` (exit 0):

    owed: if the project's rules ask a local run, local gate CR-102 at 0c03765: not run; --no-gate (docs only) does not stand for it (help local-gate)

`status --refresh --epoch 1`:

    long gate owed: CR-102 (its Driver)
    handed back: ... | owed before the merge: its local run at 0c03765, if the project's rules ask one (handed back --no-gate) | long gate CR-102 at 0c03765: exempt: docs only
    STATUS.json gate text: exempt: docs only

`judge CR-102 --local-gate --epoch 1`, the clause once:

    ask: ready-to-merge CR-102 p-two .../pull/41 no long gate: docs only local gate CR-102 at 0c03765: not run (handed back --no-gate)

`judge CR-102 --epoch 1`: `... no long gate: docs only`, no local gate clause.

Stack (`nogate.log`): with B's PR stacked on A, A handed back `--no-gate` gets no reminder, is not in
`long gate owed:` and gets no judge clause. B, with only CR-103 planned above (no PR), gets the
reminder, `long gate owed: CR-102 (its Driver)` and `local gate CR-102 at 0aeda7b: not run (handed back
--no-gate)` once, nothing without `--local-gate`. (`local gate CR-103: not run (no head recorded)` is
the stack's line for a top with no head, not from this change.)

`status --refresh` exits 2 in these scratch projects only for `spend not updated: no Foreman
transcript recorded`; it prints the status whole.

## 6. None for a release CR, or with no long gate configured (VERIFIED)

- Release CR (`open --release 1`, `handback CR-101 ready ... --no-gate release`, `release.log`): no
  `owed:` line; `long gate owed: none`; `judge CR-101 --local-gate --epoch 1` ->
  `ask: ready-to-merge CR-101 version-1-0 .../pull/40 no long gate: release`, no clause.
- `chantier.yaml` removed (`parallel.log`): `long gate owed: none`; `judge CR-102 --local-gate` ->
  `no long gate: docs only`, no clause.
- The same CR marked `release` in the scratch `batch.json`: the same two results.

## 7. The web board (VERIFIED)

Eight captures, before 232d91e and after 9c1d894, listed in `verifier/evidence/before-after.md`; all
opened. DOM texts, none cut (`scrollWidth <= clientWidth`):

    before: carried from 0bc5f71 | carried from f50963c, carried from a4980b4
    after:  carried from 0bc5f71; run owed (across CR-102) | carried from f50963c; run owed (what it crossed could not be read), carried from a4980b4 (across CR-102)

`clients/web/DESIGN.md` stays true: the new words are i18n keys (`en-gate.js`, `fr-gate.js`, imported by
`en.js`/`fr.js`, 16 `gate.*` keys, `diff` of the two key lists empty), and its one-line cut rule is for
CR titles, not this cell.

## 8. Tests (VERIFIED)

The nine changed test files, at the head: `<WT>/.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider
-n 4 ...` -> `264 passed in 30.51s`.
The head's tests over the base's code (`git archive 232d91e5`, `PYTHONPATH` at its `src`, `chantier`
checked to import from there): `18 failed, 148 passed, 94 errors`. The 18 are behaviour failures
(`gate_across`, `gate_across_unread`, `owes_run` missing, the `carried:` tails, the due item, the `next`
gate step, the `--no-gate` reminder); the errors are the new names the base lacks (`Across`, a patched
`status.gate` function). So the PR's "they fail on the previous code" holds for the behaviour tests;
the raised size figures of `test_help_topics.py` are not one.

## 9. Long gate and CI (VERIFIED)

`work/gates/20261210-154029.log`, first line:
`gate CR-607 branch chantier/batch-35/cr-607-say-a-long-gate-is-owed-until-it-has-rea head 9c1d894a9fa83af979349b80b31a20320b18d744`,
last line `result: pass at 9c1d894a9fa83af979349b80b31a20320b18d744` (nine units; `parallel` 325/325,
over its budget, 393.7 s > 380 s, a warning).
`chantier handoff CR-607`: `[x] long gate passed`.
`gh pr checks 626` at head 9c1d894a: `just check` ubuntu, windows 1/2 and 2/2, macOS 1/2 and 2/2,
`just eval-dry-run` ubuntu and windows, `just scenario` ubuntu: all pass.

## 10. The PR description (no claim failed)

- Summary, Deliverables, Human decisions on what is owed and where: claims 1 to 7.
- "A plain `git revert` restores the previous behaviour, new keys ... ignored": the base's
  `EventRecord.model_validate_json` read all 52 lines of the head-written `events.jsonl`, 5 of them with
  `gate_across` keys.
- Release, held, waived, merged-in-a-stack decisions: read in `stack_parts.owes_run`, `stacks.in_order`
  (a held CR is out of the chain, so no part top) and
  `status/gate.py`, with `test_gate_view.py` passing (claim 8); not run through the CLI for held,
  waived or merged.
- Known gap 2 (hand-back fallback): the base had the same fallback (`elif handed is not None and
  handed.gate_from`). Known gap 1: read in the code, not reproduced (below).
- Stale at this head, for the Driver to update: "The local long gate has not run yet" (it passed) and
  the unchecked CI box. No screenshot is in the body yet: the description pass has to check them.

## Not failures, for the Driver

- STATUS.md's step list is history: the earlier "Long gate carried ...; run owed" line stays after a
  later real pass; the row and the `Long gate` column read `passed`.
- Known gap 1 is as disclosed: `owes_run` follows `part_tops`, as the specification defines the top, so
  the top of a mergeable part with CRs still to come is told "(<top>'s run covers it)", while
  `stack-gate.md` has it run the gate on any `below since`.
- Do not attach the Coder's `evidence/*/gate-phone.png`: they show no gate cell.
- Boards I started over the scratch projects all ended, but one: after my first `after-top` capture,
  `server.stop` answered 200 and 127.0.0.1:61314 closed, yet `python -m chantier serve --port 0
  --stop-idle` (PID 33924, launcher 21644) was still alive after more than 100 s. I stopped my own
  process with `Stop-Process -Id 33924` and both were gone. `help verifier-scratch` (read afterwards)
  says to kill none and report it instead. It did not happen again in the eight later capture runs.
- The scratch projects and the extracted base are removed; the logs stay in `work/scratch/v/`.

## Verdict not recorded

`verdict CR-607 VERIFIED` was refused (exit 2):

    error: CR-607: the worktree has uncommitted work: a verdict binds to a head, commit first

After the claims above were run, a rebase of the CR's branch onto `0a0f7d73` was started in the
worktree (reflog, 2026-12-10 16:27:03; not by the Verifier, which touched nothing of it). It had
conflicts in `status/due.py` and `tests/test_help_topics.py`, then showed them fixed, not yet
continued. The published branch and PR #626 were still at 9c1d894a. This proof covers 9c1d894a only:
the head the rebase makes is not verified, `status/due.py` (claim 1, the `next --epoch` due item)
first.

VERIFIED
