## Summary

On T3 Code, the session that steers a batch (the Foreman) was woken by a heartbeat every 15 minutes. An evaluation run on T3 Code reported 9 of its 50 wakes as such heartbeats, about 18 % of its cache-read tokens (**UNVERIFIED:** figures from that run's report, not reproducible from this repository). The shipped default is now 30 minutes. A project's own `chantier.yaml` value still ranks above it.

Separately, `help stack` said nothing about a stack that shrinks to one pull request: the forge refuses a stack of one PR, so there is nothing to rebuild, and the CLI does not give that last change request the plain `ready-to-merge` ask. The topic now says both, as the CLI behaves today.

## Deliverables

The shipped T3 Code default, before and after (the other hosts are unchanged):

| Host | Steering wake before | Steering wake after |
| --- | --- | --- |
| T3 Code | 15m | **30m** |
| Claude Code | 55m | 55m |
| Copilot | 4m | 4m |

The two lines added to `help stack`, after the bullet that describes the stack as it stands:

```markdown
- A stack is rebuilt (`forge-stack rebuild`) or made (`create`) only while two PRs or more remain: the forge refuses a stack of one PR (HTTP 422). When the merges leave one PR, there is no stack to rebuild or to make.
- When one PR remains, the CLI does not give the plain `ready-to-merge` ask: that CR keeps `stacked`, so `asks "ready-to-merge <cr>"` is refused (`not alone (open: <cr> (stacked))`) and `judge` prints `no ask:`. Its readiness goes up as `asks "stack-ready-to-merge <cr> <pr>"`, which the CLI accepts, or as the plain ask with `--outside-stack "O-<k>: <why>"` on an open order that carries the user's word.
```

What the CLI does for a stack down to one CR, measured on the base's code (the CLI source is the same at the head `a9707e0`) with a prepared stack batch (three CRs, the first two merged, the third handed back): `asks "ready-to-merge"` is refused with exit 2 (`batch-01 is a stack and CR-103 is not alone (open: CR-103 (stacked))`); `judge` prints `no ask:` and routes to `forge-stack show`, then `asks "stack-ready-to-merge …"`; the shape line reads `alone asks: refused`; `asks "stack-ready-to-merge"` is accepted.

## Blast radius

Grade: **1**. A shipped default (one value), five text files that quote it, one help topic and two tests. A plain `git revert` restores the 15-minute wake. A batch already open keeps the timing it opened with; a project that sets its own `steering_wake` is unaffected.

## Autonomous decisions

- The two new `help stack` lines go after the bullet "The stack as it stands", not next to the bullet about a CR asking alone: two other changes in flight edit the neighbouring bullet of the same card, and this placement avoids a rebase conflict.
- The second line says the CLI does not give the plain `ready-to-merge` ask for the last CR (instead of calling it the ordinary ask), because the run at the head shows it is refused. The gap is not fixed here.
- The `cache_ttl` warning for T3 Code ("a wake above the cache TTL starts cold") is unchanged: 30m is above the 5m TTL, as 15m was.

## Known gaps

- The CLI refuses the plain `ready-to-merge` ask for the last CR of a stack that shrank to one PR, because the CR keeps `stacked: true` after the others merge; and `forge-stack rebuild` and `create` send the single PR to the forge, so after a refusal each tells the user to run the other. Not fixed here (out of scope: no CLI code changes); it is to be tracked separately.
- **UNVERIFIED:** the forge's HTTP 422 for a stack of one PR is quoted as the specification states it; it was not observed (no forge call was made, a stand-in forge was used offline).
- **UNVERIFIED:** the evaluation run's figures (9 of 50 wakes, about 18 % of cache-read tokens) that motivate the 30-minute default come from that run's report; no data of that run is in this repository, and the config comment quotes the wake count.
- The `steering-wake-bound` host row stays `untested` on T3 Code: no real Foreman has woken at 30 minutes yet. Whether 30 minutes is the right figure is left to the measure of idle wakes, which this change does not make.

<details>
<summary>Details</summary>

## Changes

- `config/chantier.defaults.yml`: `hosts.t3code.timing.steering_wake` `15m` becomes `30m`; the header comment gains one sentence saying why.
- `skills/chantier/references/hosts/t3code.json` (row `steering-wake-bound`), `skills/chantier/references/topics/host-heartbeat-t3code.md`, `docs/proofs/t3code.md`, `docs/hosts.md`, `docs/agents-and-models.md`: each quote of the T3 Code default now says 30 minutes. A search of `skills/`, `docs/`, `config/`, `evals/`, `scenario/`, `hooks/`, the web client, the CLI source and the tests found these six lines and no other quote of 15 minutes as T3 Code's wake outside the recorded results (`evals/results/`, `scenario/results/`, which are history and are not rewritten).
- `skills/chantier/references/topics/stack.md`: the two lines above.
- `skills/chantier/scripts/cli/tests/test_t3code_host.py`: one parametrized test; the shipped wake read through the playbook's loader with no project file is 30m for T3 Code, 55m for Claude Code and 4m for Copilot, and on T3 Code the host row and the heartbeat card name the same `30m`.
- `skills/chantier/scripts/cli/tests/test_help_topics.py`: `help stack`, printed whole, holds the two facts in their place.

## Human decisions

- T3 Code's steering wake is 30 minutes; every other host keeps its value, and a project's own `chantier.yaml` setting ranks above the shipped default. Measuring idle wakes, to find the right figure, is a separate piece of work.
- `help stack` gets two lines and nothing else.
- The hand-back for a stack down to one PR is stated only as far as the CLI does it; if the CLI refuses it, the gap is filed as a separate change and not fixed here.

## Impacts

A T3 Code Foreman on the shipped default is woken at most every 30 minutes by its heartbeat instead of every 15; the `timing:` line of the playbook prints `steering wake 30 min` for T3 Code. `help stack` says what a stack of one PR can and cannot do. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): the two tests above
- [x] Local gates at `a9707e0`: `just check` pass (3577 passed, 39 skipped); the long gate `just scenario` pass
- [x] Evidence: before at `23187bd`, after at `a9707e0`: the playbook prints `steering wake 30 min` for T3 Code (55 min Claude Code, 4 min Copilot unchanged), the host row and heartbeat card print `30m`, `help stack` adds two lines and removes none, and both new tests fail on the base and pass at the head
- [x] Review: approved at `a9707e0` (carried from `30a84bc`)
- [x] Verified at `a9707e0`
- [x] CI green at `a9707e0`: just check (ubuntu, macos, windows), just scenario (ubuntu), just eval-dry-run

## Internal references

CR-560 t3-steering-wake-is-30-minutes-help-stack-explains-a-stack-of-one (batch-33), the second half of CR-559 (t3-code-no-turn-ends-on-a-background-wai).

</details>
