# Study: where a CR's tokens go, and which calls could disappear

2026-12-24. Data: the cost evals run 9 to run 13, and batch-37 (16 CRs) as it stood on 2026-12-24 at
08:45 UTC, still running. Every figure is measured from transcripts unless marked *simulated* (the
recorded calls, priced again with one thing changed) or *not measured*.

## Summary

1. Run 13 costs $2.19 per CR; batch-37 costs $8.82. The eval has no long wait, a tiny `AGENTS.md` and no spec-writer, so it hides most of what a real batch pays.
2. Biggest lever, **−$0.73 per CR** (simulated): workers wait up to 10 minutes in one command, their 5-minute cache expires, and the whole context is written again. Waiting in slices under 4.5 minutes avoids it.
3. Second, **−$0.49 per CR** (simulated; one natural comparison does not confirm it): start the spec-writer as a native subagent on T3 Code, not as a thread (first call 51,700 → 21,500 tokens).
4. Third, **−$0.36 per CR** (computed, never tried on T3 Code): the owner's machine settings, which remove tools and skills the agents hardly use.
5. A Driver's first call is 50,000 to 51,000 tokens, not 53,000 (that is run 13's highest). About 3,000 of them are chantier's own. T3 Code gives chantier no option to make a thread start lighter.
6. A worker's first call is 12,000 tokens in the eval, but 21,000 in chantier's own repository (`AGENTS.md` and the memory index).
7. Fusing `note` and `phase` saves nothing: none of the CR Drivers' 173 calls in run 13 held only bookkeeping, and 9 of 781 in batch-37. Their text costs less than one cent per CR.
8. All back-to-back chantier-only calls together are worth at most $0.09 per CR in run 13 and $0.06 in batch-37.
9. No proposal rewrites a Driver's path. `driver-commands < 25` measures the wrong thing, since commands share calls.
10. Not measured: Copilot, any setting tried on T3 Code, the effect of a change on quality or on wall time, the thinking text, the cost of a compaction itself.

## 1. Where the tokens go

"Re-read" is the average number of cache-read tokens per call. "First-call share" is the first call's
size times the number of calls, over all cache-read tokens. Dollars use the CLI's prices; Sonnet 5.6
and Opus 5.6 are priced as 5.5 (the CLI has no 5.6 row yet, so `chantier cost` shows batch-37 far too low).

### Run 13 (5 CRs, 643 calls, 33.96 M cache-read tokens, $10.96)

| role | agents | calls per agent | first call, median (min to max) | of it read / written | re-read per call | first-call share | $ per agent | $ per CR |
|---|---|---|---|---|---|---|---|---|
| CR Driver | 5 | 34.6 | 50,009 (48,354 to 53,659) | 30,801 / 19,202 | 78,702 | 65% | 0.68 | 0.68 |
| Verifier | 15 | 12.3 | 12,405 (12,265 to 12,647) | 9,739 / 2,664 | 26,985 | 46% | 0.17 | 0.50 |
| Foreman | 1 | 67 | 54,249 | 37,350 / 16,897 | 106,773 | 51% | 1.38 | 0.28 |
| Stack driver | 1 | 62 | 49,816 | 30,801 / 19,013 | 82,651 | 60% | 1.05 | 0.21 |
| Retro critic (Fable) | 1 | 9 | 11,104 | 0 / 11,102 | 25,567 | 43% | 0.74 | 0.15 |
| Inspector | 10 | 5.0 | 11,838 (11,763 to 11,955) | 9,209 / 2,627 | 16,607 | 71% | 0.07 | 0.13 |
| Coder | 5 | 9.2 | 12,555 (12,489 to 12,699) | 9,785 / 2,815 | 22,291 | 56% | 0.13 | 0.13 |
| Conflict resolver | 4 | 9.5 | 12,592 | 9,825 / 2,776 | 20,130 | 62% | 0.09 | 0.07 |
| Investigator | 2 | 7.0 | 11,910 | 4,722 / 7,185 | 18,110 | 66% | 0.12 | 0.05 |

### Batch-37 (16 CRs, 3,837 calls, 335.7 M cache-read tokens, $141.18 at the cut)

