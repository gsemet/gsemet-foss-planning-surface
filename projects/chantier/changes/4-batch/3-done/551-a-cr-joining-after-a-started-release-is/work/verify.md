# CR-551 verification

Head: 882959a24f661150ef16b3d7207467e00e027a1a

All claims were judged at 882959a24f661150ef16b3d7207467e00e027a1a. I ran them in a detached worktree of that head (`work/scratch/h`, created with `git -C C:/Users/gaeta/Projets/chantier worktree add --detach … 882959a2` and removed at the end), with its own `uv sync --locked` venv. `chantier.__file__` resolved to that worktree's `src/`. I did not use the Driver's worktree for runs.

Technique: the real CLI, called in-process on small prepared batches built with the tests' own helpers (`releases_after`, `join`, `stacked`, `patch`, `act`, `log`). The probe is `work/verifier/probe_cr551.py`. It was copied into the detached worktree's `tests/` folder as `test_zz_probe_cr551.py` and run like this:

```
cd work/scratch/h/skills/chantier/scripts/cli
PROBE_OUT=…/work/verifier/evidence/probe-output.txt uv run --no-sync python -m pytest -q -p no:cacheprovider tests/test_zz_probe_cr551.py
-> 22 passed in 11.13s
```

Every command, with its exit code, stdout and stderr, is in `work/verifier/evidence/probe-output.txt` (470 lines). The excerpts below are taken from it. In each prepared batch, CR-103 is the release and CR-101 and CR-102 are the CRs it waits for. Where the release is CR-102, CR-101 is its only wait.

The CR's own tests were also run at the head:
`uv run --no-sync python -m pytest -q -p no:cacheprovider tests/test_release_waits_edit.py tests/test_releases_several.py` -> `42 passed in 24.93s`.

## Claim 1: a started release that has not acted takes the edit, and the relay line prints once per added wait (SHA 882959a)

Command: probe `test_p1_started_not_acted[working|blocked]`. The release is patched to `attempts=1` and a status of `working` or `blocked`.

```
record: CR-103 status=blocked attempts=1 after=['CR-101']
$ chantier order after CR-103 --add CR-102
exit 0
  out| CR-103 now waits for CR-101, CR-102
  out| CR-103 has started: the steering session relays the new wait to its Driver (this command sends it nothing)
record after=['CR-101', 'CR-102']; relay lines=1
$ chantier order after CR-103 --remove CR-102
exit 0
  out| CR-103 now waits for CR-101
record after=['CR-101']; relay lines=0
$ chantier order after CR-103 --note CR-101,CR-102
exit 0  ... relay lines=1
$ chantier order after CR-103 --remove CR-101
exit 0  ... relay lines=0
```

The `working` case gives the same results (probe-output lines 2-34). The CR's test `test_a_started_release_that_gains_a_wait_says_who_relays_it` also passed. It checks that only `depends` and `order` events are written and that no `msg@1` line appears in the journal. PASS.

## Claim 2: a release that has acted is refused for each act, with its route, and the record is untouched (SHA 882959a)

Command: probe `test_p2_acted[pr|ship|push|approval|procedure|go|published|merged]`. The release is started and `blocked`, given one act, then `--add CR-102`, `--remove CR-101` and `--note CR-102` are run. All three forms exit 2. Here is one refusal per act:

```
pr:        error: order after: CR-103 has started and has acted (PR https://github.com/o/r/pull/346): what a release waits for is changed only before it acts. Left: `order drop CR-103 --note trash|ready|P1..P4` (it leaves the batch and joins again with `order add --release`; `order abandon` is refused: it did nothing that cannot be undone).
ship:      … has started and has acted (pushed branch chantier/batch-01/cr-103-release-one) … Left: `order drop CR-103 …` (it leaves the batch …)
push:      … has started and has acted (pushed branch chantier/batch-01/cr-103-release-one) … Left: `order drop CR-103 …`
approval:  … has started and has acted (approval: tag v1) … Left: `order drop CR-103 …`
procedure: … has started and has acted (procedure word: run it) … Left: `order drop CR-103 …`
go:        error: order after: CR-103 has started and has acted (go: tag v1): what a release waits for is changed only before it acts. Left: `order abandon CR-103 --note "<the user's words>"` (the release stays until released or abandoned; `order drop` is refused).
published: … has started and has acted (published: v1) … Left: `order abandon CR-103 …` (the release stays until released or abandoned; `order drop` is refused).
merged:    … has started and has acted (merged: https://github.com/o/r/pull/346) … Left: `order abandon CR-103 …`
```

Each case ends with `record untouched: True; events untouched: True; after=['CR-101']`. The ship and push cases log two events each and still name the branch once.

Q11 preconditions: probe `test_p2_routes[pr|go]`, with a `working` release and its PR recorded.

