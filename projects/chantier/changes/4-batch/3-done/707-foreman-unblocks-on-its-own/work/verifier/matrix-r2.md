# CR-707 matrix probe (M1 to M7), pass r2

Result: the seven cells hold at the committed head (not pushed).
Head: ef1440eac5424f412a95476d3c4028bcab14a4e4
open: none

## How each cell ran

- Judged SHA of every claim below: `ef1440eac5424f412a95476d3c4028bcab14a4e4`; the worktree was clean at it.
- CLI: `uv run --no-sync --project <worktree> chantier <args>` (`chantier` below), the worktree's own source (`chantier.__file__` resolves to `<worktree>/skills/chantier/scripts/cli/src`).
- Each cell: its own new git repository with its planning folder, `<scratch>/m<k>/`, named on every call by `CHANTIER_ROOT=<scratch>/m<k>` and the working folder; `CHANTIER_HOST=<host>`, `CLAUDE_CODE_ENTRYPOINT=claude-desktop`, the home and chantier config folders redirected into `<scratch>`, so no user file is read.
- Real flow, by the CLI: `file`, the specification written, `open`, `foreman set`, `take`, then per round `note`, `round`, and `brief coder` for each round above `max_rounds`.
- One exception (M7): no command or option sets `max_rounds`, so the one field `settings.max_rounds` of the record `open` wrote was set to 2 before `take`.
- `round` prints the CR's facts after its first lines; kept here: the first lines and the `rounds:` line. Each `=== start` block is whole and verbatim; the short prompt after it is not part of it.

## M1

M1: PASS at `ef1440ea`: host claude, shipped escalation list: rounds 4 and 5 on its `escalation:` line (`opus`, claude-opus-5-6); rounds 1 to 3 have no `escalate:` line; round 6 refused, exit 5.

Host `claude`; user configuration: none (shipped defaults).

```text
$ chantier round CR-101 --batch batch-01 --note "round 1" --lease 1   (exit 0)
round 1 of 5 for CR-101
rounds: 1 of 5
$ chantier round CR-101 --batch batch-01 --note "round 2" --lease 1   (exit 0)
round 2 of 5 for CR-101
rounds: 2 of 5
$ chantier round CR-101 --batch batch-01 --note "round 3" --lease 1   (exit 0)
round 3 of 5 for CR-101
rounds: 3 of 5
$ chantier round CR-101 --batch batch-01 --note "round 4" --lease 1   (exit 0)
round 4 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 4 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1   (exit 0)
=== start (not part of the prompt)
agent: chantier:coder
model: sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
escalation: opus (claude-opus-5-6, Claude Opus 5.6)
effort: medium
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "round 5" --lease 1   (exit 0)
round 5 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 5 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1   (exit 0)
=== start (not part of the prompt)
agent: chantier:coder
model: sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
escalation: opus (claude-opus-5-6, Claude Opus 5.6)
effort: medium
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "one too many" --lease 1   (exit 5)
error: CR-101: round limit 5 reached; hand back `blocked rounds:`, only the user grants more (`order rounds`)
```

## M2

M2: PASS at `ef1440ea`: host copilot, shipped escalation list: rounds 4 and 5 on `claude-opus-5.6` (generic agent); round 6 refused.

Host `copilot`; user configuration: none (shipped defaults).

```text
$ chantier round CR-101 --batch batch-01 --note "round 1" --lease 1   (exit 0)
round 1 of 5 for CR-101
rounds: 1 of 5
$ chantier round CR-101 --batch batch-01 --note "round 2" --lease 1   (exit 0)
round 2 of 5 for CR-101
rounds: 2 of 5
$ chantier round CR-101 --batch batch-01 --note "round 3" --lease 1   (exit 0)
round 3 of 5 for CR-101
rounds: 3 of 5
$ chantier round CR-101 --batch batch-01 --note "round 4" --lease 1   (exit 0)
round 4 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 4 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1   (exit 0)
=== start (not part of the prompt)
agent: chantier-coder
model: gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol)
escalation: claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic)
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "round 5" --lease 1   (exit 0)
round 5 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 5 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1   (exit 0)
=== start (not part of the prompt)
agent: chantier-coder
model: gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol)
escalation: claude-opus-5.6 (claude-opus-5.6, Claude Opus 5.6) (generic)
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "one too many" --lease 1   (exit 5)
error: CR-101: round limit 5 reached; hand back `blocked rounds:`, only the user grants more (`order rounds`)
```

## M3

M3: PASS at `ef1440ea`: host t3code, shipped list, models passed by `--offered`: rounds 4 and 5 on `p/claude-opus-5-6`, then the two others as `next=`; round 6 refused.

Host `t3code`; user configuration: none (shipped defaults).