| role | agents | calls per agent | first call, median (min to max) | of it read / written | re-read per call | first-call share | $ per agent | $ per CR |
|---|---|---|---|---|---|---|---|---|
| Verifier | 55 | 17.7 | 21,236 (21,127 to 21,719) | 9,803 / 11,534 | 67,660 | 32% | 0.63 | 2.16 |
| Coder | 28 | 27.2 | 21,594 (21,356 to 22,374) | 9,849 / 11,848 | 69,264 | 31% | 1.06 | 1.85 |
| Spec-writer (Opus, T3 thread) | 19 | 9.3 | 51,983 (50,475 to 52,001) | 26,035 / 25,947 | 88,198 | 59% | 1.27 | 1.51 |
| CR Driver | 21 | 37.2 | 50,831 (50,805 to 52,504) | 26,503 / 24,326 | 96,010 | 54% | 0.99 | 1.30 |
| Inspector | 37 | 9.5 | 20,793 (20,636 to 21,724) | 9,273 / 12,100 | 46,723 | 45% | 0.30 | 0.70 |
| Foreman | 2 | 207 | 58,195 (55,790 to 60,600) | 28,664 / 29,529 | 168,413 | 36% | 5.37 | 0.67 |
| Stack driver | 1 | 207 | 52,286 | 26,503 / 25,781 | 158,758 | 33% | 6.77 | 0.42 |
| Conflict resolver | 10 | 13.9 | 21,368 | 9,889 / 11,522 | 34,496 | 62% | 0.22 | 0.14 |
| Investigator | 1 | 30 | 20,942 | 0 / 20,940 | 79,401 | 26% | 1.23 | 0.08 |

Some of the 19 specifications may be for CRs of a later batch, so the spec-writer's per-CR figure is an upper one.

### What the owner's figure was, corrected

- "A Driver's first call is near 53,000 tokens": that is the two highest Drivers of run 13 (53,700). The median is **50,009** in run 13 and **50,831** in batch-37.
- "A worker's is about 12,000": true in the eval's small sandbox. In chantier's own repository it is **about 21,000**: 6,163 tokens of `AGENTS.md` and 2,263 of the memory index come on top.
- "Before it reads any chantier text": nearly. The agent list, the skill list and the prompt that chantier brings are about 3,000 tokens.
- The first calls of the Drivers, the Foreman and the stack driver, re-read at each call, are about 46% of run 13's cache-read tokens, and about 23% of batch-37's (from the two tables). In a real batch the first call weighs half as much, because sessions grow longer.

### Where the dollars go, by kind of token

| | 5-minute cache writes (workers) | 1-hour cache writes (threads) | cache reads | output |
|---|---|---|---|---|
| Run 13 | $2.47 | $2.05 | $3.42 | $3.02 |
| Batch-37 | $41.36 | $30.07 | $35.13 | $34.61 |

Cache **writes**, not reads, are half of a real batch's cost. A thread's session writes at the 1-hour price
($4 per million on Sonnet), a native worker at the 5-minute price ($2.50).

### A cost the eval never shows: the cache that expires while a worker waits

A worker's cache lives 5 minutes. When one command runs longer, the next call writes the whole context again.

| batch-37 | full rewrites | lost |
|---|---|---|
| Coder | 54 | $9.49 |
| Verifier | 21 | $4.06 |
| Stack driver (gaps of 60 to 75 minutes) | 4 | $1.16 |
| Inspector | 5 | $0.77 |
| CR Driver | 2 | $0.37 |
| Foreman (its two compactions) | 2 | $0.29 |
| Conflict resolver, investigator | 2 | $0.18 |
| Runs 12 and 13, all roles | 0 | $0 |

The workers' gaps gather at 8 to 10 minutes: foreground commands started with the longest time limit
(`just check-changed`, the scenario gate, `gh pr checks`). They follow a line of the card
`topics/worker-shell.md`: "No `sleep`, no polling loop, no background task: run what you wait for in the
foreground." The CR Drivers wait as long (more than 50 waits of 5 to 10 minutes) and lose almost nothing,
since their cache lives one hour.

## 2. What the 50,000 tokens of a Driver's first call hold

The transcripts hold more than expected: recent versions of Claude Code record the first request's system
prompt, tools and messages. So the parts below are measured in characters, then turned into tokens with a
ratio fitted on 3,393 recorded first calls (median error 150 tokens, 95% within 560). The parts add up to
within 1% of the measured call.

