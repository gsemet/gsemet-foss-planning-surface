## Summary

The description of a pull request that chantier writes was checked so strictly that wording slips (an internal term, a badly worded bullet, a proof line missing its commit) sent a finished change back for another review pass. This change lightens the guidance given to the agent that writes the description and makes the checks refuse a description only when it would mislead its reader or would not render once posted. Every other fault comes back as a replacement text to apply, with no new pass.

## Deliverables

What changes for a reader of chantier's pull requests, and for the agents that write them:

| | Before | After |
|---|---|---|
| Guidance to the writer | a long list of rules and a heavily commented template | seven short rules; one-line section comments |
| A section with nothing to say | written as "None" | left out |
| "Internal references" | inside the collapsed "Details" block | last, after the block |
| A wording or proof-form fault | refuses the description, triggers a new pass | a `Wording: <section>: "<as posted>" -> "<replacement>"` line, applied before posting, no new pass |
| False or unproven claim, a delivered change or gap left out, an invented or dropped decision, a missing ticket, a checked Review box with no recorded pass, a description that does not render | refuses | still refuses |

The choices: all the template's sections stay; no guidance is added for the writer; a project's own template or rules still rank above the shipped card, and a fault they name as refusing still refuses.

## Blast radius

Grade: **1**. Only cards, one doc and a test figure change, no CLI code; a plain revert restores the previous behaviour.

## Autonomous decisions

- The size figures of two help topics (`closing`, `cr-rounds`) and of `inspector-audit` were raised in `test_help_topics.py`; `verifier-description` stays under its 2,004-byte ceiling at 2,000 bytes.
- After the rebase, the topic figures that the base changed meanwhile were kept as the base has them.

## Known gaps

- **UNVERIFIED:** fewer description passes in practice; it can only be counted from the next batch's description judgments.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/pr-template.md`: replaced by the approved lighter card (rules, template, nine-point audit, what blocks).
- `references/topics/verifier-description.md`: the description check blocks only on the faults above and writes the others as `Wording:` lines.
- `references/topics/closing.md`: the Driver applies the `Wording:` lines before posting, or after a `VERIFIED` pass, with no new pass.
- `references/topics/inspector-audit.md`, `references/topics/cr-rounds.md`: a failed item on the description is blocking only as the card says; other items are minor and applied by the Driver with no new review.
- `references/topics/cr-handback.md`: "Known gaps is not None" reads "lists a gap".
- `docs/use-cases.md`: describes the new layout.
- `scripts/cli/tests/test_help_topics.py`: new topic size figures.

## Human decisions

- The current PR output is good: all sections stay, Internal references leaves the fold, and the filling rules get lighter.
- A wording or proof-form fault does not block; the Driver applies the replacement and posts, and the pass stays `VERIFIED`.
- A description that does not render, and a delivered change it leaves out, still refuse.
- A project's own PR rules give a replacement too, unless the rule says the fault refuses the PR.

## Impacts

Pull requests written by chantier lose their "None" sections and show Internal references last. Fewer wording-only review round trips are expected.

## Test plan

- [x] New or changed tests (they fail on the previous code) <!-- topic size figures only: No behaviour change in the CLI -->
- [x] Local gates at `6dabc84`: `just check` passed (3876 passed, 39 skipped); the long gate `scenario` passed
- [x] Evidence: after at `6dabc84`: `help verifier-description`, `help inspector-audit`, `help closing`, `help cr-rounds` and `help cr-handback` printed from the branch
- [x] Review: approved at `65d4fb7` (carried from `65d4fb7`'s pre-rebase tree, patch unchanged by the rebase)
- [x] Verified at `6dabc84`
- [x] CI green at `6dabc84`

</details>

## Internal references

CR-595 pr-body-outside-reader