```
$ chantier order after CR-102 --remove CR-101            (pr, working)
exit 2  err| … Left: `order drop CR-102 --note trash|ready|P1..P4`, taken once its Driver has handed it back: a drop is refused while its PR https://github.com/o/r/pull/346 is open (`order abandon` is refused: it did nothing that cannot be undone).
$ chantier order drop CR-102 --note trash
exit 2  err| error: CR-102 is working with its release PR https://github.com/o/r/pull/346 open: drop is taken once its Driver has handed it back
-- status set to ready
$ chantier order after CR-102 --remove CR-101
exit 2  err| … Left: `order drop CR-102 --note trash|ready|P1..P4` (it leaves the batch and joins again with `order add --release`; …).
$ chantier order drop CR-102 --note trash
exit 0  out| dropped CR-102: 6-trash/261202-1545-102-release-one

$ chantier order after CR-102 --remove CR-101            (go, working)
exit 2  err| … has started and has acted (go: tag v1; PR https://github.com/o/r/pull/346) … Left: `order abandon CR-102 --note "<the user's words>"`, taken once its Driver has handed it back (`order drop` is refused: it did what cannot be undone).
$ chantier order abandon CR-102 --note gone
exit 2  err| error: CR-102 is working: abandon is taken once its Driver has handed it back
-- status set to ready
$ chantier order after CR-102 --remove CR-101
exit 2  err| … Left: `order abandon CR-102 --note "<the user's words>"` (the release stays until released or abandoned; `order drop` is refused).
$ chantier order abandon CR-102 --note gone
exit 0  out| abandoned CR-102: 4-batch/3-done/102-release-one
```

All four rows of the spec's table appear, and each route named is the one its own command then takes. PASS.

## Claim 3: an unspent grant or a refused go still takes the edit; a leaving release and `order hold` are refused (SHA 882959a)

Command: probe `test_p3_unspent[grant|refused-go]` and `test_p3_leaving_and_hold`.

```
grant={'autonomous': 1, 'published': 0, 'fixes': True}
$ chantier order after CR-103 --remove CR-102   -> exit 0, after=['CR-101']
$ chantier order after CR-103 --note CR-101,CR-102 -> exit 0, relay line, after=['CR-101', 'CR-102']
event: release-go result=budget
$ chantier order after CR-103 --remove CR-102   -> exit 0, after=['CR-101']
$ chantier order after CR-103 --note CR-101,CR-102 -> exit 0, after=['CR-101', 'CR-102']

$ chantier order hold CR-103
exit 2  err| error: order hold: CR-103 is the release CR: the release stays above the CRs it waits for
(left_to=trash, working, attempts=1)
$ chantier order after CR-103 --remove CR-102
exit 2  err| error: order after: CR-103 has started: what a release waits for is changed only before it starts
record untouched: True
```

PASS.

## Claim 4: `order add` names the edit and adds nothing; after the edit the CR is no longer held by the release (SHA 882959a)

Command: probe `test_p4_order_add`. The release is started and `blocked` with no act. `order add` runs through the `join` helper.

```
  out| added CR-104, queued
  out| CR-103 does not wait for CR-104 (it has started and has done nothing that cannot be undone): order after CR-103 --add CR-104 makes it wait
after(CR-103)=['CR-101']
(CR-104 patched ready with PR 347)
$ chantier status
  out| handed back: 🟤 PR in draft CR-104 late https://github.com/o/r/pull/347 | do not merge: waits for CR-103 | `help merge`
$ chantier order after CR-103 --add CR-104
exit 0  out| CR-103 now waits for CR-101, CR-104
        out| CR-103 has started: the steering session relays the new wait to its Driver (this command sends it nothing)
$ chantier status
  out| CR-104 ready to merge r0/3 https://github.com/o/r/pull/347 | long gate - | -
  out| handed back: 🟢 ready to merge CR-104 late https://github.com/o/r/pull/347 | `help merge`
AFTER edit: lines naming CR-104 with 'do not merge': []
$ chantier judge CR-104 --epoch 1
  out| ask: ready-to-merge CR-104 late https://github.com/o/r/pull/347
```

The CR's test `test_order_add_names_the_edit_for_a_started_release[depends|acted]` passed. It covers the "depends on" line and the absence of the line once the release has acted. PASS.

## Claim 5: a CR standing on the release is refused in a stack and a series; the release's place and base follow its waits (SHA 882959a)

Command: probe `test_p5_standing[stack|series|parallel]`. This uses the `stacked` helper with C (CR-104) set to `working` and `attempts=1`.

```
stack:  $ chantier order after CR-103 --add CR-104
        exit 2  err| error: order after: CR-104 has started and stands on CR-103 (standing on it: CR-104): nothing is put under a release that already carries a CR's commits
        $ chantier order after CR-103 --note CR-101,CR-102,CR-104   -> exit 2, same text
        record untouched: True; events untouched: True
series: same two refusals, record untouched: True; events untouched: True
parallel: --add CR-104 exit 0 (relay line); --remove exit 0; --note CR-101,CR-102,CR-104 exit 0
```