| part | run 13, tokens | batch-37, tokens | who can shrink it | confidence |
|---|---|---|---|---|
| Claude Code tools the Driver's agent file does not list (AskUserQuestion, ListAgents, ReportFindings, ScheduleWakeup, Skill, ToolSearch, Workflow) | 7,920 | 7,599 | host option, or the owner's settings | high |
| Tools the agent file does list | 6,342 | 6,092 | nobody: the Driver uses them | high |
| PowerShell tool | 3,510 | 3,442 | the owner's settings | high |
| Artifact and Claude Docs tools | 9,449 | 246 | the owner's settings (connectors) | high |
| T3 Code's own tools | 898 | 863 | T3 Code | high |
| System prompt (T3 Code's text and the memory instructions included) | 5,405 | 7,474 | the host | high |
| Project `AGENTS.md` | 263 | 6,163 | the project | high |
| Memory index | 0 | 2,263 | the owner | high |
| Skill list: the claude.ai skills | 3,553 | 3,748 | the owner's settings | high |
| Skill list: other skills of the machine | 3,042 | 3,172 | the owner's settings | high |
| Skill list: chantier's 5 | 614 | 643 | **chantier** | high |
| Agent list: chantier's 18 | 2,206 | 2,313 | **chantier** | high |
| Agent list: others | 1,966 | 2,100 | the owner (plugins) | high |
| Names of the tools loaded on demand | 1,959 | 1,782 | the owner's settings | high |
| Instructions of the MCP servers | 1,038 | 273 | the owner's settings | high |
| Prompt, environment, git status, wrappers | 1,626 | 1,656 | **chantier**, for the prompt (a few hundred) | medium |
| Constant of the fit, not explained | 1,600 | 1,478 | unknown | low |
| **Sum** / measured mean | **51,392** / 51,136 | **51,307** / 51,379 | | |

The host adds 4,684 tokens at run 13's second call, and 1,378 at batch-37's (servers that connect late).

### How each host starts a Driver

| host | how | does the agent file's `tools:` list apply | first call |
|---|---|---|---|
| T3 Code | a thread, by `delegate_task` | no: `delegate_task` and `t3_thread_launch` take no agent file, tool list or skill list (their live schemas, read today) | about 50,000 |
| Claude Code | a background subagent with the agent file `chantier:cr-driver` | yes | 24,000 median over 634 older sessions in chantier; 27,800 *estimated* today |
| Copilot | a background `task` | not measured (no transcript reader) | not measured |

`docs/proofs/t3code.md` already records that no `delegate_task` setting shrinks a thread. T3 Code also
tells each session never to start a background `Agent`.

**Would a native Driver on T3 Code be cheaper?** Not in a real batch. *Simulated* on the recorded calls:

| | run 13, per CR | batch-37, per CR |
|---|---|---|
| Driver today (thread, 1-hour cache) | $0.68 | $1.30 |
| Native Driver, 5-minute cache | $0.46 (−$0.22) | $2.68 (**+$1.39**, an upper bound: a cache lost at each long CI wait) |
| Native Driver, waits cut at 4.5 minutes | $0.46 | $1.64 (+$0.35) |
| Native Driver with a 1-hour cache | $0.55 (−$0.13) | $1.19 (−$0.11) |

The older native Drivers did lose 1.7 to 2.6 caches each. The best case saves $0.11 per CR against T3 Code's
own rule: not worth it.

### What each lever is worth

| lever | whose | tokens off each call | $ per CR, batch-37 | $ per CR, run 13 |
|---|---|---|---|---|
| Project `AGENTS.md`, all of it, all roles | the project | 6,163 | 0.386 | 0.009 |
| Memory index, all roles | the owner | 2,263 | 0.142 | 0 |
| PowerShell tool off, all roles | the owner | 3,442 | 0.128 | 0.044 |
| claude.ai connectors off (Artifact, Docs, instructions, names) | the owner | 1,000 to 12,600 | 0.064 | 0.215 |
| claude.ai skills off | the owner | 3,748 | 0.062 | 0.041 |
| Deny Workflow, ReportFindings, ListAgents, ScheduleWakeup | the owner | about 5,000 | 0.053 | 0.031 |
| Claude Code's bundled skills off | the owner | about 2,850 | 0.048 | 0.031 |
| chantier's agent list, all of it | chantier | 2,313 | 0.038 | 0.025 |
| chantier's skill list, all of it | chantier | 643 | 0.011 | 0.007 |

For scale: 1,000 tokens off the project's text save $0.063 per CR in batch-37; 1,000 tokens off the Drivers'
threads alone save $0.010.

**The target `driver-first-call < 25,000`** cannot be met by chantier on T3 Code. With every owner setting
above, a Driver would start near 25,700 tokens in the eval and 35,000 in chantier (computed). The target's other
half, "the limit written down with its proof", is the one that can be met.

## 3. The bookkeeping commands

### How often a command has a model call to itself

| | CR Drivers, run 13 | CR Drivers, batch-37 | Stack driver, run 13 / batch-37 | Foreman, run 13 / batch-37 |
|---|---|---|---|---|
| Model calls | 173 | 781 | 62 / 207 | 67 / 415 |
| chantier commands | 205 | 1,002 | 61 / 234 | 90 / 313 |
| Calls that hold them | 103 | 456 | 34 / 110 | 40 / 149 |
| Calls holding only `note`, `phase` or `lease` | **0** | **9** | 2 / 1 | 0 / 0 |

The commands of the CR Drivers. "Alone" means the only thing in its model call.

| command | run 13: count | with other chantier commands | with git, gh or a tool | alone | batch-37: count | with others | with git, gh or a tool | alone |
|---|---|---|---|---|---|---|---|---|
| `note` | 49 | 45 | 4 | 0 | 133 | 125 | 5 | 3 |
| `brief` | 31 | 27 | 1 | 3 | 124 | 103 | 12 | 9 |
| `phase` | 26 | 23 | 3 | 0 | 105 | 88 | 15 | 2 |
| `help` | 25 | 17 | 4 | 4 | 109 | 94 | 6 | 9 |
| `ship` | 14 | 9 | 5 | 0 | 59 | 53 | 6 | 0 |
| `next` | 10 | 9 | 0 | 1 | 43 | 42 | 1 | 0 |
| `gate` | 8 | 8 | 0 | 0 | 6 | 4 | 2 | 0 |
| `handback` | 8 | 5 | 0 | 3 | 23 | 16 | 0 | 7 |
| `host` | 8 | 5 | 0 | 3 | 69 | 65 | 0 | 4 |
| `push` | 7 | 5 | 0 | 2 | 28 | 15 | 8 | 5 |
| `round` | 5 | 4 | 0 | 1 | 29 | 28 | 0 | 1 |
| `rules` | 5 | 5 | 0 | 0 | 21 | 21 | 0 | 0 |
| `verdict` | 4 | 1 | 0 | 3 | 18 | 17 | 1 | 0 |
| `lease` | 0 | | | | 109 | 47 | 58 | 4 |
| `status` | 2 | 2 | 0 | 0 | 42 | 42 | 0 | 0 |
| `log` | 1 | 1 | 0 | 0 | 34 | 31 | 2 | 1 |
| `handoff` | 2 | 2 | 0 | 0 | 16 | 16 | 0 | 0 |
| `msg` | 0 | | | | 11 | 9 | 0 | 2 |

The stack driver's main ones, run 13 / batch-37: `ship` 10 / 35, `stack` 8 / 28, `forge-stack` 5 / 33, `push` 3 / 31,
`lease` 3 / 29, `brief` 8 / 17, `note` 9 / 6. The Foreman's: `next` 15 / 71, `agents set` 7 / 42 (9 alone in
batch-37), `status` 8 / 36, `brief` 7 / 23, `take` 5 / 22. All rows are in `scripts/out/q3.txt`.

