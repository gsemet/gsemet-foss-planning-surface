## Summary

An agent finds its next step on its screen when it needs it, so its instruction card no longer has to spell it out. The card still says which chantier command to use and which raw command not to use, and the commands keep the shapes agents know today.

## Deliverables

- Past the context maximum, the `context:` line says what to do, with the unit and lease number filled in: `; maximum reached: <step>`.
- The hand-back step that `next` prints now says to stop background tasks first.
- `stack` (its writing forms) and `release start|go|published` end with one `next:` line; after `stack --draft` it names each case in which a CR cannot leave draft again.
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

- **UNVERIFIED:** The hand-back step's new words were checked by calling the step function directly, not through a whole run of the command: the test repository's path was too long for Windows.
- The command-shape test does not catch a newly required group of exclusive options.
- On Windows, one scenario run failed because the Chantier Board took more than 20 s to start on a loaded machine; a second run at the same commit passed. No board code changes here.
- The effect on Drivers' model calls is not proved here; a later cost eval judges it.

<details>
<summary>Details</summary>

## Changes

- `commands/context_size.py` and `core/driver_steps.py`: the step per unit (CR, stack, QA order).
- `commands/next_lines.py`, `declare/delivery.py`, `declare/release.py`: the new `next:` lines.
- Cards under `skills/chantier/references/`, `CONSTITUTION.md` ("`next`"), `docs/agents-and-models.md`, the scenario checks.
- New `tests/test_cli_shape.py` (with `main`'s new `migrate` command in its table); context, next-advice, release and stack tests extended.

## Human decisions

- "`next` gives the step" and "one shape" were kept from a review of chantier's mechanics, and all the retained items go in this batch.
- Open detail answers follow the advisors' recommendations.

## Impacts

- Where the context is not measured, the line is unchanged and the step does not appear.
- Anyone reading `; maximum reached` as the end of the line must now expect the step after it.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `23f9cc2`: `scenario` on Windows passed (second run; see Known gaps)
- [x] Evidence: before at `a7b5f42`, after at `23f9cc2`
- [x] Review: approved at `23f9cc2`
- [x] Verified at `23f9cc2`
- [x] CI green at `23f9cc2`

</details>

## Internal references

CR-691, "Lighter cards: the CLI prints the step, and command shapes stay fixed".
