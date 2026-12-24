## Summary

A correction you give an agent in a session can be lost, so you have to give it again. With this change, the Chief of Staff and the Griller offer once to keep a lasting correction as one line of the project's `AGENTS.md`, which every role reads.

## Deliverables

| Case | Outcome |
| --- | --- |
| Lasting correction, no batch open, yes | One line of `AGENTS.md`, on a branch and its PR |
| Lasting correction, batch open, yes | An inbox item; the main checkout is not edited |
| Lasting correction, no | Nothing written, not asked again, not in the retro |
| Typo, wrong name or single value | No question |
| "Keep this as a rule" | Kept with no question; one line says where |
| Correction about chantier itself | Not asked; it goes to the retro (from a Griller, by way of the Chief of Staff) |

The retro's list of problems now names corrections. The change is in the cards and the role list: no new command and no CLI code change.

## Blast radius

The rule changes how two roles behave in live sessions. It touches no CLI code, and a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

The owner asked for this change as proposed; its open points were not discussed, and these readings were taken by default, please check them.

- Only the Chief of Staff and a Griller ask. On a yes the line goes to `AGENTS.md` on a branch and PR, or becomes an inbox item during a batch.
- A correction about chantier reaches the retro as a note on the change request it came up on.
- With no change request or batch to carry such a correction, the card adds nothing: it is left to the retro's offer.
- The user is not asked before a chantier correction is noted.
- "During a batch" includes a paused one.
- A Griller working in a worktree commits nothing, so it sends the line to the Chief of Staff.

## Known gaps

- **UNVERIFIED:** the tests prove that the cards say the rule, not that a live session asks at the right moment.
- A correction about chantier with no change request to carry it has no written route in the card.

<details>
<summary>Details</summary>

## Changes

- `chief-of-staff.md` and `griller-skill.md`: one paragraph each. The Griller's sits outside its "How you grill" section, which the board's Griller reads.
- `topics/retro.md`: a correction by the user counts as a problem, except one they declined to keep.
- `docs/use-cases.md`: two sentences for the user.
- `roles.yaml`: `file` joins the Chief of Staff's commands, since its card now names it.
- A new test checks the key phrases in the cards. The size caps of the cards and of the two briefs are raised.

## Human decisions

- The owner ordered the proposal: ask only after a correction that would hold next time, once per correction; keep it without asking when asked outright; no new command.
- The owner asked for default readings to be taken on every open point, to be reviewed here.

## Impacts

The Chief of Staff and the Griller may ask one more question after a correction. Their briefs are a few hundred bytes longer.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `64ca686`: None: the PR's CI is the pre-push gate
- [x] Evidence: the new test's phrase checks fail on the cards at `19ec4d0` and pass with the changes at `64ca686` (carried from `cbaea57`: neither the test nor the cards changed since)
- [x] Review: approved at `64ca686`
- [x] Verified at `64ca686`
- [x] CI green at `64ca686`

</details>

## Internal references

CR-666 "Offer to keep a user's correction as a project rule".


## After the stack restack

Head `d9d7acf`: the stack was rebased on CR-673 (#720) without conflicts, so the review and Verifier verdicts carry to this head. The SHAs above are older ones.
