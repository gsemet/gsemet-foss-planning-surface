# CR-553 verification

Head: 8a74b971e81b734c7c6433ba4d70b800b6f12614

All claims judged at 8a74b97 (base for the before: 022626f). The probe runs the real CLI on prepared
records in a scratch git repository; the files are in `verifier/evidence/` (index: `before-after.md`).
Command for each probe: `python probe.py <case>` from `work/verifier/`, which runs
`python -m chantier <args>` at the base and the head in the scratch repository.

## 1. One ready CR beside a standing stack is due (spec 2.1, 2.3) - 8a74b97

`chantier status`, `chantier next --epoch 1`, `chantier judge CR-3 --epoch 1` (evidence/c1-beside-standing.txt), CR-1 and CR-2 stacked, CR-3 ready with a PR:

```
head: stack: take stack now: CR-3 (https://github.com/o/r/pull/3) ready with a PR, not stacked yet (`take stack --epoch <n>`)
head: due: take stack now: CR-3 (https://github.com/o/r/pull/3) ready with a PR, not stacked yet (`take stack --epoch 1`)
head (judge, last line): next: take stack now: CR-3 (https://github.com/o/r/pull/3) ready with a PR, not stacked yet (`take stack --epoch 1`)
base: no `stack:` line; next: only the existing `CR-1, CR-2, CR-3 handed back stack-ready-to-merge` item; judge: no `next:` line
```

The take line now names the PRs (c3-overdue-29.txt: base `take stack now: CR-1, CR-2 ready …`, head `take stack now: CR-1, CR-2 (…/1, …/2) ready …`).

## 2. A note to the running stack driver for a CR ready after its take (spec 2.2) - 8a74b97

evidence/c2-note-driver.txt (`stack_agent: agent-s`, CR-3 handed back 18:09Z, `take` with no CR 18:14Z, CR-4 18:24Z):

```
head status: stack: note to the stack driver agent-s: CR-4 (https://github.com/o/r/pull/4) ready with a PR, not stacked yet; send it the note `ready: CR-4` (`help stack-joins`)
head next:   due: note to the stack driver agent-s: CR-4 (…/4) …
head judge CR-4 (last line): next: note to the stack driver agent-s: CR-4 (…/4) …
base: none of them
```

CR-3 (ready before the take) is not named. evidence/c2b-driver-all-held.txt (only CR-3, before the take): no note line at head. Already stacked CRs are never named (CR-1, CR-2 in every case; c4-* with all stacked: no step line).

## 3. `stack overdue:` after 30 minutes, local time, in `status` (spec 2.4) - 8a74b97

Machine at UTC+01:00. `chantier status`:

```
c3-overdue-31 (CR-2, the completing hand-back, 17:58:37Z):
  stack: take stack now: CR-1, CR-2 (…/1, …/2) ready with a PR, not stacked yet (`take stack --epoch <n>`)
  stack overdue: CR-1, CR-2 (https://github.com/o/r/pull/1, https://github.com/o/r/pull/2) ready since 18:58
c3-overdue-29 (completing hand-back 29 min ago): no `stack overdue:` line
c3-overdue-cleared (hand-back 50 min ago, `agent` stack cleared 20 min ago): no line
c3-overdue-cleared-35 (cleared 35 min ago, 17:55Z): stack overdue: CR-3 (…/3) ready since 18:55
c6-refresh-beside (`status --refresh`): `stack:`, `stack overdue: CR-3 (…/3) ready since 18:59`, then the state line
base: no `stack overdue:` line in any case
```

The line comes right after the `stack:` line, and `status --refresh` carries it.

## 4. The stack's state line and the grown `judge` item (spec 2.5) - 8a74b97

evidence/c4-*.txt: CR-1, CR-2 ready out of draft and stacked, CR-3 a working stacked draft.

```
c4-grown-no-ask head status: stack: 2 of 3 PRs mergeable: merge CR-2 https://github.com/o/r/pull/2 (the top of the mergeable part); to come: CR-3 (the record's; `forge-stack show` reads the forge)
c4-grown-no-ask head next:   due: stack mergeable up to CR-2 (2 PRs), no ask yet for it (`asks "stack-ready-to-merge …"`)
c4-asked-one (last stack ask named CR-1 only) head next: due: stack mergeable up to CR-2 (2 PRs), no ask yet for it …
c4-asked-both (last stack ask named CR-1 and CR-2) head next: nothing due: wait
c4-lone (no stack stands, one ready CR out of draft) head: no state line, next: nothing due: wait
base: no state line, `nothing due: wait` in all four
```

c1: `stack: 3 PRs stand, none mergeable yet (the record's; …)` with every PR in draft.

