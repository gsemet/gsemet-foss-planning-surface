# What makes a chantier batch cost what it costs, and what to change

Cost study of the `real-foreman` eval campaign (the same 5 frozen CRs on a sandbox repository),
runs 2, 4, 6, 7 and 8, read from the agents' transcripts with my own scripts (in this folder).
Prices are chantier's own table (Sonnet: $2 input, $2.5 five-minute cache write, $4 one-hour cache
write, $0.10 cache read, $10 output, per million tokens; Opus is double). All figures leave out
the operator's session. Dated 2026-12-03.

## 1. The answer

**The rework did not lower the cost of a batch. On the same five CRs a batch cost about $10 before
it (runs 2 and 4) and $14.45, $26.31 and $30.04 after it (runs 7, 6 and 8).** Three things explain
almost all of the rise, and each has a change that answers it:

1. **The host change costs about $3 per batch by pure mechanics** (proved): on T3 Code each Driver
   is a full thread that starts with 52,000 tokens of host text against 21,000 as a subagent on
   Claude Desktop, its cache writes are billed at the one-hour price, and some workers are started
   as full threads too.
2. **Agents make more model calls and write more** (proved as a fact, cause only suspected): 528
   calls and 247,000 output tokens in run 4; 791 and 389,000 in run 7; 1,064 and 915,000 in run 8.
   Every Sonnet agent ran at effort `high` on T3 Code and `medium` on Claude Desktop. This is the
   largest lever and the least certain one. It needs one controlled run.
3. **The on-demand help and the extra CLI commands gave back what the smaller cards saved**
   (proved): cards read fell from 1.34 M characters to 0.39–0.55 M, but run 8 printed 858,000
   characters of help in 297 help requests, and chantier commands per batch went from 297 to 859.
   Each command is a model call that re-reads the whole context.

Run 8 also took an expensive path (a stack merged in three steps, one CR at $8.33 against about
$3.14 for the four others). That is about half of its distance from run 7 and is not a constant
cost.

Verdict on the three intended mechanisms:

| Mechanism | Verdict | Evidence |
| --- | --- | --- |
| Smaller role cards | **Delivered, then lost.** | Card and brief text read: −60 to −70 %. Dollars for instruction text (cards, briefs, help): $2.49 (run 4), $1.78 (run 7), $3.71 (run 8). The saving is real when help stays small (run 7) and reversed when it does not (run 8). |
| Cleverer use of the CLI | **Failed as built.** | chantier commands per batch 297 → 457 → 859; shell calls 384 → 666 → 1,140; model calls per Driver 35 → 54 → 61; CLI usage errors 8 → 39 → 68. No measurement shows a saving that these commands bought. Part of the rise may be the host (see section 5). |
| Fewer wakes, no polling | **Cannot tell from the eval; mixed in production.** | An eval batch lasts 26 to 50 minutes and its Foreman was never woken by a timer, before or after. Polling was already negligible. In production the first batch with the Foreman's watcher halved the wakes per CR (about 8.7 → 3.9), but the cost per wake doubled ($0.12 → $0.26), so the steering cost per CR did not move ($1.02 against $0.86 to $1.66). |

## 2. The runs compared