**Drivers already fuse.** A chantier call of batch-37's Drivers holds 2.2 commands on average. The text of `note`
and `phase` (15 per CR) costs $0.007 to $0.008 per CR, written and re-read.

### What `note` and `phase` record, and who reads it

| | `note` | `phase` |
|---|---|---|
| Records | a dated line on the CR, and an event | the CR's step, its time, sometimes a SHA |
| Read by | `STATUS.md` (last 10), the status row, `brief` and `handoff` for a restarted Driver (last 10), `log`, `takeable` (news on a blocked CR), the retro draft (its `refused:` lines) | the Step column (status, board, TUI), the board's Gantt and step times, `next`'s advice, `lease`; `carry` reads the SHAs of `phase rebase` to spare a new inspector |
| Not read by | the cost code | the cost code |
| Asked by the card, run 13 | 36 of 49: closing step 16, before the first push 8, approved at a head 7, committed as 5 | all 26: `cr-path.md` asks one before each step but `round`, `gate`, `push` and `ship` |
| The agent's own choice | 13 of 49: CI news 7, rebase 1, other 5 | none |

### What a command already run could record itself

| line | could be written by | run 13 | calls saved |
|---|---|---|---|
| `phase verifier`, `inspector`, `investigator` | `brief <role>` (15 of 16 already sit beside it) | 16 | 0 |
| `phase coder` | `round` (2 of 2 beside it) | 2 | 0 |
| `note` "before first push: … pass" | `gate` (8 of 8 beside it) | 8 | 0 |
| `note` "closing: …" | `ship` or `brief`, in part (15 of 16 beside one of them) | 16 | 0 |
| `phase rebase`, `note` "approved at", "committed as" | nothing: they hold a fact only the Driver has at that time | 20 | 0 |

