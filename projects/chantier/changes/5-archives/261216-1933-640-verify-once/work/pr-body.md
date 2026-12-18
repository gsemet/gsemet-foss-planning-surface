## Summary

A batch paid for the same proof several times: passes that only checked the PR description, inspector and verifier passes after a rebase that left the change as it was, repeat passes that started from nothing, and verifiers that re-ran checks CI already owns. This change makes each proof once, and a repeat pass judges only what changed.

## Deliverables

- **A clean move owes no new pass.** A rebase or restack is clean when each commit keeps the same added and removed lines, in the same place, even if the context around them moved. `ship` then says that no new inspector and no new verifier is owed. The test fails closed: a line that moved to another place, a renamed file or a rewritten spot is not clean, and a delta pass runs. The long gate keeps its exact patch ids and its own rules, so the verdict and the gate can carry separately.
- **State recorded before a move.** `phase <cr> rebase` and `ship` record the head and base SHAs, so a move before the first verdict is compared with something. With no record, the move is not proved clean.
- **One description check.** The inspector no longer reads or audits `pr-body.md`; the full verifier pass no longer judges it. The short pass on the posted description, just before the PR turns ready, is the one check. Later passes run only after a `NOT VERIFIED`, an image attached afterwards, or a CR taken back for a new round. `brief verifier` keeps a copy of the checked text; `ship` and `handback` say when the description changed after its check (SHA marks alone are not reported) and refuse nothing. `ship` also names lines of `pr-body.md` that hold a commit, file or line count.
- **A repeat pass judges the delta.** `brief inspector` and `brief verifier` add the previous findings, the heads and bases judged and now, and the command that shows the interdiff. `brief verifier --pass normal|matrix|description|image` says which pass it is; short passes never overwrite the findings the next normal pass reads. The inspector's diff copy is saved under the CR's scratch folder, with no git write.
- **The verifier's own checks.** The verifier card and `brief verifier` say which checks are never the verifier's (the test suite, the fast gate, anything owed to CI or the Driver), where their proof is, the single way out, and that each image is opened once. `verdict` matches nothing.
- Cards, docs, the scorecard (C7, J8) and the scenario README follow; one shared sentence replaces each "exact patch id" wording. The J8 quiz case is replaced by one on the new rule.

Sizes of the cards read by each role (bytes in git, before → after): `verifier.md` 6084 → 6124, `inspector.md` 3242 → 2841, `topics/cr-path.md` 10290 → 10150.

## Blast radius

Grade: 2. The CLI's carry decision for verdicts and the briefs of the inspector and the verifier change, and so do the cards the Driver follows. A revert restores the previous behaviour, but reverting only part of it leaves cards and CLI out of step.

## Autonomous decisions

- Short verifier passes write `verify-description.md` or `verify-image.md`, and the Driver keeps each inspector reply as `work/inspector-r<n>.json`, so no short pass overwrites a normal pass's findings.
- The place test lives in a new `carry_place.py`, the description helpers in `body_check.py` and the delta and copy code in `brief_once.py`, to keep files under the project's size limits.
- The verifier brief's byte budget in `test_brief_bytes.py` goes from 8,900 to 9,200 for the new rule and delta block.
- `ship` with no recorded state and no verdict says the move is not proved clean; the scenario runs `phase <cr> rebase` first, as a Driver does.

## Known gaps

- `verifier.md` grows by 40 bytes (the discipline and image rules) while `inspector.md` and `cr-path.md` shrink by 541 together.
- The cost saving and the quality hold are not measured here: they need the batch-end cost eval and the next batch's retro.

<details>
<summary>Details</summary>

## Changes

- `commands/crs.py`, `carry_place.py`, `carry.py`: the verdict's carry test (`-U0` patch id and block places); the gate's test is unchanged.
- `commands/delivery.py`, `driver_notes.py`, `driver.py`, `body_check.py`: recorded state, the description copy and drift note, count-line advice.
- `commands/brief.py`, `brief_once.py`, `registry.py`, `declare/brief.py`: the pass option, delta block, saved copies, verifier discipline text.
- Cards under `skills/chantier/references/`, `docs/`, `evals/`, `scenario/`, `CONTRIBUTING.md`, `AGENTS.md` (the `brief` bullet names the copies it writes).

## Impacts

Drivers owe fewer sessions after a clean rebase and after each description edit. A session that gets a repeat pass reads a delta block first.

## Test plan

- [x] New or changed tests (they fail on the previous code): carry cases on real git repositories, recorded state, `handback ready` after a clean move, description drift, delta briefs, the verifier discipline text.
- [x] Local gates at `a9b0c8a`: `just check-changed origin/main` (897 passed, 1 skipped); long gate `just scenario` on Windows: pass.
- [ ] Evidence: before at `a6a026c`, after at `a9b0c8a` (command output, no image)
- [x] Review: approved at `a9b0c8a` (round 4, `committed as a9b0c8a`)
- [ ] Verified at `a9b0c8a`
- [ ] CI green at `a9b0c8a`

</details>

## Internal references

CR-640, batch-36.
