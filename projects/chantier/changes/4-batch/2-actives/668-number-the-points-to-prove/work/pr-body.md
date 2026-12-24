## Summary

A specification can ask for several points to be proved, and nothing noticed when one of them was forgotten: `verdict <cr> VERIFIED` only checked that `work/verify.md` existed and named the head. Each point now carries an id (`C1`, `C2`, ...) and `VERIFIED` is refused while an id has no line. A point that cannot be proved is not a trap: an `UNVERIFIED: <reason>` line is enough.

## Deliverables

- `verdict <cr> VERIFIED` names every point of the specification that has no line in `verify.md`, and records no verdict until each has one.
- The specification writer's card asks for ids on the points to prove; the Verifier's card asks for a line per id.
- Tests, a scenario step, the gates page and the scorecard line that describe the refusal.

The same prepared CR, with three numbered points and no line for the third.

Before (exit 0):

```text
verdict CR-101 VERIFIED at 4cf07c1
```

After (exit 2, no event):

```text
error: CR-101: verdict VERIFIED needs a line in <project>/.agents/changes/4-batch/2-actives/101-note-one/work/verify.md for each point of 03-change-spec.md; none for C3: start a line with the id, then its proof, "carried from <sha7>: <reason>" or "UNVERIFIED: <reason>"
```

No screenshot: the change is a command's error text, quoted above.

## Blast radius

The CLI's `verdict` command can now refuse where it recorded before, only for a specification that numbers its points. Specifications without ids behave as before, and a plain `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

Defaults taken without the project owner's answer, to be confirmed at review:

- A specification with no ids is not refused, so existing ones keep working.
- A claim carried from an earlier commit keeps its earlier SHA, under the same id.
- The specification reviewer gets no new check.
- Ids are compared as numbers: `C01` and `C1` are the same point.
- In `verify.md`, any indentation is allowed before an id; only fenced blocks are skipped.

## Known gaps

- The check only asks that a line exists: it does not judge the proof, nor compare its SHA with the head.

<details>
<summary>Details</summary>

## Changes

- `commands/delivery.py`: the ids are read from the specification's evidence section and matched against the lines of `verify.md`.
- `lifecycle/links.py`: the fenced-block skipping is shared, with no change of behaviour.
- `references/spec-writer.md` and `references/verifier.md`: one sentence each; the spec-writer brief's byte figure is raised for it.
- `tests/test_verdict_note.py`, `scenario/run_scenario.py`, `scenario/README.md`, `evals/SCORECARD.md`, `docs/gates.md`.

## Impacts

A Verifier answers each numbered point with its own line; one line answers one id.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`: None yet
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-668, batch-37, stacked on the branch of CR-661.