This makes the cards shorter and drops up to 8 commands per CR, but **no model call**. It is worth
doing only inside another change (proposal 6).

## 4. Calls that could disappear

"Back to back": a call with only chantier commands that follows another one, with no wake and no worker between.

| | run 9 | run 10 | run 11 | run 12 | run 13 | batch-37 |
|---|---|---|---|---|---|---|
| CR Drivers, per CR | 1.4 | 0.8 | 1.4 | 3.6 | 3.4 | 1.7 |
| Stack driver, for the whole run | 0 | 15 | 2 | 22 | 8 | 5 |
| Foreman, for the whole run | 9 | 9 | 6 | 14 | 14 | 23 |
| Drivers' calls that only retry after an error | 3 | 1 | 5 | 6 | 7 | 16 |
| Drivers' usage errors / refusals | 1 / 14 | 0 / 3 | 7 / 3 | 7 / 3 | 5 / 3 | 14 / 41 |
| Drivers' calls with a help page (only help) | 26 (3) | 19 (0) | 34 (1) | 23 (2) | 25 (4) | 110 (9) |

An upper bound of what fusing them all would save: Drivers $0.034 per CR in run 13 and $0.023 in batch-37; the
three steering roles together **$0.09 (4%) and $0.06 (0.6%)**. In more than half of them the model
thought or wrote between the two calls, so not all could merge.

### Sequences that come back

| sequence (one call, then the next) | role | seen, all runs and batch-37 | what it is |
|---|---|---|---|
| `note` + `gate` → `push` | CR Driver | 8 | right: the push waits for the gate's result |
| `handback` → `host` | CR Driver | 7 | the Driver looks up how to end its turn; `handback` could print it |
| `push` → `ship` | stack driver | 6 | could be one shell command |
| `ship` → `ship` | stack driver | 4 | two branches in turn; could be one shell command |
| `brief` (with `phase` or `round`) → `brief` | CR Driver | about 10 | a retry, nearly always of `--offered` |

No sequence is seen more than four times in one run, and none in every run. **There is no fusion worth a new command.**

### Errors that come back

| message | seen | cause |
|---|---|---|
| `brief`: argument `--offered`: expected one argument | 14 (run 11: 2, run 12: 6, run 13: 4, batch-37: 2) | `cr-path.md` names "`--offered`, `--provider`" without their values |
| `inbox --epoch`: the steering session's command | 8 | a Driver runs a steering command |
| `phase`: invalid choice | 6 | the step's name is guessed |
| `help`: no topic `host` (alone or with another) | 12 | `help host` for `host <capability>` |
| `brief`: no model available, or a wrong `--offered` value | 8 | the provider name is guessed |

### Small calls that hold no work

| calls | run 13, per CR | batch-37, per CR |
|---|---|---|
| Driver: `brief` and nothing else, then the worker's start | 4.0 ($0.041) | 2.8 ($0.040) |
| Driver: only a tool lookup or `orchestrator_capabilities` | 0 | 1.7 ($0.018) |
| Foreman: only `t3_background_wait` | 0.2 ($0.003) | 3.1 ($0.061) |
| Foreman: only text | 2.0 ($0.032) | 7.8 ($0.145) |

## 5. Proposals

Ranked by dollars per CR in batch-37. The savings overlap in part: do not add them up blindly. Together they are
near $2 of $8.82.