```text
$ chantier round CR-101 --batch batch-01 --note "round 1" --lease 1   (exit 0)
round 1 of 5 for CR-101
rounds: 1 of 5
$ chantier round CR-101 --batch batch-01 --note "round 2" --lease 1   (exit 0)
round 2 of 5 for CR-101
rounds: 2 of 5
$ chantier round CR-101 --batch batch-01 --note "round 3" --lease 1   (exit 0)
round 3 of 5 for CR-101
rounds: 3 of 5
$ chantier round CR-101 --batch batch-01 --note "round 4" --lease 1   (exit 0)
round 4 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 4 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1 --offered p/claude-sonnet-5-6 --offered p/claude-opus-5-6 --offered p/gemini-4-neon --offered p/gpt-6.2-astra   (exit 0)
=== start (not part of the prompt)
agent: coder
model: p/claude-sonnet-5-6 skipped=gemini-4-carbon (not offered), gpt-6.1-sol (not offered)
escalation: p/claude-opus-5-6 next=p/gemini-4-neon, p/gpt-6.2-astra
effort: high
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "round 5" --lease 1   (exit 0)
round 5 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 5 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1 --offered p/claude-sonnet-5-6 --offered p/claude-opus-5-6 --offered p/gemini-4-neon --offered p/gpt-6.2-astra   (exit 0)
=== start (not part of the prompt)
agent: coder
model: p/claude-sonnet-5-6 skipped=gemini-4-carbon (not offered), gpt-6.1-sol (not offered)
escalation: p/claude-opus-5-6 next=p/gemini-4-neon, p/gpt-6.2-astra
effort: high
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "one too many" --lease 1   (exit 5)
error: CR-101: round limit 5 reached; hand back `blocked rounds:`, only the user grants more (`order rounds`)
```

## M4

M4: PASS at `ef1440ea`: a list set in a `chantier.yaml`: the first usable model of that list (`gpt-6.2-astra` when the first entry is not offered, `gemini-4-neon` when it is).

Host `t3code`; user configuration: `escalation: [gemini-4-neon, gpt-6.2-astra]` under hosts.t3code.roles.coder.

```text
$ chantier round CR-101 --batch batch-01 --note "round 1" --lease 1   (exit 0)
round 1 of 5 for CR-101
rounds: 1 of 5
$ chantier round CR-101 --batch batch-01 --note "round 2" --lease 1   (exit 0)
round 2 of 5 for CR-101
rounds: 2 of 5
$ chantier round CR-101 --batch batch-01 --note "round 3" --lease 1   (exit 0)
round 3 of 5 for CR-101
rounds: 3 of 5
$ chantier round CR-101 --batch batch-01 --note "round 4" --lease 1   (exit 0)
round 4 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 4 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1 --offered p/claude-sonnet-5-6 --offered p/gpt-6.2-astra   (exit 0)
=== start (not part of the prompt)
agent: coder
model: p/claude-sonnet-5-6 skipped=gemini-4-carbon (not offered), gpt-6.1-sol (not offered)
escalation: p/gpt-6.2-astra skipped=gemini-4-neon (not offered)
effort: high
step: coder, already recorded
$ chantier brief coder CR-101 --batch batch-01 --lease 1 --offered p/claude-sonnet-5-6 --offered p/gemini-4-neon --offered p/gpt-6.2-astra   (exit 0)
=== start (not part of the prompt)
agent: coder
model: p/claude-sonnet-5-6 skipped=gemini-4-carbon (not offered), gpt-6.1-sol (not offered)
escalation: p/gemini-4-neon next=p/gpt-6.2-astra
effort: high
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "round 5" --lease 1   (exit 0)
round 5 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 5 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1 --offered p/claude-sonnet-5-6 --offered p/gpt-6.2-astra   (exit 0)
=== start (not part of the prompt)
agent: coder
model: p/claude-sonnet-5-6 skipped=gemini-4-carbon (not offered), gpt-6.1-sol (not offered)
escalation: p/gpt-6.2-astra skipped=gemini-4-neon (not offered)
effort: high
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "one too many" --lease 1   (exit 5)
error: CR-101: round limit 5 reached; hand back `blocked rounds:`, only the user grants more (`order rounds`)
```

## M5

M5: PASS at `ef1440ea`: no `escalation:` line: rounds 4 and 5 run on the ordinary model; the note's words are the shipped rule, quoted below.

Host `copilot`; user configuration: `agent: mine` under hosts.copilot.roles.coder (turns the shipped escalation off).

```text
$ chantier round CR-101 --batch batch-01 --note "round 1" --lease 1   (exit 0)
round 1 of 5 for CR-101
rounds: 1 of 5
$ chantier round CR-101 --batch batch-01 --note "round 2" --lease 1   (exit 0)
round 2 of 5 for CR-101
rounds: 2 of 5
$ chantier round CR-101 --batch batch-01 --note "round 3" --lease 1   (exit 0)
round 3 of 5 for CR-101
rounds: 3 of 5
$ chantier round CR-101 --batch batch-01 --note "round 4" --lease 1   (exit 0)
round 4 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 4 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1   (exit 0)
=== start (not part of the prompt)
agent: mine
model: (its file's)
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "round 5" --lease 1   (exit 0)
round 5 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 5 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1   (exit 0)
=== start (not part of the prompt)
agent: mine
model: (its file's)
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "one too many" --lease 1   (exit 5)
error: CR-101: round limit 5 reached; hand back `blocked rounds:`, only the user grants more (`order rounds`)
```

