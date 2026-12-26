## Summary

An agent finds its next step on its screen when it needs it, so its instruction card no longer has to spell it out. The card still says which chantier command to use and which raw command not to use, and the commands keep the shapes agents know today.

## Deliverables

- Past the context maximum, the `context:` line says what to do, with the unit and lease number filled in: `; maximum reached: <step>`.
- The hand-back step that `next` prints now says to stop background tasks first.
- `stack` (its writing forms) and `release start|go|published` end with one `next:` line.
- A test freezes the command shapes: a removed, renamed, reordered or newly required command, argument, choice or option fails it; new ones pass.
- The Driver cards are shorter where the CLI now prints the step. The pruning Driver's card grows by one short line: it had no context rule.

| Driver brief (bytes) | Before | After |
| --- | ---: | ---: |
| cr-driver | 8297 | 8055 |
| pruning-driver | 11191 | 11229 |
| release-driver | 7980 | 7860 |
| stack-driver | 7982 | 7849 |
| qa-driver | 3445 | 3355 |

## Blast radius

Several features share the CLI output changed here (context line, `next` steps, `stack`, `release`); a `git revert` restores the previous behaviour, after checking the cards and the scenario together.

Grade: 2

## Autonomous decisions

- Reduced scope, on advisors' recommendations: no command, argument or option is renamed, and the path page stays one page.
- `stack` with no CR only reads the state, so it prints no `next:` line.
- The `next:` lines of `stack` give `ship` without a lease number, as the stack's own procedure does.
- The unused "host that cannot compact" case is removed.
- A Driver running on another machine sends its measured size, so it gets the step past the maximum even on a T3 Code or Copilot batch: the size is measured there.

## Known gaps

- **UNVERIFIED:** The scenario units `parallel` and `stack` were edited but not run locally; the pipeline's scenario job runs them.
- The `next:` line of `stack --draft` says which CRs to name with the words "read no `do not merge:`", which is loose: a CR just put in draft reads `do not merge: waits for its turn out of draft`. The meaning is: no hold reason.
- The effect on Drivers' model calls is not proved here; a later cost eval judges it.

<details>
<summary>Details</summary>

## Changes

- `commands/context_size.py` and `core/driver_steps.py`: the step per unit (CR, stack, QA order).
- `commands/next_lines.py`, `declare/delivery.py`, `declare/release.py`: the new `next:` lines.
- Cards under `skills/chantier/references/`, `CONSTITUTION.md` ("`next`"), `docs/agents-and-models.md`, the scenario checks.
- New `tests/test_cli_shape.py`; context, next-advice, release and stack tests extended.

## Human decisions

- "`next` gives the step" and "one shape" were kept from a review of chantier's mechanics, and all the retained items go in this batch.
- Open detail answers follow the advisors' recommendations.

## Impacts

- Where the context is not measured, the line is unchanged and the step does not appear.
- Anyone reading `; maximum reached` as the end of the line must now expect the step after it.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `af47f2a`: none since the commit: the PR's CI is the pre-push gate
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `af47f2a`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-691, "Lighter cards: the CLI prints the step, and command shapes stay fixed".