| # | proposal | $ per CR, batch-37 | $ per CR, run 13 | evidence | size | in the running batch |
|---|---|---|---|---|---|---|
| 1 | Workers wait in slices under 4.5 minutes | **−0.73** | 0 | simulated on 70 real waits | one card line, one trial | yes |
| 2 | Spec-writer and critics as native subagents on T3 Code | **−0.49** | 0 | simulated; natural averages mixed | three host rows | yes |
| 3 | The owner's machine settings | **−0.36** | −0.36 | computed; never tried on T3 Code | no code | yes, by the owner |
| 4 | Shorter `AGENTS.md` and memory index (chantier's own project) | **−0.28** | 0 | computed | text only | yes |
| 5 | Foreman and stack driver compact earlier | **−0.18** | 0 | simulated | one setting | after a trial |
| 6 | A worker's start in one command, with no guess | **−0.05 to −0.07** | about −0.05 | counted | small CLI and card change | yes |

None rewrites a Driver's path.

### 1. Workers wait in slices under 4.5 minutes

- **Change.** The first line of `topics/worker-shell.md`: a command that may last more than 4 minutes writes to a log in `work/gates/`, and the worker waits for it in calls of 4 minutes at most. Everything else stays in the foreground.
- **Saves.** Coder $0.49, Verifier $0.20, Inspector $0.04 per CR: 70 waits in 14 of 16 CRs. It adds about 7 small calls per CR (in the figure). 19 of those waits were cut by the 10-minute limit anyway.
- **Keep.** The worker never ends its turn while the command runs; the `Gate:` line still holds the command and its real exit code.
- **Could break.** A command started twice; a worker that polls too often; an exit code lost between two shells.
- **Shown by.** No eval figure, since the eval has no such wait. On a real batch: the calls after the cache expired, in `chantier cost`.
- **Tested instead.** A 1-hour cache for the workers (`cacheTtl` in the agent file): $0.24 less for the Coder, but $0.25 more for the Verifier and $0.16 more for the Inspector. Worse than slices.

### 2. Spec-writer and critics as native subagents on T3 Code

- **Change.** The T3 Code rows `start-spec-writer`, `start-spec-critic` and `start-retro-critic`: a native foreground `Agent` with the role's agent file, as for the workers, in place of `delegate_task`.
- **Saves.** The first call goes from 51,700 to 21,500 tokens; $1.27 → $0.86 per specification with the same calls (simulated).
- **Evidence for and against.** It works: 96 spec-writers, 38 spec critics and 15 retro critics already ran this way on T3 Code. The critics were cheaper natively (spec critic $1.88 against $3.04, retro critic $1.22 against $2.05). The spec-writers were **not** ($1.65 against $1.57), as the native ones made twice as many calls, on other specifications and older cards. So the $0.49 is to be proved.
- **Keep.** `brief`'s prompt, model and effort, unchanged.
- **Could break.** The session that starts it is busy about 3 minutes (6 at most), and there is no thread to open. The native start must name the same model.
- **Shown by.** No eval figure (the eval starts no spec-writer); the grill line of `chantier cost`.

### 3. The owner's machine settings

- **Change.** In the owner's Claude Code settings: no claude.ai skills, no bundled skills, no claude.ai connectors, no PowerShell tool, and `permissions.deny` for Workflow, ReportFindings, ListAgents and ScheduleWakeup. The host's public documentation names each one. chantier can only advise it.
- **Saves.** See the table of question 2: $0.128 for PowerShell, the largest; the others $0.05 to $0.06 each in batch-37. In the eval the connectors are the largest ($0.215).
- **Keep.** `/loop`, a bundled skill, serves the Claude Code host's heartbeat: keep the bundled skills if that host is used.
- **Could break.** PowerShell ran in 76 of the workers' and Drivers' shell calls of batch-37 (Drivers 38, Verifiers 21, Coders 17); those would go to Bash. The settings touch all the owner's sessions, not chantier's alone. Whether a T3 Code thread obeys each one is not measured: try them one at a time.
- **Shown by.** The first-call figures of the scorecard, `driver-first-call` first: about 25,700 in the eval.

### 4. Shorter always-loaded text in chantier's own project

- **Change.** Two bullets of `AGENTS.md`, "The plugin must work with no setup" and "The CLI is one Python package", are 56% of the file. Move their detail to `CONSTITUTION.md`, already read by section, and keep two lines. Halve the memory index.
- **Saves.** $0.21 and $0.07 per CR: every agent of every role re-reads this text at each call.
- **Keep.** The rules themselves, at the same rank, and the line that says when to read their section.
- **Could break.** An agent that changes what the CLI writes and does not open the section. The Inspector's rules check is the net.
- **Shown by.** Not by the eval (its sandbox has its own short `AGENTS.md`): the workers' first call in the next batch, 21,000 → about 16,500.

### 5. Foreman and stack driver compact earlier

- **Change.** Their context is compacted at about 167,000 tokens, not 267,000 (an auto-compact window near 200,000, not 300,000). On T3 Code this is the owner's setting and applies to all sessions; whether it can be set for one thread is not measured.
- **Saves.** Foreman $0.67 → $0.54, stack driver $0.43 → $0.38. Going lower gains almost nothing more.
- **Keep.** "After a compaction, run the brief again."
- **Could break.** More compactions (Foreman 2 → 4, stack driver 1 → 2 in batch-37), so more chances to forget a state that is only in the chat.
- **Shown by.** Not by the eval (its Foreman peaks at 145,000).

### 6. A worker's start in one command, with no guess

- **Change.** (a) The `workers:` line prints the exact `--provider` and `--offered <provider>/<model>` to use, and `cr-path.md` shows both with their values. (b) `brief <role>` and `round` record the phase, so the card drops those lines. (c) `handback` prints how to end the turn.
- **Saves.** About 1 to 1.4 retry calls and up to 1.7 lookup calls per CR, and 4 to 5 `phase` commands; the 14 `--offered` errors go away.
- **Keep.** A Driver may still run `phase` by hand (a restart, a rebase). `brief` run again for the same role must not record the step twice. `carry` keeps the SHAs of `phase rebase`.
- **Could break.** A `brief` printed only to be read would move the Step column.
- **Shown by.** `usage-errors`, `driver-calls`, and `driver-commands` (41 → about 35 per Driver, still above 25).

### Looked at and not proposed

| idea | why not |
|---|---|
| A command that fuses `note` and `phase` | 0 calls saved |
| A native CR Driver on T3 Code | up to $1.39 more per CR at today's waits; against T3 Code's own rule |
| A 1-hour cache for all workers | costs more than it saves |
| Workers without the project's `AGENTS.md` (`omitClaudeMd`) | $0.28 per CR, but the workers would not see the project's rules |
| Shorter descriptions of chantier's agents and skills | $0.05 per CR at the very most, if they vanished |

### The eval's targets

- `driver-commands < 25` pushes toward fewer commands, which already share their calls: it would not lower the cost. "Back-to-back chantier-only calls per CR", or `driver-calls` alone, says more.
- The closing eval cannot show proposals 1, 2, 4 and 5. Only a real batch's `chantier cost` can. That is worth knowing before reading an eval as "what a CR costs".

## Method and limits

**What was parsed.** Claude Code transcripts, read with the eval kit's own reader (`read_agent`, `shell_call`) and
chantier's prices. One model call is one assistant message id. Agents read:

| role | run 13 | batch-37 |
|---|---|---|
| CR Driver / stack driver / Foreman | 5 / 1 / 1 | 21 / 1 / 2 |
| Coder / Inspector / Verifier | 5 / 10 / 15 | 28 / 37 / 55 |
| Conflict resolver / investigator | 4 / 2 | 10 / 1 |
| Spec-writer / retro critic | 0 / 1 | 19 / 0 |

Runs 9 to 12 were read the same way, for questions 3 and 4 and the cache rewrites. For question 2, 12,685 recorded
first requests were read, 3,393 of them usable for the fit. For native against thread Drivers, about 1,000 older
Driver sessions.

**How it was checked.**

- The 41 role rows of the saved scorecards of runs 9 to 13 (agents, calls, chantier commands, cache-read tokens, dollars) come out **the same, 41 of 41**.
- T3 Code copies a session's transcript at each wake (64 copies for one Foreman): calls are counted once, by message id.
- The kit's reader misses commands run through `eval`, `timeout` or a loop. They are added here: 1,002 for batch-37's Drivers, against 950 by the kit. The check above uses the kit's own count.
- No shell call that names the CLI is left without a command found.

**Limits.**

- Batch-37 was still running: its last CRs are not complete, and its per-CR figures will rise.
- One eval run has 5 small CRs; differences between runs of a few calls are noise.
- A simulated figure assumes the agent makes the same calls after the change. Only a trial can say so.
- The native and thread Drivers did other CRs with other cards: that comparison is only a hint.
- Privacy: this report and the scripts' output hold counts, command names and message templates only.

The scripts and what each printed are in `scripts/` and `scripts/out/` (`scripts/README.txt` says which is which).
