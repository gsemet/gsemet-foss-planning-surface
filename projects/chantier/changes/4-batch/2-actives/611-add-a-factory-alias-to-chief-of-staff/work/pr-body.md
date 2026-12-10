## Summary

Running a continuous flow of changes took several instructions at every session: pick Foreman mode, keep a batch open, choose its delivery, and say where each new change goes. One invocation, `/chantier:chief-of-staff factory`, now sets this up, and the words after the first one name the next batch's mode.

## Deliverables

| Invocation | Effect |
|---|---|
| `/chantier:chief-of-staff factory` | Foreman mode; opens an empty, paused, continuously delivered stack batch when none is open |
| `/chantier:chief-of-staff factory series` | the same, with a series batch |
| `/chantier:chief-of-staff foreman parallel` | Foreman mode; the next batch is parallel, opened only on a yes |
| `/chantier:chief-of-staff direct` | direct mode, nothing opened |

In factory mode, each change called grilled enough is offered, before its specification is written, to the current batch first (recommended, never taken without an answer), then the next batch or the backlog. The retrospective waits until the user closes the batch. The skill also declares an `argument-hint` for completion.

## Blast radius

Instructions read by the agents, docs and tests only; a plain `git revert` restores the previous behaviour. Without `factory`, the one new effect is that batch words after `foreman` or `direct` set the next batch's mode.

Grade: 1

## Autonomous decisions

- The factory mode is recorded as one line in the batch's brief, so it survives a reload or a seat takeover; no CLI state or option is added, so the rules stay in the instructions.
- An open batch that carries that line is treated as a factory batch even with no word typed, because a reload carries no words.
- Misspelled batch words are not accepted: they stay part of the request, as any other text does today.
- When filing in the backlog, the change's present priority is marked as recommended, since keeping it is the likeliest choice.
- Only the factory Chief of Staff asks the new destination question; a Griller, and a session outside factory mode, keep today's, because only that one runs a factory.
- An open batch steered directly keeps its steering; the switch to a Foreman is only offered, since steering changes only on the user's word.
- The batch pause instructions also name the factory exception, so no retrospective is offered there against the factory rules.

## Known gaps

- **UNVERIFIED:** `/chantier:chief-of-staff factory`, the batch words and the resulting destination question were not tried in a real session on any host (Claude Code, Copilot, T3 Code).
- After "no factory" on a paused batch, the next retrospective covers only events since the previous pause, so the earlier factory pauses are left out of it.
- The new help topic's one-line trigger names `factory` but not the batch words after `foreman` or `direct`, which the skill also routes to it.
- **UNVERIFIED:** whether Claude Code, Copilot or T3 Code show the `argument-hint` completion.

<details>
<summary>Details</summary>

## Changes

- The Chief of Staff skill reads `factory` and the batch words, and points at a new help topic, `factory`, which holds the rules.
- The Foreman's card writes the one retrospective of a factory batch at its close instead of at each pause.
- The topics on the batch plan, the batch pause, the destination of a change and its options each gain a sentence.
- The Chief of Staff's card lists the new topic and offers no retrospective or close at a factory pause.
- README, use cases, tutorial, host rows and proofs name the new invocation.
- Tests cover the `argument-hint` line, the new topic and the grown card sizes.

## Human decisions

- The alias is `factory`; `factor` was a typo.
- Default delivery is a continuous stack; `stack`, `final-stack`, `continuous-stack` and `stack final` are accepted.
- One retrospective, at the close.
- A batch closed during the session: the agent asks whether to open another.
- The destination is asked at "grilled enough?", before the specification; typing the command is the go to open the batch.
- "Backlog" means specify then file, with a priority from P1 to P4; filing without a specification stays possible through a free answer.
- The current batch is the recommended destination, never taken without an answer.
- An empty batch pauses and stays open for the next change.
- `direct` starts nothing; `foreman <mode>` opens a batch only on a yes.
- The user's words override these defaults.

## Impacts

Users get one command for a continuous flow. Without it, behaviour is unchanged apart from the batch words.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `8aab445`: `just check-changed` against the branch below: pass; `just scenario` on Windows: pass
- [x] Evidence: at `9f4b261` (the branch below) the `factory` help topic does not exist; at `8aab445` it prints and is listed for the Chief of Staff only
- [x] Review: approved at `8aab445` (carried from 259f7f6: clean rebase, the patch unchanged)
- [x] Verified at `8aab445`
- [x] CI green at `8aab445`

</details>

## Internal references

CR-611 `add-a-factory-alias-to-chief-of-staff`, batch-35.