| | Run 2 | Run 4 | Run 7 | Run 6 | Run 8 |
| --- | --- | --- | --- | --- | --- |
| Date | 2026-11-15 | 2026-11-22 | 2026-12-03 | 2026-12-02 | 2026-12-03 |
| Host | Claude Desktop | Claude Desktop | T3 Code | T3 Code | T3 Code |
| chantier commit | fa97e70 (0.9.0) | be1794e (0.14.0) | 36f7d4b, CLI build stale | 882959a, CLI build stale | 58942c0 |
| Cost | $10.28 | $9.94 | $14.45 | $26.31 | $30.04 |
| Model calls | 501 | 528 | 791 | 1,272 | 1,064 |
| Cache read, tokens | — | 32.0 M | 51.5 M | — | 92.5 M |
| Output tokens (of which thinking) | — | 247 k (27 k) | 389 k (62 k) | — (123 k) | 915 k (318 k) |
| Dollars: 5-min writes / 1-h writes / reads / output | 4.00 / 0.66 / 3.09 / 2.54 | 3.43 / 0.77 / 3.22 / 2.51 | 2.27 / 3.13 / 5.15 / 3.89 | 2.04 / 6.94 / 10.91 / 6.42 | 4.67 / 6.97 / 9.25 / 9.15 |
| Effort of the Sonnet agents | medium | medium | high | high | high |
| Cards and briefs read, characters | 1.84 M | 1.34 M | 0.39 M | 0.45 M | 0.55 M |
| Help printed, characters (topic requests) | — | 17 k (0) | 287 k (92) | 349 k (128) | 858 k (243) |
| chantier commands / all shell calls | — | 297 / 384 | 457 / 666 | 839 / — | 859 / 1,140 |
| CLI usage errors / chantier refusals | — | 8 / 5 | 39 / 3 | — | 68 / 15 |
| Merge of the stack | one step | one step | one step | four steps (forge incident) | three steps |
| Foreman: calls, cost | — | 55, $2.20 | 89, $1.76 | 223, $5.71 | 113, $3.84 |
| Workers started as full threads | 0 | 0 | 0 (retro critic only) | 13, $4.85 | 4, $2.05 |

"—" means I did not compute that cell. My totals match the costs the runs printed (run 4: $9.94
against $9.88 printed, 528 calls against 526). Run 7 never priced itself; $14.45 is this study's
figure. Runs 6 and 7 executed an older cached build of the CLI with the current cards, so they
measure "new cards, old CLI".

Cost per agent, same CRs:

| Role | Run 4 | Run 7 | Run 8 |
| --- | --- | --- | --- |
| CR Driver (5 per run) | $0.61, 35 calls, 68 k tokens read per call | $1.13, 54 calls, 98 k | $1.74, 61 calls, 126 k |
| Verifier (native subagent) | $0.11, 7 calls | $0.20, 13 calls | $0.49, 17 calls |
| Inspector | $0.07 | $0.07 | $0.17 |
| Coder | $0.15 | $0.15 | $0.18 |
| Stack driver, whole | $1.14 | $1.62 | $3.40 |
| Foreman, whole | $2.20 | $1.76 | $3.84 |

## 3. Where the money goes

By role, share of the run's cost:

| Role | Run 4 | Run 7 | Run 8 |
| --- | --- | --- | --- |
| CR Drivers | 31 % | 39 % | 29 % |
| Verifiers | 15 % | 21 % | 29 % |
| Foreman | 22 % | 12 % | 13 % |
| Stack driver | 11 % | 11 % | 11 % |
| Inspectors | 7 % | 4 % | 8 % |
| Coders | 8 % | 5 % | 4 % |
| Conflict resolvers, investigators, retro critic | 5 % | 7 % | 6 % |

The agents that write the code are 4 to 8 % of the bill. Coordination (Drivers, stack driver,
Foreman) is 53 to 64 %, checking (verifiers, inspectors) 22 to 37 %.

By what the tokens are (each call pays a read for the context it already holds, a write for what
is new, and its output; new tokens are split by the size of each kind of content):

| What is paid for | Run 4 | Run 7 | Run 8 | Run 8 share |
| --- | --- | --- | --- | --- |
| Text and tool calls the model writes | $2.22 | $3.28 | $5.97 | 20 % |
| Host prefix (system text, tool definitions, skill and agent lists), written and re-read | $1.77 | $3.70 | $4.86 | 16 % |
| The model's own earlier output, re-read at later calls | $0.93 | $1.72 | $4.25 | 14 % |
| Output of the project's shell commands (git, tests, forge) | $0.63 | $1.21 | $3.45 | 11 % |
| Thinking | $0.29 | $0.62 | $3.18 | 11 % |
| Help text | $0.04 | $0.75 | $2.17 | 7 % |
| Cards and briefs | $2.45 | $1.03 | $1.54 | 5 % |
| File reads | $0.19 | $0.33 | $1.48 | 5 % |
| Agents' reports and messages | $0.85 | $1.14 | $1.41 | 5 % |
| chantier CLI output (other than help) | $0.22 | $0.30 | $0.72 | 2 % |
| Shell output not classified | $0.22 | $0.21 | $0.66 | 2 % |

