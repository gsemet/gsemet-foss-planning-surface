## Summary

Agents working with chantier printed 858,000 characters of `help` text in 297 requests during one measured eval run, and hit 68 command-line usage errors, mostly because `help` refused the `--batch` option every other batch command takes. This cuts the most asked topics to what each reader needs, has the CLI print the needed line where it matters, and makes `help` accept the forms agents type.

## Deliverables

`help` before and after:

| Call | Before | After |
| --- | --- | --- |
| `help <topic> --batch <b>` | usage error | same output as `help <topic>` |
| `help a b` | one topic per call | each topic whole, in order, a repeat printed once |
| `help a nope` | refused, exit 1 | refused, exit 2, every unknown name with its near match, nothing printed |
| `next stack --lease <n>` | `unknown CR stack` | prints the stack, after the lease check |

Printed size of the five most asked topics, in bytes (`help <topic> --host claude`):

| Topic | Before | After |
| --- | --- | --- |
| `session-shell` (now Drivers, steering sessions and the Griller) | 3,190 | 2,919 |
| `worker-shell` (new: workers and critics) | none | 1,105 |
| `inspector-audit` | 1,249 | 973 |
| `verifier-description` with `verifier-review-box` (merged) | 2,004 | 1,509 |
| `pr-extras` (no longer prints `pr-images`) | 3,964 | 1,621 |

No role's start text budget is raised; nine are lowered. A new test caps every topic at its current size.

Each line cut from a topic, and where it went:

| Cut line | Where it is now |
| --- | --- |
| Workers' every-call shell rules (`session-shell`) | one `Shell:` line on each worker card |
| Workers' rare shell cases | new `worker-shell` topic |
| Forge texts, the user's step, `CHANTIER_ROOT`, steering folder rule, merge wait | kept in `session-shell`, no longer read by workers |
| Archive rules (`pr-extras`) | an `archive rule:` line in a Driver's facts; `ship`'s `archive missing` line |
| `verifier-review-box` whole | last bullet of `verifier-description`; "`handoff` shows the last ten" removed (the bullet names `log`, which is complete) |
| `inspector-audit` intro and "say in `minor` what you carried" | removed: the bullets and the inspector card already say both |
| Image rules reached through `pr-extras` | the cards name `pr-images` |

## Blast radius

Role cards and CLI output that every agent reads. A lost rule would change agent behaviour; a plain `git revert` restores the previous text.

Grade: 2

## Autonomous decisions

- `next stack --lease <n>` is accepted rather than the stack driver's card being changed: the form has one meaning. It prints what `stack` prints.
- `inspector-audit` stays a topic, shorter: moving it into the inspector card would take that role's start text past its budget.
- `session-shell` is split in two so a worker reads no line only a Driver or a steering session needs.
- The `archive rule:` line is printed in a Driver's facts only, so workers' start text does not grow.
- An unknown topic now exits 2, as the specification states.
- The Drivers' and steering roles' start texts grew by a few tens of bytes (full command forms), within their unchanged budgets.

## Known gaps

None

<details>
<summary>Details</summary>

## Changes

- `declare/help.py`, `commands/help.py`: several topics, `--batch` accepted and ignored, one unknown name refuses the whole call, `help topics`.
- `declare/next.py`, `commands/next_advice.py`: `next stack --lease <n>`.
- `commands/brief_closing.py` (new): each role's brief closes with its own runnable `next` form.
- `commands/facts.py`, `commands/delivery.py`: the archive lines.
- Role cards, `topics.json` and the topics above.
- `evals/kit/behaviour.py`: a call naming several topics is one help request, each topic counted; `help --batch` is no usage error.
- `AGENTS.md`, `docs/incidents.md` kept true.

## Human decisions

- Fewer cards read at start; progressive disclosure and the CLI's tools used to the full.
- What an agent reads must go down, not move: no role's start text grows.
- No rule is dropped silently: each cut line is said by the CLI, enforced by a refusal, or listed with why.
- "Help requests" counts `help` and `--help` calls together.
- A test holds every topic's size as its cap.
- The inspector's audit topic may move into its card only if that card's start text does not grow and no check is lost.
- One change, not split.

## Impacts

Agents and users can pass `--batch` to `help` and ask several topics at once. No visual change.

## Test plan

- [ ] New or changed tests (`test_help_topics.py`, `test_help_pages.py`, `test_usage_forms.py`, `test_brief_bytes.py`)
- [ ] Local gates: `just check`, `just eval-dry-run`
- [ ] Evidence
- [ ] Review
- [ ] Verified
- [ ] CI green

## Internal references

CR-577 cut-what-agents-read-help-text-and-help. The full cut table, brief figures and the measured usage-error forms are in the change's `evidence/help-cut-table.md`.

</details>
