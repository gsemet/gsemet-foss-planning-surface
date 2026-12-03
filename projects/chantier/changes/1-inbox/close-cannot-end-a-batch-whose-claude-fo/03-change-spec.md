# close takes --stopped for a transcript that cannot be read

## Goal

`close` keeps refusing while something runs, and keeps refusing a cost it cannot price. A transcript that cannot be read must no longer leave the batch with no way to close: after the refusal, on the user's explicit yes, the batch can be closed, and the refusal names the command to run.

The owner (2026-12-03): « Ok pour close qui refuse de clore sans cout, mais il faut un force pour clore quand même ».

No new flag: `--stopped NAME` (the user's word that the agent is stopped) and `--unpriced` (the cost is unknown) carry every case found.

## Study: what refuses `close` over a transcript that cannot be read

Read from the code at `4e5c55ff`; none of it was run for this specification. Paths are under `skills/chantier/scripts/cli/src/chantier/`.

"Cannot be read" is: the file is gone, its last line is not complete JSON, it holds no user or assistant record, or it cannot be opened or decoded (`costs/sessions.py:261-284`).

| Host | Case | Refusal | Way out today |
| --- | --- | --- | --- |
| Claude Code | The current Foreman's main transcript (Foreman-steered batch) | end check: `costs/endings.py:54-55`, `rails_idle.py:166`; `--stopped` refused at `rails_idle.py:139-147`; the check runs before pricing (`commands/closing.py:366` then `371`; `161` on a batch not paused) | **none** that a refusal or a card names; the `agents set` command it prints reads `agents set <owner>`, which does not exist for the Foreman |
| Claude Code | A held agent (CR or QA Driver) with no transcript file | `costs/endings.py:18-27`, same check | `agents set <cr or O-k> - --epoch <n>`, named in the cause |
| Claude Code | A held agent whose file is there and cannot be read | same check | `agents set <cr or O-k> - --epoch <n>`, named only after `--stopped` is refused |
| Claude Code | Pricing: a steering transcript (current or replaced Foreman, direct batch's Chief of Staff) or one of its subagents' | `commands/close_archive.py:135-147` (`Unpriceable`) | `--unpriced` |
| Copilot | The end check reads no transcript (`rails_idle.py:53-55`: leases and heartbeat) | none | not needed |
| Copilot | Pricing: `copilot-session-usage` fails on a session | `close_archive.py:135-147` | `--unpriced` |
| Copilot | A session's `events.jsonl` that is there but cannot be opened or decoded, once the helper has succeeded (`costs/copilot.py:38-44`) | a Python error, not a refusal: `--unpriced` does not catch it | **none** |
| T3 Code | The end check reads no transcript | none | not needed |
| T3 Code | Pricing: a steering thread or a Driver's thread whose transcript cannot be read | floor, or `T3Unknown` / `Unpriceable` | nothing refused, or `--unpriced` |

Also seen, not a transcript: a subagent's `.meta.json` that cannot be read stops `close` with a Python error on Claude Code and T3 Code, and `--unpriced` does not pass it (`costs/transcript_errors.py:30-34`). See question 3.

A direct batch's Chief of Staff main transcript is never judged by the end check (`costs/endings.py:53`). A replaced Foreman's never blocks.

Also seen in the code, not run: claiming the next Foreman number moves the gone transcript among the replaced Foremans. No refusal or card offers it for this, and this change does not offer it either.

## Answers (all kept)

- Q1: scope is every refusal of `close` that comes only from a transcript that cannot be read, the current Foreman's first; study above.
- Q2: a forced close never passes over an agent chantier sees running. It passes only what cannot be read, on the user's explicit yes, given after the refusal.
- Q3: `--stopped`, with `--unpriced` where the cost is unknown too; no new flag. The refusal names the command to run.
- Q4: what this change lets be closed keeps no transcript path, home folder or user name in the record or the published Markdown. CR-565's other named gaps stay out of scope.
- Q5: `--yes` alone never passes the check; no agent runs the forcing flag unasked.
- Q6: tests, see Evidence.

## What changes

### 1. The end check (`rails_idle.py`, `costs/endings.py`; Claude Code)

`--stopped NAME` also takes a held transcript that cannot be read: the current Foreman's (its session id) and a held agent's (a CR's or a QA order's), gone or not.

- A held agent with no file is matched by both spellings, `<id>` and `agent-<id>`.
- A name covers every transcript file of that agent that has not ended, so no second file of the same agent is left blocking with no name to give. "It ended" is refused only when all of them ended.
- Still refused, as today: an ended agent, a name the batch does not hold (a replaced Foreman, another subagent), an unknown name, the recorded stack agent.
- Still refused, whatever the flags: a CR not merged or cancelled, an open order, a recorded stack agent, a batch not paused, a CR still held in `1-pending` or `2-actives`.
- **What chantier sees running** (see questions 1 and 2):
  - a held transcript that reads as running is never passed by naming another agent, by `--unpriced` or by `--yes`. Only `--stopped` with that agent's own name passes it, as today (an app restart or the user's stop);
  - an agent with any transcript file that reads as running is judged as running, not as unreadable;
  - a held agent whose transcript cannot be read **while its unit holds a live lease** is refused with `--stopped` too. The refusal names the lease and when it expires. A hand-back ends the lease. `agents set <unit> - --epoch <n>` stays as it is.
- `--yes` alone passes nothing.
- `agents set <unit> - --epoch <n>` stays a valid way for a held agent.

### 2. Messages (`rails_idle.py`, `commands/closing.py`, `commands/close_archive.py`)

- When a held transcript cannot be read and is not declared, the refusal keeps today's causes and `Nothing was deleted.`, and adds the command with the real names: it passes only on the user's word that the agent is stopped; `chantier close --stopped <name> ...` shows what goes, then the same with `--yes`; add `--unpriced` if the final cost then cannot be priced. A running agent keeps its own hint.
- No printed command holds a placeholder such as `<owner>`. The missing-file cause no longer points only to `agents set`.
- The "no transcript by that name" refusal lists the names that read as running (as today) and, when there are some, those that cannot be read.
- Every command `close` prints keeps the flags given: the pricing refusal (`UNPRICED_WAY`) and the `ask the user, then ...` line (`_yes_command`) carry each `--stopped <name>`, and `--unpriced`. Today they drop `--stopped`, so following them hits the end check again. With no `--stopped`, their text does not change.
- The preview's `declared stopped on the user's word: ...` line stays. For an unreadable one it says why it cannot be read; the printed session text may name the file.
- `declare/closing.py` (help of `close`, `--stopped`) and the docstrings say that `--stopped` also takes a held transcript that cannot be read.

### 3. What the record keeps (`commands/closing.py`, `history.py`)

When a `close` declares at least one transcript that cannot be read:

- no entry of `stopped_agents` holds a `transcript` path;
- the current Foreman is named `the current Foreman`, not by its session id, as an unpriced close keeps no session id of the batch today;
- an unreadable entry's cause is a fixed public wording (`its transcript cannot be read: ` then: the file is missing, or not found; its last line is not complete JSON; it holds no user or assistant record; it cannot be opened or decoded), never an error's own text;
- the Chief of Staff's read uses its public wording, priced or not (`chief_read(public=True)`), so no path of this kind reaches `batch-NN.json` or `batch-NN.md`.

`batch-NN.md` keeps its line `Declared stopped on the user's word: <agent> (<cause>)`. A `close` that declares only running agents records what it records today. `--unpriced` records what it records today.

### 4. Copilot (`costs/copilot.py`)

An `events.jsonl` that cannot be opened or decoded becomes a pricing error (a `ChantierError` with a public text naming no path or id), so `close` refuses with the usual pricing message and `--unpriced` passes it.

### 5. Cards and docs

- `skills/chantier/references/topics/batch-close-stopped.md`: `--stopped` also takes a held transcript that cannot be read, the current Foreman's included. Only on the user's yes for each named agent, given after the refusal, quoting its name, cause and file. A yes to "close the batch" given before is not that yes. Never unasked. Never for an agent known or thought to run (a Driver of another session of the user's: ask). Replace "never to get past a transcript that cannot be read" and the "never `--stopped`" of a missing transcript.
- `topics/refusals-to-say.md` row D: add the way for a transcript that cannot be read.
- `topics/batch-close.md`: keep its pointer to `help batch-close-stopped` true for this case.
- `docs/planning-folder.md`, `docs/use-cases.md`, `docs/use-cases-foreman.md`, `docs/use-cases-direct.md`: the close paragraphs that this changes.
- `docs/protective-rules.md` C3: its rule and quoted homes follow the new texts (the old refusal quote disappears).

### 6. Scenario

`scenario/run_scenario.py`, the step "a held agent's cut last line cannot be read, and the flag does not pass it" (about line 5759), asserts the old refusal: it now passes with `--stopped` and records no path. The assertions on the refusal texts follow.

## Out of scope

- CR-565's other named gaps: a priced close that keeps the Chief of Staff's error text with a path; the full path `--stopped` records for an agent that reads as running; the wording of `final cost <cause>`; the non-object `.meta.json`; "a Explore"; the `foreman transcript <uuid>` docstrings.
- The end check on Copilot and T3 Code, `--unpriced`'s own rules, pricing floors.
- A gone Driver transcript on Claude Code leaves its calls out of the final cost with no `at least` mark, as it does today after `agents set`. Name it in the PR's Known gaps.
- Any new flag.

## Evidence

In-process tests under `skills/chantier/scripts/cli/tests/`, few and parametrized, on made-up transcripts:

1. **Fails at the base, passes at the head**: a paused Claude Code batch whose current Foreman's transcript is gone. At the base, `close` is refused with every flag and combination. At the head: still refused with no flag, `--yes`, `--unpriced --yes`, the refusal naming `--stopped <session id>`; `close --stopped <id>` then refuses on pricing and names the command with both flags; `close --stopped <id> --unpriced --yes` closes. `batch-NN.json` and `batch-NN.md` hold no temp path, projects folder or session id.
2. The same for the other kinds of unreadable (cut last line, no record) and a held Driver with no file, named by either spelling.
3. **A running agent is still refused**: the Foreman's transcript gone and a held agent that reads as running: `--stopped <foreman>` with and without `--unpriced` and `--yes` is refused naming that agent, and no file changes. A held agent with no file and a live lease: refused with every flag, its own `--stopped` included. A recorded stack agent: refused with every flag.
4. A Copilot `events.jsonl` that cannot be decoded: refused as unpriced, closed with `--unpriced --yes`, no path kept.
5. `just check`, `just eval-dry-run` (a change under the CLI's `src/`), and `just scenario` green at the head (the pipeline's ubuntu job, and the local Windows gate as the batch's rules ask). Card tests read the shipped files at the head.

## Questions for the Chief of Staff

The specification takes the reading given in each; say if it should be otherwise.

1. Today `--stopped` passes a held agent that **reads as running** (an app restart cut it). Q6 says "a running agent is still refused with every flag". Read here as: that existing declaration of the agent's own name stays, and nothing else passes it. The other reading removes it, which leaves an agent cut by a restart with no way out through `close`.
2. Q2, "an agent that chantier sees running": for a transcript that cannot be read, this counts a live lease as seeing it run (new on Claude Code, where leases are shown and are never a cause). Without it, the transcript alone decides.
3. A subagent's `.meta.json` that cannot be read also stops `close` with no way. Left out: it is not a transcript, and CR-565 kept that stop on purpose, with a test. Should it become a pricing error too, so that `--unpriced` passes it?
