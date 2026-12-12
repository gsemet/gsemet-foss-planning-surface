# CR-607 verification

Head: 391df3e7c5dee519ef402958f7bc583269ea3785

Base: 0a0f7d7317d9b3f4546eb16120b606b317393639 (CR-609's branch). PR https://github.com/gsemet/chantier/pull/626
(open, draft, base `chantier/batch-35/cr-609-...`, head 391df3e7, MERGEABLE; `git ls-remote` gives the same two
SHAs). `git rev-parse HEAD` in `<WT>` gave the head above; `git status --short` was empty, before and after.

This judges the move 9c1d894a -> 391df3e7 (a rebase from origin/main 232d91e5 onto CR-609). The previous
judgment is `VERIFIED` at 9c1d894a (never recorded: a rebase had started in the worktree).

`<WT>` = the worktree, `<W>` = this work folder. Probes ran the real CLI of `<WT>`
(`<WT>/.venv/Scripts/python.exe`, `chantier` checked to import from `<WT>`), never `$CHANTIER`, on throwaway
projects under `<W>/scratch/v/`, each with its own repository, bare origin, fake `gh` and config folder
(removed afterwards; logs kept). The only `gate` calls were the throwaway projects' own `git --version`.
I ran neither this CR's gate, the scenario nor the whole suite, and started no board or background task.

## 0. What the move changed (judged at 391df3e)

`git range-diff 232d91e5..9c1d894a 0a0f7d73..391df3e7`: one commit, differing only in context from the new
base, the two cards' merged lines, the `due.py` import block and the help size figures.
Per file, the added and removed lines of the CR's patch (old against new) are identical in all 42 files but
`tests/test_help_topics.py` (figures of both CRs: stack-make 3427, stack-gate 1583).
Files changed by both CRs: `status/due.py`, `commands/driver.py`, `topics/stack-gate.md`,
`topics/stack-gate-t3code.md`, `scenario/run_scenario.py`, `scenario/README.md`, `test_help_topics.py`.
CR-609 also changed what claims 1 to 3 run: the lease check (`core/leases.py`, `lease_stack.py`),
`next_advice.py`. It changed no `status/gate.py`, `commands/carry.py`, `crs.py` or web client file.
Merged `stack-gate*.md` hold both sentences: a `carried:` naming `below since` or `could not be read` is
run again (CR-607), and `ship`, `gate`, `note` of a CR take no stack lease (CR-609).

## 1. A top that crossed an inserted CR owes the run (VERIFIED, judged at 391df3e)

`h.py <WT> <W>/scratch/v/stack stack` (log `scratch/v/stack-391df3e.log`; A=CR-101, X=CR-102, M=CR-103,
T=CR-104). After X is inserted, M and T restacked and shipped:

    carried: ... from e1adaaf (...); CR-102 below since e1adaaf (CR-104's run covers it)
    carried: ... from 384cca7 (...); run owed at efb8467: CR-102, CR-103 below since 384cca7
    facts: [ ] long gate passed (carried from 384cca7; run owed across CR-102, CR-103)
    row: long gate carried from 384cca7; run owed (across CR-102, CR-103)

After `handback ... ready`:

    handed back: ready to merge CR-104 t-top ... | owed before the merge: its long gate passes at efb8467 (its Driver) | long gate CR-104 at efb8467: not run (carried from 384cca7 across CR-102, CR-103) | `help merge`
    batch line: long gate owed: CR-104 (its Driver)
    due: CR-104 long gate owed at efb8467: its pass is carried from 384cca7 across CR-102, CR-103; take it back to run it (help local-gate)
    judge --local-gate: local gate CR-104 at efb8467: not run (carried from 384cca7 across CR-102, CR-103)

Then `gate CR-104 tests` -> `pass git --version at efb8467`; row `long gate passed efb8467`, no owed item,
the stack ask item is back, judge `local gate CR-104 at efb8467: passed`.

`next <cr> --lease` on a working top (`h_next.py`, log `scratch/v/next-391df3e.log`): before the restack
`next: handback CR-103 ready ...`; after the carry across CR-102:

    next: the long gate at 050631c: `gate CR-103 tests --lease 1`, or `--no-gate "<the project's rule>"` on the hand-back when the project's rules exempt CR-103

(In the `stack` log the harness's own `take`/`handback` calls after the run are refused, `CR-104 still has
an agent recorded` and `CR-104 is ready`: it never cleared its made-up agent. Not the CR's.)

## 2. What git cannot read is shown owed, saying so (VERIFIED, judged at 391df3e)

Same log, X's remote-tracking ref removed:

    carried: ... what it crossed could not be read: origin/chantier/batch-01/cr-102-x-inserted cannot be read; run owed at dcfc976
    facts: [ ] long gate passed (carried from efb8467; what it crossed could not be read)
    due: CR-104 long gate owed at dcfc976: its pass is carried from efb8467; what it crossed could not be read; take it back to run it (help local-gate)
    judge: local gate CR-104 at dcfc976: not run (carried from efb8467; what it crossed could not be read)

## 3. A CR below the top names what it crossed and owes nothing (VERIFIED, judged at 391df3e)

    facts: [x] long gate passed carried from e1adaaf (clean rebase onto .../cr-102-x-inserted), across CR-102

No due item for CR-103, not in `long gate owed:`.

## 3b. With CR-609's stack lease: the due item and the stack driver's commands (VERIFIED, judged at 391df3e)

New probe `<W>/verifier/harness/h609.py <WT> <W>/scratch/v/s609` (log `scratch/v/stack609.log`): the same
stack with every CR handed back ready, a stack driver recorded (`take stack`, `agents set stack agent-9`,
lease 2), which restacks M and T.

    ship CR-103 <link> --lease 2   exit 2: lease 2 is the stack's, not CR-103's: run `ship CR-103 <pr link>` with no --lease (nothing recorded; `help lease`)   (carry events added: 0)
    ship CR-103 <link>             carried: ... CR-102 below since e93ece7 (CR-104's run covers it)
    ship CR-104 <link>             carried: ... run owed at cbc55e3: CR-102, CR-103 below since 1ee4bfa
    next --epoch 1                 due: CR-104 long gate owed at cbc55e3: ... carried from 1ee4bfa across CR-102, CR-103; ...   (one item, no stack ask)

Stack lease set not confirmed (prepared state: `expires` in the scratch `batch.json`):

    due: CR-104 long gate owed at cbc55e3: ... take it back to run it (help local-gate)
    due: stack: lease not confirmed since 00:00 (...); check with the host that its Driver ended, then `agents set stack - --epoch 1` then `take stack --epoch 1`

    gate CR-104 tests --lease 2    exit 2: lease 2 is the stack's, not CR-104's: run `gate CR-104 <name>…` with no --lease
    gate CR-104 tests              pass git --version at cbc55e3
    next --epoch 1                 due: CR-101, ..., CR-104 handed back stack-ready-to-merge, no ask yet   + the stack reclaim item
    judge CR-104 --local-gate      local gate CR-104 at cbc55e3: passed
    agents set stack - --epoch 1, next --epoch 1   the stack ask item alone

(A first run of this probe had a traceback on `next --epoch`: my harness wrote the expiry as `+00:00`,
not the record's `...Z` form. Corrected and rerun whole; the log holds the corrected run.)

## 4. A restack onto a moved default branch stays carried as before (VERIFIED, carried from 9c1d894)

Carried from 9c1d894: parallel batch; the carry code is unchanged and CR-609's lease changes act only on
the stack's number and stack unit. Proof then (`scratch/v/parallel.log`):

    ship CR-101: carried: long gate and verdict from 0fc4908 (clean rebase onto main)
    facts: [x] long gate passed carried from 0fc4908 (clean rebase onto main)
    STATUS.json: "text": "carried from 0fc4908", "owed_across": [], "owes_run": false
    judge CR-101 --local-gate: local gate CR-101 at 6971468: passed (carried from 0fc4908)

## 5. `--no-gate` where a long gate is named (VERIFIED, carried from 9c1d894)

Carried from 9c1d894: `ready_line.py`, `judge.py` and the CR's lines of `driver.py` are unchanged by the
move (CR-609 changed only the stack take's lease text in `driver.py`); its tests pass at the head (claim 8).
Proof then (`parallel.log`, `nogate.log`):

    handback CR-102 ready <link> --no-gate "docs only": owed: if the project's rules ask a local run, local gate CR-102 at 0c03765: not run; --no-gate (docs only) does not stand for it (help local-gate)
    long gate owed: CR-102 (its Driver); gate column `exempt: docs only`
    judge CR-102 --local-gate: ... no long gate: docs only local gate CR-102 at 0c03765: not run (handed back --no-gate)
    judge CR-102 (no flag): no local gate clause
    stack: A with B's PR on it gets no reminder, no owed entry, no clause; B with a CR only planned above gets all three

## 6. None for a release CR, or with no long gate configured (VERIFIED, carried from 9c1d894)

Carried from 9c1d894: as claim 5. Proof then (`release.log`, `parallel.log`): release CR handed back
`--no-gate release`: no `owed:` line, `long gate owed: none`, `judge --local-gate` -> `no long gate:
release`, no clause. `chantier.yaml` removed: `long gate owed: none`, no clause.

## 7. The web board (VERIFIED, carried from 9c1d894)

Carried from 9c1d894: `git diff --name-only 232d91e5 0a0f7d73` names no web client file and no
`status/gate.py`. Proof then: eight captures before 232d91e and after 9c1d894
(`verifier/evidence/before-after.md`), DOM texts
`carried from 0bc5f71; run owed (across CR-102)`, `carried from f50963c; run owed (what it crossed could
not be read)`, `carried from a4980b4 (across CR-102)`, none cut; i18n key lists equal (16 `gate.*`).

## 8. Tests (VERIFIED, judged at 391df3e)

`python -m pytest -q -p no:cacheprovider -n 4` on the CR's nine changed test files and CR-609's
`test_lease_commands.py` -> `275 passed in 83.87s`.
That the CR's behaviour tests fail on the previous code is carried from 9c1d894 (the head's tests over
232d91e5's code: `18 failed, 148 passed, 94 errors`): same test lines, only the size figures moved.

## 9. Long gate and CI (VERIFIED, judged at 391df3e)

`work/gates/20261210-163401.log`, first line:
`gate CR-607 branch chantier/batch-35/cr-607-say-a-long-gate-is-owed-until-it-has-rea head 391df3e7c5dee519ef402958f7bc583269ea3785`,
last `result: pass at 391df3e7...`; it warns of units over their time budget (`parallel` 325/325, 448.8 s >
380 s, and five others), no failed check. `chantier handoff CR-607`: `[x] long gate passed`.
`gh pr checks 626` at 391df3e7: `just check` ubuntu, windows 1/2 and 2/2, macOS 1/2 and 2/2,
`just eval-dry-run` ubuntu and windows, `just scenario` ubuntu: all pass.

## 10. The posted PR description (VERIFIED, judged at 391df3e)

`gh pr view 626 --json body,headRefOid,baseRefName,state,isDraft` -> head `391df3e7...`, base CR-609's branch,
open, draft. `diff` of the posted body and `pr-body.md`: one trailing blank line, no other difference.

- Renders: markdown sections in the template's order, one `<details>` fold closed before Internal references.
  The six images answer `200 image/png`; `sha256sum` of each download equals the evidence file of that pair
  (`gate-{before,after}-top-pc.png`, `-ready-pc.png`, `-ready-phone.png`). All six opened as images: made-up
  project `proj`, no username, home folder or local path. The top-crossed phone pair is not attached; it shows
  the same words as the desktop pair.
- Test plan: local long gate at 391df3e (`gates/20261210-163401.log`, first line and `result: pass at 391df3e7...`);
  evidence carried from 9c1d894 (claim 7); review approved at 391df3e (`log CR-607`: "move 9c1d894..391df3e
  (conflict) inspector approved at 391df3e7..."); verdict `result=VERIFIED head=391df3e7...` (`log CR-607`);
  `gh pr checks 626`: all eight jobs pass, the two macOS shards included. No `STALE` or `UNVERIFIED` mark.
- Summary, Deliverables, Autonomous decisions, Known gaps: agree with claims 1 to 7 and the diff over 0a0f7d73
  (`owes_run`, `owes_local_run`, `_stacked_on`, `owed_runs` read for the release, held, fix-apart and merged
  decisions). "A plain `git revert` ... new keys ... ignored": `core/record_base.py` `extra="allow"`.
- Human and Autonomous decisions: nothing dropped or invented against `02-answers.md`; four bullets sit in the
  wrong section (below). No `issue:` line in the CR folder, so no ticket owed.

Wording: Human decisions: "Only a change request with a pull request stacked on it takes the local run over from a `--no-gate` one." -> "" (add the same under Autonomous decisions: `02-answers.md` settles it by the recommended option, not by the user)
Wording: Human decisions: "Only the top of each stack part (every change request in parallel or series) reads owed; the others name what they were carried across." -> "" (add under Autonomous decisions, same reason)
Wording: Human decisions: "The new due item replaces the \"no question asked yet\" item." -> "" (add under Autonomous decisions: settled by the steering side, not by the user)
Wording: Human decisions: "The reminder and owed lists appear only when the project configures a long gate, and the reminder is never printed for a release." -> "" (add under Autonomous decisions, same reason)
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (they fail on the previous code, shown at `9c1d894`; carried to `391df3e`: only help size figures moved)"

## Not failures, for the Driver

- `ship` of an already ready top that owes the run ends with `next: The merge, then the archive.` just
  after `run owed at ...`. That sentence is the one any ready CR gets (not the gate step `_gated` drives,
  which is for a working CR); the owed run shows in the `carried:` line, `status` and the due list.
- Known gap 1 (a non-top told the top's run covers it while `stack-gate.md` has it run the gate) and
  known gap 2 (hand-back fallback) stand as disclosed.
- Do not attach the Coder's `evidence/*/gate-phone.png`: they show no gate cell.

VERIFIED