The note's words, the Driver's rule:

`skills/chantier/references/concepts.md:159`:

> - No escalation at all (no `escalation:` line in the start block; `escalate: (none on this host)`): the trigger takes its usual route, the note says `no escalation on this host`; no stop, no look-alike.

Observation (no claim fails on it): in this cell `round` still prints `escalate: this round's Coder starts on the escalation: line of its brief` while the brief has no such line; the rule above is what tells the Driver what to do then.

## M6

M6: PASS at `ef1440ea`: a list with no usable model: the start block says so and names no escalation model; the CR goes `blocked` with the question and `next` offers nothing; that no Coder is started is the shipped rule below, not exercised by an agent.

Host `t3code`; user configuration: none (shipped list, only the ordinary model offered).

```text
$ chantier round CR-101 --batch batch-01 --note "round 1" --lease 1   (exit 0)
round 1 of 5 for CR-101
rounds: 1 of 5
$ chantier round CR-101 --batch batch-01 --note "round 2" --lease 1   (exit 0)
round 2 of 5 for CR-101
rounds: 2 of 5
$ chantier round CR-101 --batch batch-01 --note "round 3" --lease 1   (exit 0)
round 3 of 5 for CR-101
rounds: 3 of 5
$ chantier round CR-101 --batch batch-01 --note "round 4" --lease 1   (exit 0)
round 4 of 5 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 4 of 5
$ chantier brief coder CR-101 --batch batch-01 --lease 1 --offered p/claude-sonnet-5-6   (exit 0)
=== start (not part of the prompt)
agent: coder
model: p/claude-sonnet-5-6 skipped=gemini-4-carbon (not offered), gpt-6.1-sol (not offered)
escalation: none of its models is available: claude-opus-5-6, gemini-4-neon, gpt-6.2-astra
effort: high
step: coder, already recorded
$ chantier handback CR-101 blocked "question: coder escalation: no model can start: claude-opus-5-6, gemini-4-neon, gpt-6.2-astra: not offered" --batch batch-01 --lease 1   (exit 0)
[driver CR-101→foreman] hand-back blocked question: coder escalation: no model can start: claude-opus-5-6, gemini-4-neon, gpt-6.2-astra: not offered
CR-101 blocked; the Foreman asks the Chief of Staff
next: send the hand-back line above to the Foreman; nothing else is due from you
$ chantier status --batch batch-01   (exit 0)
batch: shape parallel; slots 0/4; steering Foreman; rounds 3 + 2 escalated; budget none (spent unknown); long gate owed: none; merges: the user; floor: <worktree>/skills/chantier/references/floor.md (after a compaction, run your brief again)
CR-101 blocked r4/5 - | long gate - | step: waits for the user | blocked: question: coder escalation: no model can start: claude-opus-5-6, gemin | -
$ chantier next --batch batch-01 --epoch 1   (exit 0)
nothing due: wait
```

The existing question and the stop are the Driver's, by the shipped rule (the CLI does not refuse the start; agent behaviour is not exercised by this probe).

`skills/chantier/references/concepts.md:160`:

> - An escalation with no usable model (none offered, or each refused or already tried) stops that unit: no start on the ordinary model or any other. Name each model with why and ask the user: a Driver `handback <cr> blocked question: <role> escalation: no model can start: <model>: <why>; …`; the stack driver `msg steering anomaly` with the same text. The steering session puts the question to the user; other units go on.

## M7

M7: PASS at `ef1440ea`: `max_rounds` 2: rounds 3 and 4 are escalated, round 5 is refused, exit 5.

Host `claude`; user configuration: none; `settings.max_rounds` set to 2 in the batch record (see above).

```text
$ chantier round CR-101 --batch batch-01 --note "round 1" --lease 1   (exit 0)
round 1 of 4 for CR-101
rounds: 1 of 4
$ chantier round CR-101 --batch batch-01 --note "round 2" --lease 1   (exit 0)
round 2 of 4 for CR-101
rounds: 2 of 4
$ chantier round CR-101 --batch batch-01 --note "round 3" --lease 1   (exit 0)
round 3 of 4 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 3 of 4
$ chantier brief coder CR-101 --batch batch-01 --lease 1   (exit 0)
=== start (not part of the prompt)
agent: chantier:coder
model: sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
escalation: opus (claude-opus-5-6, Claude Opus 5.6)
effort: medium
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "round 4" --lease 1   (exit 0)
round 4 of 4 for CR-101
escalate: this round's Coder starts on the escalation: line of its brief
rounds: 4 of 4
$ chantier brief coder CR-101 --batch batch-01 --lease 1   (exit 0)
=== start (not part of the prompt)
agent: chantier:coder
model: sonnet (claude-sonnet-5-6, Claude Sonnet 5.6)
escalation: opus (claude-opus-5-6, Claude Opus 5.6)
effort: medium
step: coder, already recorded
$ chantier round CR-101 --batch batch-01 --note "one too many" --lease 1   (exit 5)
error: CR-101: round limit 4 reached; hand back `blocked rounds:`, only the user grants more (`order rounds`)
```

