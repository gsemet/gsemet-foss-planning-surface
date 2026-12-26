## Summary

On T3 Code, the spec-writer, the spec critic and the retro critic each started as a full thread. A thread's first call is about 51,700 tokens, a native subagent's about 21,500. They now start as native subagents of the session that needs them, as the workers already do.

The trade-off: the session that starts the agent is busy until it replies (about 3 minutes, 6 at most in an earlier cost study), and there is no thread to open.

The expected gain is supported for the two critics only: in the study's comparison of real runs, native critics were cheaper (spec critic $1.88 against $3.04, retro critic $1.22 against $2.05) and native spec-writers were not ($1.65 against $1.57, with twice the calls, on other specifications and older cards). The study's figure of $0.49 per change request is a simulation, not a measure.

## Deliverables

- On T3 Code, `host start-spec-writer`, `host start-spec-critic` and `host start-retro-critic` give a foreground `Agent` start first, and keep `delegate_task` for the models `Agent` cannot run.
- The texts that said "in the background" for these agents now follow the host's row.
- The proof records say what was seen of these native starts, and what was not.

## Blast radius

Several roles' start instructions on one host; no change to the CLI's code. A plain `git revert` restores the thread starts.

Grade: 2

## Autonomous decisions

- The spec-writer and spec critic rows pass effort `high` when none is printed, because a native subagent would otherwise take the effort of the session that starts it.
- The spec-writer row says to send several starts in one message, so that they can run together.
- The size limit of the reference texts checked by the tests is raised to hold the new rows.

## Known gaps

- The proof records cover the chantier project's own sessions only, and none of those shows a native retro critic on Fable 5.2 on T3 Code; eval workspaces were not used for them.
- The Chantier Web help and the how-chantier-works diagrams still say the spec-writer runs in the background.
- Not seen: a native spec-writer on Claude Opus 5.6.
- Not in the proof records: an effort passed at a native start.
- Not seen: several native spec-writer starts sent in one message.
- Untested: the `delegate_task` way of the three rows.
- The cost gain per specification is not measured.
- The local Windows `scenario` run was not made: in a stack only the change on top owes it; this one is not yet stacked and owes it if it joins on top.
- On T3 Code, the list of roles of the `model-at-start` row does not name the Griller, although a Griller now reads it for these starts.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/hosts/t3code.json`: the three rows take two ways, `Agent` (proved) and `delegate_task` (untested, limited cases).
- `references/concepts.md`: a host row may name a default effort for a start when none is printed.
- `references/topics/grill-specify.md`, `references/topics/grill-critic-steps.md`, `references/topics/host-sessions-t3code.md`, `references/spec-writer.md`, `references/spec-critic.md`: the start is the host row's; the running marker covers a foreground start.
- `docs/proofs/t3code.md`, `docs/agents-and-models.md`, `docs/hosts.md`, `docs/use-cases.md`, `README.md`, `CONTRIBUTING.md`: the same, for readers.
- `tests/test_host_rows.py`: the order and limits of the three rows' ways.

## Human decisions

- All three T3 Code rows start a native subagent.
- The critics stay on Fable 5.2, never inherited.
- The detail follows the study's recommendation: a foreground `Agent` with the role's agent file, with the prompt, model and effort that `brief` gives.

## Impacts

On T3 Code, a session that writes or checks a specification waits for the reply instead of going on, and no thread appears for it.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `8d2f77c`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `7247439` (the new test fails for the three rows), after at `8d2f77c` (it passes)
- [x] Review: approved, then committed as `8d2f77c`
- [x] Verified at `8d2f77c`
- [x] CI green at `8d2f77c`

</details>

## Internal references

CR-693 (batch-37); the study of 2026-12-24, proposal 2.