Two readings of this table matter. First, the text chantier prints is not the cost of a chantier
command: its output is 2 % of the bill, but each command is a model call, and a call in a Driver
costs $0.02 to $0.03 because it re-reads 100,000 tokens or more. Second, the largest lines are
what the model writes and then re-reads (45 % of run 8), which is driven by the number of calls,
the effort setting and the length of each agent's life.

## 4. Causes

### Proved by measurement

- **A T3 Code thread starts 2.5 times heavier than a Desktop subagent.** First call of a Driver:
  about 21,000 tokens on Claude Desktop (13 tools), about 51,700 on T3 Code (20 tools, 92,000
  characters of tool definitions of which one tool alone is 37,500, a list of 37 skills, the list
  of agent types, the host's orchestration text). A worker started as a native subagent starts at
  about 12,000 tokens on both hosts. The Drivers' prefix cost went from $0.49 (run 4) to $1.69 and
  $1.85; the stack driver's from $0.12 to $0.52 and $0.90.
- **Threads write their cache at the one-hour price.** Native subagents use five-minute writes.
  The extra price paid for one-hour writes was $1.17 in run 7 and $2.61 in run 8. The host
  reference card says the default is five minutes; for threads this is wrong.
- **Workers started as full threads cost about twice a native one** (run 8: verifier $0.68 against
  $0.49, inspector $0.33 against $0.17, coder $0.37 against $0.18). Run 6 had 13 of them.
- **Effort is `high` on T3 Code for every Sonnet agent, native subagents included, and `medium` on
  Claude Desktop.** The agent files set no effort; the host's default applies. Other request
  parameters are identical in runs 7 and 8.
- **Help replaced cards and then outgrew them.** Cards plus help read: 1.36 M characters in run 4,
  0.68 M in run 7, 1.41 M in run 8. Five topics are 42 % of run 8's requests and are asked by
  almost every agent of a role (`session-shell` 31, `inspector-audit` 26, `verifier-description`
  22, `pr-extras` 13, `verifier-review-box` 11). Help is 26 % of all shell output in run 8.
- **The CLI is used by trial and error.** 54 `--help` calls in run 8; 68 usage errors, most of
  them a help request carrying the batch option that every other command takes; `next` and `inbox`
  called without a required option. Each error is a paid call and a paid retry.
- **A Driver spends about half its calls on bookkeeping.** Per Driver in run 8: 7.6 `note`, 6.8
  `phase`, 5 `help`, 5 `brief`, 4.4 `lease`, out of 61 model calls.
- **Each single-round CR gets about three verifier passes and two inspector passes** in every run
  (first pass at the pushed head, a pass on the PR's description, a pass after the restack). The
  description passes alone cost $0.52, $0.81 and $2.62; the passes after a restack $0.38, $0.68
  and $1.89 (classified by the pass's stated purpose, so approximate).
- **Run 8's path was expensive.** The stack merged in three steps. One CR took two rounds, six
  verifiers, five inspectors, three conflict resolvers and three refused `ship` calls: $8.33. The
  stack driver cost $3.40 against $1.62. The Foreman's context reached 264,000 tokens and was
  compacted once ($0.61 for what followed); four operator messages cost it $0.92.
- **Polling is not a cost** in runs 4, 7 and 8 (under one sleep per Driver, 21 to 31 CI reads per
  batch). Run 6, with a forge incident, had 89 CI reads and 21 pauses long enough to lose a
  five-minute cache.

### Suspected, not proved

- **Effort `high` explains much of the extra output and the extra calls.** Output per batch is 1.6
  times run 4's in run 7 and 3.7 times in run 8; thinking 2.3 and 12 times. But the host and the
  chantier version changed together, and runs 7 and 8 are both at `high` and differ by 2.4 times
  in output.
- **The current CLI sends agents to help more often than the old one.** Runs 7 and 8 have almost
  the same cards (40 changed lines) and the same host; the one with the current CLI asked for 243
  topics, the one with the old CLI 92. The current CLI names a topic in more refusals and `next:`
  lines, and it refused 15 times against 3.
- **Rarer wakes cost more each because the cache has expired.** A Foreman context of 150,000
  tokens costs $0.015 to re-read while cached and $0.60 to write again after an hour of silence.
  This would explain why production's cost per wake doubled when wakes halved. Not measured.

### Cannot be determined from these runs

- **Host against version.** There is one run per configuration, no Desktop run on a current
  commit and no T3 Code run on an old one. What can be said: of the $4.50 between run 4 and run 7,
  about $2.80 is host mechanics (prefix +$1.93, one-hour premium +$0.88), instruction text saved
  $0.71, and the rest (about $2.40) is more calls and more output, of unknown origin.
- **Run-to-run variance.** Runs 7 and 8 differ by 2.1 times on the same host. About half is the
  merge path; the four CRs that went cleanly in run 8 still cost 60 % more than run 7's ($3.14
  against $1.96). One run each cannot say whether that is the CLI build or chance.
- **The watcher's effect on steering cost.** Production batches are not controlled (36, 38, 52
  and 12 CRs of different kinds), and the one batch run on T3 Code has no cost receipt.
- **T3 Code's own model calls** (thread titles and the like) leave no transcript and are not in
  any figure here.

## 5. What to change, ranked

Savings are given on a batch like run 7 ($14.45, a clean run) and like run 8 ($30.04). They are
not additive: fewer calls also shrink what the other changes act on.

| # | Change | Cost it targets (measured) | Estimated saving and basis | Where it lives | Quality risk | How to check |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Run the Sonnet agents at effort `medium`**: set it in each agent file for native subagents, and ask for it when a thread is started. | Output, thinking and their re-reading: 39 % of run 7, 45 % of run 8. | 15 to 25 % ($2 to $4; $5 to $7). Basis: runs at `medium` wrote 247 k output tokens for the same work; confounded, so low confidence until run A below. | chantier for native subagents (agent files, both hosts); the thread setting depends on what T3 Code accepts at a thread's start. | Verifiers may check less deeply. Run 4's audit result at `medium` is the reference. | Run A: output tokens and calls per agent, audit result unchanged. |
| 2 | **Start Drivers with a small prefix**: as native subagents of the Foreman where the host allows nested subagents, or as threads with a reduced tool and skill set. | Host prefix of Drivers and stack driver: $2.21 (run 7), $2.75 (run 8); 9 to 15 % with the one-hour premium. | 6 to 10 % ($1.3 to $1.6 on the prefix, plus part of the premium). Basis: 21 k against 52 k tokens at start, multiplied by 54 to 61 calls. | Mostly T3 Code (what a delegated thread loads); chantier's host card chooses the means. | Low. A Driver uses 5 or 6 of the 20 tools. | First-call tokens of a Driver under 25 k. |
| 3 | **Never start a worker as a full thread.** | Worker threads: $2.05 in run 8, $4.85 in run 6. | 2 to 10 % ($0.7 to $2.5). Basis: a thread costs about twice a native worker. Zero in a run like run 7. | chantier (host card and Driver card). I did not establish why Drivers chose threads in these cases. | None known. | Count of worker threads per batch is 0. |
| 4 | **Stop paying for help by round trips**: put each role's always-asked topics in its brief, accept the batch option on `help`, accept several topics in one call, and cap a topic's length. | Help text $0.75 / $2.17, plus about 120 / 260 calls that only fetch help or fail on usage. | 4 to 8 % ($0.6 to $1; $1.5 to $2.5). Basis: 42 % of requests are five topics; 39 / 68 usage errors. | chantier. | Low; the text is the same, it arrives once. A longer brief costs every agent, so only the topics nearly all of a role ask for. | Help requests per batch under 60; usage errors under 10. |
| 5 | **Cut the Driver's bookkeeping calls**: record the phase and renew the lease inside the commands that already run, let one command carry a note. | About 19 of a Driver's 61 calls (`note`, `phase`, `lease`), at $0.02 to $0.03 each. | 3 to 6 % ($0.5 to $0.8; $1 to $1.8). Basis: 10 to 15 calls fewer per Driver; less if the calls were already sent in parallel. | chantier. | The record loses detail if notes are dropped rather than folded in. | chantier commands per Driver under 25; model calls per Driver near 40. |
| 6 | **Fewer fresh verifier and inspector passes**: check the PR's description in the first pass or by continuing the same verifier, and after a restack verify only what the restack changed. | Description passes 5 to 9 % of a run; passes after a restack 4 to 6 %. | 4 to 8 %. Basis: 6 to 7 description passes and 3 restack passes per batch, each a fresh agent that re-reads the spec and the diff. | chantier (cards). | Real: this removes an independent check. Keep a full pass when the restack changed the CR's own files. | Verifier passes per single-round CR from 3 to 2; audit result unchanged. |
| 7 | **Make the partial-merge path cheap**: find why `ship` was refused three times on one CR, and what a merge in several steps forces the other CRs to redo. | Run 8 only: about $5 on one CR and $2 on the stack driver (23 % of that run). | 0 in a clean run, up to 20 % when it happens. | chantier (CLI refusals and stack cards). | None. | Cost of the worst CR within 1.5 times the median. |
| 8 | **Keep the Foreman's context small**: nothing long printed into it, compaction well before 260 k tokens. | Foreman at 158 k tokens re-read per call in run 8 ($3.84, 13 %). | 2 to 4 % in an eval; more in production, where steering is $12 to $60 per batch. | chantier. | A Foreman that forgets the batch's state; the record is on disk, so low. | Tokens read per Foreman call under 110 k (run 7's level). |
| 9 | **Correct the host card's cache line** (threads write at one hour) and do not move Drivers to five-minute writes without a test. | One-hour premium $1.17 / $2.61. | +4 % in a clean run, −18 % in a run with waits (run 6: 21 pauses over five minutes). | chantier (the card); the setting depends on T3 Code. | None for the card. | — |

Taken together, changes 1 to 5 should bring a clean T3 Code batch from about $14.5 to about $9 to
$10, the Desktop level, and remove most of what made run 8 cost $30 apart from its merge path.
That is an estimate from one run per configuration.

## 6. Runs and analyses still needed

| Name | What | Answers | Likely cost |
| --- | --- | --- | --- |
| Run A | T3 Code, current commit, all Sonnet agents at effort `medium`, nothing else changed | The effort setting's share (change 1); also a second sample for variance | $12 to $25 |
| Run B | Claude Desktop, current commit | Host against version: compared with run 4 it gives the rework's effect alone, with run 8 the host's | $10 to $20 |
| Run C | Run 8 repeated unchanged | Variance on T3 Code; only if A and B leave the question open | $15 to $30 |
| Analysis D | The Foreman's transcript of the first production batch with the watcher: pauses between calls and cache writes per wake | Whether rarer wakes cost more each because the cache expired | $0, about an hour of reading |

Run B first if only one is affordable: it is the only one that says whether the rework itself
saved anything.

## 7. Method and limits

- Source: every transcript of each run's workspace, top-level sessions and subagents; one usage
  record per model response; priced with chantier's table. Scripts: `scan.py` (per agent),
  `agg.py` and `q2.py` (per role), `q1.py` (starting context), `cmds.py` and `help.py` (shell
  calls, help topics, CLI commands), `attrib.py` and `q5.py` (dollars by kind of content, cache
  pauses), `wakes.py` (Foreman wakes by cause), `bycr.py` (per CR), `params.py` and `effort.py`
  (request settings).
- The split by kind of content is a model: new tokens of a call are shared by character count,
  and 1 to 2 % of each run stays unclassified.
- Pass purposes (first, description, after restack) are read from each agent's stated purpose.
- Production figures come from the batches' own cost receipts, not from my scripts.
- Nothing was written outside this folder, no chantier command that records was run, no run was
  started.