The CR's test `test_nothing_is_put_under_a_release_a_started_cr_stands_on` also passed. It covers the `start_on` case and the case where C is not started and is accepted.

Command: probe `test_p5_follow[stack|series|parallel]`, with the `stacked` helper and A, B and C marked `stacked`.

```
stack before: in_order=['CR-101', 'CR-102', 'CR-103', 'CR-104'] stack_base(rel, planned)=chantier/batch-01/cr-102-beta
$ chantier order after CR-103 --add CR-104
exit 0  out| CR-103 now waits for CR-101, CR-102, CR-104
        out| CR-103 has started: the steering session relays the new wait to its Driver (this command sends it nothing)
        out| CR-103's place and base follow its waits: it now stands on chantier/batch-01/cr-104-late; the stack driver restacks it (`help stack-restack`)
after --add: in_order=['CR-101', 'CR-102', 'CR-104', 'CR-103'] stack_base(rel, planned)=chantier/batch-01/cr-104-late (= C's branch)
$ chantier order after CR-103 --remove CR-104
exit 0  out| CR-103's place and base follow its waits: it now stands on chantier/batch-01/cr-102-beta; …
after --remove: in_order=['CR-101', 'CR-102', 'CR-103', 'CR-104'] stack_base(rel, planned)=chantier/batch-01/cr-102-beta
series: identical sequence and values
parallel: --add exit 0 with the relay line and no "place and base" line
```

The CR's test `test_a_started_release_in_an_order_follows_its_waits` passed. It covers the `moved` field of the `depends` event and the `restack owed` line in `next`. PASS.

## Claim 6: the cards and docs say "until it acts", and no quoted reading changed (SHA 882959a)

Command: `git diff HEAD~1 HEAD -- docs scenario/README.md skills/chantier/references` (HEAD~1 = 6cf0030c, the base CR-550's head). The places changed:

- `topics/chain.md`: "takes `--add`, `--remove` and `--note` until the release acts (a PR, a pushed branch, an approval, the procedure word, a `go`, a publication, a merged release PR), started or not …". It names the relay, the refusal with its routes, and the CR standing on the release.
- `topics/release-chief.md`: "changes its waits until it acts: a PR, a pushed branch, …".
- `topics/order-verbs.md`: "a queued CR, or a release that has not acted".
- `topics/refusals-to-say.md` B gains "while the started release has not acted, `order after <release> --add <cr>` makes it wait".
- `topics/refusals-to-say-more.md` E: "before it acts".
- `concepts.md`: "until it acts (…)". The PR in draft paragraph is not touched.
- `declare/opening.py` `--release` help: "until it acts: …".
- `docs/use-cases-foreman.md`: "until it acts: …".
- `scenario/README.md`: "`order after` changes them until the release acts …".

The spec names `release-chief-p1.md`, `order-verbs-p1.md` and `refusals-to-say-p1.md`. At this head those topics exist without `-p1` (`ls skills/chantier/references/topics`: `order-verbs.md`, `refusals-to-say.md`, `release-chief.md`), and the edits are there.

Command: `git diff HEAD~1 HEAD -- docs scenario skills/chantier/references | grep -n "do not merge"`. The quoted reading `` (`do not merge: waits for <release>`) `` is identical on the removed and added lines of refusals-to-say.md B. It appears only as an unchanged context line in release-chief.md. No removed line of `scenario/run_scenario.py` contains `do not merge: waits for` or `waits for {one}`.

Remaining "before it starts" text: `grep -rn "until it starts\|before it starts\|before a start"` finds only unrelated uses, plus the kept "has started" refusal for a leaving release (`orders_after.py:155`, as the spec requires). PASS.

Cosmetic, not a failure: the reflow in `docs/use-cases-foreman.md` leaves a short line ("stack or a"), and the `scenario/README.md` line is longer than its neighbours.

## Description, CI and the long gate (SHA 882959a)

- `gh pr view 532`: head 882959a24f661150ef16b3d7207467e00e027a1a, base `chantier/batch-33/cr-550-…`, draft. Its Summary, Deliverables table, three new lines, choices and Known gaps match the behaviour shown above and the spec.
- `gh pr checks 532`: just check macos, ubuntu and windows pass; just eval-dry-run pass; just scenario (ubuntu-latest) pass.
- Long gate: `work/gates/20261202-162546.log`, whose first line is `gate CR-551 branch chantier/batch-33/cr-551-edit-what-a-release-waits-for-until-it-h head 882959a24f661150ef16b3d7207467e00e027a1a` and which ends `result: pass at 882959a24f661150ef16b3d7207467e00e027a1a`. `20261202-162556.log` ends the same.

VERIFIED
