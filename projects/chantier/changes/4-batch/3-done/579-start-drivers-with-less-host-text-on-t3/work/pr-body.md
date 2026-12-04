## Summary

On the T3 Code host, an agent that takes one change from specification to pull request (a Driver) starts with a very large fixed prefix: the host's tool definitions, skill and agent lists and its own text, re-read on every model call. This change looked for a way to start such an agent lighter, tried each one for real, and found none among the settings T3 Code offers. It records that limit and its proof.

## Deliverables

One line in the T3 Code host file states the limit, and the host's proof page holds every trial with its figures. No behaviour changes: Drivers start as before.

| Way tried | First model call | Applied |
| --- | --- | --- |
| Delegated child thread, as today | 62,200 or 68,600 tokens | already in use |
| The same with each role, the default interaction mode, a lower effort and each other option | no smaller (one option adds about 6,300) | no |
| The provider's background subagent | 35,300 to 35,800 tokens | no: the host's own text forbids it |

The two sizes of the first row follow whether one MCP server had connected before the first call, not any setting.

```mermaid
flowchart LR
  S[steering session] -->|delegate_task, kept| D[Driver thread: 45-52k tokens of host text]
  S -.->|background Agent: measured, not applied| N[subagent: 35k tokens in all]
```

## Blast radius

Grade: 1

A host row's text and a proof page. A plain revert restores them.

## Autonomous decisions

- The background subagent is not applied, although a trial showed it starting a worker, delivering a message, waking its parent and waiting past ten minutes: T3 Code's own text says never to start one.
- No request to shorten this project's own skill and agent descriptions is written: they are 3.3 % of the first call, under the tenth set as the threshold.
- To keep the host row at its four lines, its two lines about workers are merged into one.
- A request to T3 Code is drafted and kept out of this change; it is posted nowhere without the owner's word.
- Taken as a cautious default for the project's owner: every means is tried for real before it is written and only a proved one is applied; if none exists, deliver the proof, the host line and the text of what to ask T3 Code.
- Taken as a cautious default for the project's owner: no setting of the user or of T3 Code is changed and none of the user's skills or tools is disabled.
- Taken as a cautious default for the project's owner: a Driver loses no ability.

## Known gaps

- A Driver still starts with 45,000 to 52,000 tokens of host text; the target of a first call under 25,000 tokens is not met.
- **UNVERIFIED:** the subagent trials' parents were delegated child threads, not a top-level thread; messaging or stopping it from a later turn, and a restart of T3 Code meanwhile, were not tried.
- Not tried: the plan interaction mode and narrower runtime modes (both pause for the user's approval), effort values above medium.
- The figures were measured on Windows with one model, in this repository, whose own instructions are about 17,000 of the tokens.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/hosts/t3code.json`, row `start-driver`: a means line with the limit and a pointer to the proofs; the two worker lines merged.
- `docs/proofs/t3code.md`, section `start-driver`: the baseline, the settings tried, the parts of the prefix and the subagent trial, dated.

## Human decisions

- Drivers should start with less host text, one of the changes ordered to lower the cost of a run without losing precision.

## Impacts

Readers of the T3 Code host file see the limit. No visual change.

## Test plan

- [x] No behaviour change
- [x] Local gates: `just check` (3796 passed, 39 skipped), run before the clean restack, at `716d79d` (carried from `0b555d9`); `just scenario` passed locally on Windows at `716d79d` (carried from `0b555d9`)
- [x] Evidence: the trial figures in the proof page, read from the trial sessions' transcripts, measured on the main branch at `b3ac827` (the figures are the host's, not this change's)
- [x] Review: approved before the restack, at `716d79d` (carried from `0b555d9`) (same patch)
- [x] Verified before the restack, at `716d79d` (carried from `0b555d9`): the host command prints the limit, the figures match the trial transcripts, and no setting or home path is in the change
- [x] CI green at `716d79d` (carried from `0b555d9`): `just check` (Linux, macOS, Windows), `just eval-dry-run`, `just scenario` (Ubuntu)

## Internal references

- CR-579 light-start. Trials: `work/light-start/trials.md`; the draft request: `work/light-start/ask-t3code.md`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
