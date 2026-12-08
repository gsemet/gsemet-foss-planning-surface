# 03 Agents: lead D

Batch-33 only (T3 Code host; 59 CRs of the baseline, 543 agents of CR work). Full tables:
`work/gates/agents-figures.md`, written by `03-agents.py`; per-agent rows without any id in
`work/gates/agents.json`.

## Where these figures come from

- batch-33's `events.jsonl` is gone, so the `agent` and `phase` events the specification names do
  not exist. **The study read the host's own records of the batch's agents instead** (T3 Code's
  store and the agents' transcripts, read-only, on this machine). That is a source outside the
  specification's five. Only times, byte counts, tool classes, model names, token counts and
  costs were kept; no id and no text.
- `chantier cost --batch batch-33` answers `error: unknown batch batch-33` (exit 2) for a closed
  batch. Costs are computed with the CLI's own price code on the same records; the batch record
  holds the totals ($698.05: steering $54.31, Drivers $161.93, workers $481.81).
- batch-32 ran on another host and its records are partial: it is left out here.
- Limits of the method: a shell command's class (test, dry run, gate, CI wait) is told by the text
  of the command; time between a call and its result is the tool's, the rest is the model's; a
  poll of a background command counts for that command's class.

**The go, checked.** In 01-timeline.md the go is the CR's first dated STATUS step. Against the
start of the CR's first Driver in the host's records, that step comes later by a median of 0.6 min
(min 0.1, max 25.6, 59 CRs).

## Time, tokens and cost per role

Minutes leave out the time an agent waited for a message. "per CR" is the sum of a CR's agents of
the role, median over the CRs that had one.

| role | CRs | min per agent (median) | min per CR (median) | USD per CR (median) | USD, batch | output tokens per agent (median) | model time | tool time |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Investigator | 19 | 5.2 | 5.2 | 1.51 | 33 | 28184 | 55 % | 34 % |
| Coder | 59 | 15.8 | 31.5 | 3.05 | 247 | 19179 | 22 % | 76 % |
| Inspector | 45 | 2.7 | 6.6 | 0.63 | 40 | 4643 | 20 % | 80 % |
| Verifier | 59 | 4.9 | 10.4 | 1.39 | 94 | 15788 | 38 % | 61 % |
| CR Driver | 59 | 65.1 | 75.6 | 1.71 | 124 | 31213 | 6 % | 51 % |
| Stack Driver | 26 agents, no single CR | 16.9 | - | about 0.50 | 30 | 15840 | 10 % | 63 % |
| Description pass | 33 | 0.9 | 1.7 | 0.52 | 23 | 5844 | 79 % | 21 % |
| Conflict resolver | 17 | 6.5 | 6.5 | 0.67 | 14 | 5862 | 17 % | 83 % |

A CR Driver's remaining time is mostly waiting for its workers (43 % of its own time) and for CI
(23 %).

## Where a CR's go-to-ready time goes, cut by who was working

Each minute counted once: a working worker first, else what the Driver did. Mean of 59 CRs.

| what | mean min per CR | share |
| --- | ---: | ---: |
| Coder working | 36.2 | 35.9 % |
| Driver waiting for CI | 18.0 | 17.9 % |
| Verifier working | 8.8 | 8.8 % |
| Driver running the dry run | 7.0 | 7.0 % |
| Inspector working | 6.9 | 6.8 % |
| Driver running `just check` | 5.0 | 5.0 % |
| Driver running the long gate | 4.3 | 4.3 % |
| Driver's model | 4.0 | 4.0 % |
| Driver open, doing nothing | 2.5 | 2.5 % |
| no agent of the CR | 2.4 | 2.4 % |
| everything else | 5.3 | 5.4 % |

The same minutes by what was running: test runs 23.8 (23.6 %), **model 18.8 (18.7 %)**, CI wait
18.1 (18.0 %), dry run 17.7 (17.6 %), long gate 8.2 (8.1 %), idle 5.2 (5.2 %), the rest 8.9.

**A faster model can only touch the 18.8 minutes of model time.** Gates and CI hold about two
thirds of the path.

## Model per role, per host

From `config/chantier.defaults.yml` at `132e222b`.

| role | Claude Code | Copilot | T3 Code |
| --- | --- | --- | --- |
| Investigator | claude-sonnet-5-5 | gpt-5.6-luna | inherit |
| Coder | claude-sonnet-5-5 (escalation claude-opus-5-5) | gpt-6.1-sol (claude-opus-5.5) | inherit |
| Inspector | claude-sonnet-5-5 | gpt-6.1-sol | inherit |
| Verifier | claude-sonnet-5-5 | gpt-6.1-terra | inherit |
| CR Driver | claude-sonnet-5-5, effort medium | claude-sonnet-5.5 | inherit, effort medium |
| Stack Driver | claude-sonnet-5-5, effort medium | claude-opus-5.5 | inherit, effort medium |

The project's own `chantier.yaml` sets one thing: on T3 Code, the Coder, conflict resolver and
debugger escalate to claude-opus-5-5. In batch-33 the workers ran on sonnet-5-5 or opus-5-5, the
Drivers on sonnet-5-5.

## The two models in batch-33

| role | model | agents | min per agent (median) | model min (median) | output tokens per second of model time | USD per agent (median) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Coder | opus-5-5 | 86 | 13.9 | 3.3 | 104 | 1.73 |
| Coder | sonnet-5-5 | 37 | 18.3 | 2.0 | 154 | 0.89 |
| Investigator | opus-5-5 | 5 | 4.9 | 3.8 | 98 | 2.10 |
| Investigator | sonnet-5-5 | 14 | 6.9 | 3.9 | 145 | 1.23 |
| Verifier | opus-5-5 | 23 | 5.1 | 2.8 | 104 | 1.19 |
| Verifier | sonnet-5-5 | 77 | 4.8 | 1.9 | 142 | 0.63 |
| Inspector | opus-5-5 | 28 | 2.3 | 0.8 | 88 | 0.55 |
| Inspector | sonnet-5-5 | 73 | 3.0 | 0.6 | 127 | 0.28 |

The two did not get the same tasks (opus is the escalation), so this is not a comparison of
quality or of total time. sonnet wrote its tokens faster in all four roles, yet its agents ran
longer as Coder, Investigator and Inspector and a little shorter as Verifier (4.8 against 5.1 min):
here the token rate alone does not tell which agent is shorter.

## Which roles could move to a faster model

Time dominated by model output: the description pass (79 %), the debugger (63 %) and the
Investigator (55 %). On a CR's path they hold 1.0, 0.1 and 0.9 min on average. The Verifier is at
38 % of 8.8 min. A model twice as fast on all four would save at most about 2.4 min per CR on
average (half of: 0.8 + 0.1 + 0.5 + 3.3 = 4.7, that is 2.35), and no data says what such a model would cost in
precision. The guard that would show a loss: NOT VERIFIED verdicts (Verifier, description pass),
inspection rounds (Investigator), red CI on `main` after a merge. **Not proposed**: small gain,
unmeasured risk.

The Coder, Inspector and conflict resolver spend 76 to 83 % of their time in tools. Their lever
is the gates (02-gates.md), not the model.

## Start briefs

`read at start` is what the agent's reads of its brief, cards and skill returned; `first own
action` is the first tool call that is none of those.

| role | brief bytes (median) | read at start, bytes | first tool call, s | first own action, s |
| --- | ---: | ---: | ---: | ---: |
| Investigator | 5180 | 5511 | 1 | 3 |
| Coder | 5414 | 5715 | 2 | 3 |
| Inspector | 5983 | 6231 | 2 | 3 |
| Verifier | 8045 | 8120 | 2 | 4 |
| Conflict resolver | 6312 | 6745 | 3 | 4 |
| CR Driver | 11651 | 12282 | 2 | 4 |
| Stack Driver | 7744 | 10280 | 1 | 4 |

**Gain of a shorter brief:** an agent reaches its own work 3 to 7 seconds after it starts. With
about 9 agents per CR, the whole start is under 1 min per CR, so halving every brief would save
well under half a minute. Cards and help topics read later in a run are not measured here.
**Precision cost: not measured.** No batch ran with shorter briefs, so no data says what an agent
would miss when its brief holds less of its card. The guard that would show a loss: inspection
rounds and NOT VERIFIED verdicts per CR, and the CLI's refusals of a role's commands (a rule the
agent no longer read), counted in the batch's events. **Not proposed** for speed (cost is another
question, outside this study).