## 5. `judge` ends with `next:` for a CR in a stack, none for a CR alone - 8a74b97

c1 and c2 above (the `next:` line is the last). evidence/c5-judge-alone.txt, `judge CR-1 --epoch 1` with CR-1 alone (CR-2 working, no PR): `ask: ready-to-merge CR-1 …` and `decide: …`, no `next:` line, the same at base and head.

## 6. The shape line reads the same rule (spec 2.1) - 8a74b97

c6-refresh-beside, `status --refresh`: base `shape stack: next take stack` while its `status` printed no take line (the two disagreed); head prints both the shape line `next take stack` and the take line. c2c-driver-shape: `next note to the stack driver` with the note line. c7-paused-shape (`status --refresh --batch batch-01`, paused, two ready CRs, no stack): base `next take stack`, head `next parallel until 2 ready with a PR`: the PR's Blast radius sentence holds. (Exit 2 at both from `spend not updated: no Foreman transcript recorded`, not the CR's.)

## 7. The topics' edited sentences are true to the code - 8a74b97

Read `git diff 022626fa 8a74b971 -- skills/chantier/references` against the outputs above:
- `stack.md`: the rule is `next --epoch`'s `due:` line and `judge`'s `next:` line (`take stack now: …` or a note to the driver); the shape line repeats it: c1, c2, c2c, c6.
- `stack-grows.md`: "two CRs or more … or one beside a standing stack, no stack driver recorded … `status`, `next` and `judge` name it, `take stack now: <crs> (<PRs>) ...`": c1, c3; "except a merge and a CR handed back ready (the note `ready: <cr>…`, which `next` and `judge` name)": c2.
- `stack-joins.md`: the note `ready: <cr>…` is a join; the step line points to `help stack-joins`, which prints at the head (`chantier help stack-joins`: `topic stack-joins: a join, a draft turning ready, a merge, a deadline (stack-driver)`).
- `stack-asks.md`: "`next` says `stack mergeable up to <cr>`" when the last stack ask did not name a CR of the part: c4-grown-no-ask, c4-asked-one, c4-asked-both.
- `merge-stack-ready.md`: card behaviour (the ask carries a grown part; a CR turning ready without growing it goes by the report's line); nothing in the code contradicts it (`grown` is growth only).

## 8. Tests and gates - 8a74b97

- `python -m pytest -q tests/test_stack_due.py tests/test_next_stack_upkeep.py tests/test_stack_shape.py tests/test_judge.py tests/test_brief_bytes.py tests/test_card_homes.py` at the head: `191 passed in 26.36s`.
- The same head tests against the base's `src` (`PYTHONPATH` the base): `ModuleNotFoundError: No module named 'chantier.stack_upkeep'` at collection: they do not pass on the previous code.
- Long gate: `work/gates/20261202-191733.log`, first line `gate CR-553 branch chantier/batch-33/cr-553-a-stack-batch-keeps-its-stack-up-to-date head 8a74b971e81b734c7c6433ba4d70b800b6f12614`, last `result: pass at 8a74b971e81b734c7c6433ba4d70b800b6f12614` (local Windows `scenario`, recorded in the hand-off facts). Its transcript shows the stack unit covering the new lines: `stack: take stack now: CR-104 (https://github.com/acme/demo/pull/43) …` beside the standing stack and `stack overdue: CR-104 (…/43) ready since 18:38`. I did not rerun `just scenario --unit stack`: the full gate passed at this head.
- CI at 8a74b97 (`gh pr checks 535`): `just check (ubuntu-latest)` pass, `just eval-dry-run (ubuntu-latest)` pass, `just scenario (ubuntu-latest)` pass 7m57s; `just check` macOS and Windows pending at the time of this note.
- `just check` and `just eval-dry-run` before the first push: the Driver's logs `work/check-8a74b971.log`, `work/eval-dry-run-8a74b971.log` (not rerun by me).

## 9. The PR description - 8a74b97

`gh pr view 535`: head 8a74b971e81b734c7c6433ba4d70b800b6f12614, draft, base CR-552's branch. Summary, Deliverables table, Blast radius (paused shape line, claim 6), Autonomous decisions (`standing`/`needed` in `stacks.py`: in the diff), Changes list and Impacts match the diff at the head (18 files, the six source files and five topics named). Known gaps name the wake left out, the record-not-forge stack line and the unproven real Foreman. No image. No role named as doer outside Internal references and Human decisions. The unchecked `Evidence` and `Verified at <sha7>` / `CI green at <sha7>` boxes are the Driver's to fill after this verdict; no `STALE` mark.

VERIFIED
