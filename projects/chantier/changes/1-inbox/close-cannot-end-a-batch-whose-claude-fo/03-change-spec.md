# close can be forced past an unreadable transcript, on the user's yes

## Goal

`close` keeps refusing while something runs, and keeps refusing a cost it cannot price. A file that cannot be read must no longer leave a batch with no way to close: on the user's explicit yes the batch can be closed.

The owner (2026-12-03): « Ok pour close qui refuse de clore sans cout, mais il faut un force pour clore quand même ».

No new flag. `--stopped NAME` (the user's word that the agent is stopped) passes the end check; `--unpriced` passes the cost that is unknown.

## Study: what stops `close` over a file that cannot be read

Read from the code at `4e5c55ff`; none of it was run for this specification. Paths are under `skills/chantier/scripts/cli/src/chantier/`.

A transcript "cannot be read" when the file is gone, its last line is not complete JSON, it holds no user or assistant record, or it cannot be opened or decoded (`costs/sessions.py:261-284`).

| Host | Case | What stops | Way out today |
| --- | --- | --- | --- |
| Claude Code | The current Foreman's main transcript (Foreman-steered batch) | end check: `costs/endings.py:54-55`, `rails_idle.py:166`; `--stopped` refused at `rails_idle.py:139-147`; the check runs before pricing (`commands/closing.py:366` then `371`; `161` on a batch not paused) | **none** that a refusal or a card names; the `agents set` command printed reads `agents set <owner>`, which does not exist for the Foreman |
| Claude Code | A held agent (CR or QA Driver) with no transcript file | `costs/endings.py:18-27`, same check | `agents set <cr or O-k> - --epoch <n>`, named in the cause |
| Claude Code | A held agent whose file is there and cannot be read | same check | `agents set <cr or O-k> - --epoch <n>`, named only after `--stopped` is refused |
| Claude Code | Pricing: a steering transcript (current or replaced Foreman, direct batch's Chief of Staff) or one of its subagents' | `commands/close_archive.py:135-147` (`Unpriceable`) | `--unpriced` |
| Claude Code, T3 Code | Pricing: a subagent's `.meta.json` that cannot be read, beside a transcript priced in the total | a Python error, not a refusal (`costs/transcript_errors.py:30-34`, from `costs/sessions.py:90`) | **none**: `--unpriced` does not catch it |
| Claude Code, T3 Code | The same file beside a Chief of Staff's transcript that is not in the total (Foreman-steered batch) | the same Python error from `chief_read` (`commands/cost/chief.py:197`), which catches only `ChantierError` | **none**: `--unpriced` is refused, the batch can be priced |
| Copilot | The end check reads no transcript (`rails_idle.py:53-55`: leases and heartbeat) | nothing | not needed |
| Copilot | Pricing: `copilot-session-usage` fails on a session | `close_archive.py:135-147` | `--unpriced` |
| Copilot | A session's `events.jsonl` that is there but cannot be opened or decoded, once the helper has succeeded (`costs/copilot.py:38-44`) | a Python error | **none** |
| T3 Code | The end check reads no transcript | nothing | not needed |
| T3 Code | Pricing: a steering thread or a Driver's thread whose transcript cannot be read | floor, or `T3Unknown` / `Unpriceable` | nothing refused, or `--unpriced` |

A direct batch's Chief of Staff main transcript is never judged by the end check (`costs/endings.py:53`). A replaced Foreman's never blocks. A held Driver's gone transcript is no pricing error: its calls drop out of the total with no mark.

Also seen, not run: claiming the next Foreman number moves the gone transcript among the replaced Foremans. No refusal or card offers it for this, and this change does not offer it either.

## Answers (all kept)

- Q1: scope is every refusal of `close` that comes only from a transcript that cannot be read, the current Foreman's first; study above.
- Q2: a forced close never passes over an agent chantier sees running. It passes only what cannot be read, on the user's explicit yes, given after the refusal.
- Q3: `--stopped`, with `--unpriced` where the cost is unknown too; no new flag. The refusal names the command to run.
- Q4: what this change lets be closed keeps no transcript path, home folder or user name in the record or the published Markdown. CR-565's other named gaps stay out of scope.
- Q5: `--yes` alone never passes the check; no agent runs the forcing flag unasked.
- Q6: a test that fails at the base and passes at the head, and one showing a running agent is still refused; see Evidence.
- Q7: today's `--stopped` naming an agent whose transcript reads as running stays. "A running agent is still refused" (Q6) means refused without `--stopped` naming that agent.
- Q8: for a transcript that cannot be read, a live lease counts as chantier seeing the agent run. The refusal says when the lease expires.
- Q9: an unreadable `.meta.json` beside a subagent's transcript is in scope. Without a flag `close` still stops as it does after CR-565; with `--unpriced`, on the user's yes, it closes.
- Q10: when only the Chief of Staff's own line cannot be read and the batch cost can be priced: with no flag `close` stops with an error; `--unpriced` is accepted, keeps the batch total and records only that line as unknown.
- Q11: while a held agent's lease is live and its transcript cannot be read, the refusal offers only the lease and the way to wait it out; no `agents set` command is printed.
- Q12: for a Driver declared stopped whose transcript is gone, the closed record's total is marked `at least` and names that Driver as not counted, as an unreadable T3 Code thread already does.

## What changes

### 1. The end check (`rails_idle.py`, `costs/endings.py`; Claude Code)

`--stopped NAME` also takes a held transcript that cannot be read: the current Foreman's (its session id) and a held agent's (a CR's or a QA order's), gone or not.

- A held agent with no file is matched by both spellings, `<id>` and `agent-<id>`.
- A name covers every transcript file of that agent that has not ended, so no second file of the same agent is left blocking with no name to give. "It ended" is refused only when all of them ended.
- Still refused, as today: an ended agent, a name the batch does not hold (a replaced Foreman, another subagent), an unknown name, the recorded stack agent.
- Still refused, whatever the flags: a CR not merged or cancelled, an open order, a recorded stack agent, a batch not paused, a CR still held in `1-pending` or `2-actives`.
- **What chantier sees running:**
  - a held transcript that reads as running is never passed by naming another agent, by `--unpriced` or by `--yes`. Only `--stopped` with that agent's own name passes it, as today (Q7);
  - an agent with any transcript file that reads as running is judged as running, not as unreadable;
  - a held agent whose transcript cannot be read **while its unit holds a live lease** is refused, with `--stopped` too (Q8). A lease that is not live (ended, or not confirmed) does not count. The current Foreman holds no lease.
- `--yes` alone passes nothing.
- The command `agents set <unit> - --epoch <n>` itself does not change.

### 2. The refusals (`rails_idle.py`, `commands/closing.py`, `commands/close_archive.py`)

- Held transcript that cannot be read, not declared, no live lease: the refusal keeps today's causes and `Nothing was deleted.`, and adds the way with the real names: only on the user's word that the agent is stopped, `chantier close --stopped <name> ...` shows what goes, then the same with `--yes`; add `--unpriced` if the final cost then cannot be priced. A running agent keeps its own hint.
- With a live lease (Q11): the cause and the `--stopped` refusal give the lease as `leases.line` words it (number, unit, expiry; `gate running` or `gate queued` when a long gate keeps it live, even past its expiry) and say to run `close` again once the lease is no longer live. They print no `agents set` command and no `--stopped` command for that agent.
- No unit or agent name is printed as a placeholder such as `<owner>`; `--epoch <n>` stays. With no live lease, the missing-file cause names `--stopped` first and no longer points only to `agents set`.
- The "no transcript by that name" refusal lists the names that read as running (as today) and, when there are some, those that cannot be read.
- Every command `close` prints keeps the flags given: the pricing refusal (`UNPRICED_WAY`), `unpriced_refused` and the `ask the user, then ...` line (`_yes_command`) carry each `--stopped <name>`, and `--unpriced` where it applies. Today they drop `--stopped`. With no `--stopped`, their text does not change.
- The preview's `declared stopped on the user's word: ...` line stays. For an unreadable one it says why it cannot be read; the session's text may name the file.
- `declare/closing.py` (help of `close`, `--stopped`, `--unpriced`) and the docstrings say what each flag now takes.

### 3. An unreadable `.meta.json` (`costs/transcript_errors.py`, `commands/closing.py`, `commands/close_archive.py`, `commands/cost/chief.py`; Claude Code and T3 Code)

Unreadable: it cannot be opened or decoded, or is not valid JSON. Only `close` changes.

- Without `--unpriced`, `close` stops as it does today: same error, same exit, nothing deleted.
- With `--unpriced`, when the file is one the total needs: `close` takes it as a final cost it cannot price. It shows what goes with `Spent: unknown: <cause>`, and `--yes` closes with `closed_unpriced`, as for any unpriced batch. The Chief of Staff's read on that path is caught the same way.
- With `--unpriced`, when the batch can be priced and only the Chief of Staff's read fails on it (Q10): the flag is accepted, not refused as "can be priced". The total, the CR figures and the receipt are kept; the Chief of Staff's lines read `unknown (<cause>)` and the receipt carries `outside_unknown`. No `closed_unpriced` and no `Closed with its final cost unknown` line: the batch's cost is known.
- The cause says whose session it is and that a subagent's metadata cannot be read, with no path, id or error text.
- `pause`, the budget check, `cost` and `status` are unchanged. `session_costs` keeps raising what it raises today.
- On a batch whose cost can be priced and whose Chief of Staff's read succeeds, `--unpriced` is refused as today.

### 4. What the record keeps (`commands/closing.py`, `history.py`)

When a `close` declares at least one transcript that cannot be read:

- no entry of `stopped_agents` holds a `transcript` path;
- the current Foreman is named `the current Foreman`, not by its session id;
- an unreadable entry's cause is a fixed public wording (`its transcript cannot be read: ` then: the file is missing, or not found; its last line is not complete JSON; it holds no user or assistant record; it cannot be opened or decoded), never an error's own text;
- the Chief of Staff's read uses its public wording, priced or not (`chief_read(public=True)`), so no path of this kind reaches `batch-NN.json` or `batch-NN.md`.

`batch-NN.md` keeps its line `Declared stopped on the user's word: <agent> (<cause>)`. A `close` that declares only running agents records what it records today.

**A declared Driver whose calls are missing (Q12).** A held Driver or QA driver declared stopped whose transcript is gone, or holds no user or assistant record (its calls are equally absent), is counted as a part not read, the way `commands/cost/t3rows.py` does it: an empty row for that agent with an `unknown: ` entry naming it by its unit (`the Driver of <CR>`, `the QA driver of <O-k>`) and the public cause. So the total, `cost_usd`'s printed form, `batch-NN.md` and the receipt read `at least` and name it, and that CR's figure reads `unknown`, or `at least` when some of its calls were counted. This is a floor, not an unpriced batch: it needs no `--unpriced`.

A declared transcript that pricing cannot parse (a cut last line, a file that cannot be decoded) stays a pricing error: `close` refuses it as unpriced, and `--unpriced` is needed beside `--stopped`.

### 5. Copilot (`costs/copilot.py`)

An `events.jsonl` that cannot be opened or decoded becomes a pricing error (a `ChantierError` with a public text naming no path or id), so `close` refuses with the usual pricing message and `--unpriced` passes it. `pause` then says `Spent: unknown`, as for any pricing error, instead of stopping on a Python error.

### 6. Cards and docs

- `skills/chantier/references/topics/batch-close-stopped.md`: `--stopped` also takes a held transcript that cannot be read, the current Foreman's included. Only on the user's yes for each named agent, given after the refusal, quoting its name, cause and file; a yes to "close the batch" given before is not that yes. Never unasked. Never for an agent known or thought to run (a Driver of another session of the user's: ask). A live lease: wait it out. Replace "never to get past a transcript that cannot be read" and the "never `--stopped`" of a missing transcript.
- `topics/batch-close.md`: `--unpriced` also covers a `close` that stops on a subagent's `.meta.json` (an error, not a refusal), the Chief of Staff's line case included, on the same yes; keep its pointer to `help batch-close-stopped` true.
- `topics/refusals-to-say.md` row D: the way for a transcript that cannot be read.
- `docs/planning-folder.md`, `docs/use-cases.md`, `docs/use-cases-foreman.md`, `docs/use-cases-direct.md`: the close paragraphs this changes.
- `docs/protective-rules.md` C3 and C25: rules and quoted homes follow the new texts.

### 7. Scenario

- `scenario/run_scenario.py`, "a held agent's cut last line cannot be read, and the flag does not pass it" (about line 5759): `--stopped` now passes the end check; the close is then refused as unpriced, naming both flags, and shows what goes with them.
- Same file, "`--stopped` of a held id with no transcript" (about line 5867): it asserts the removed refusal; it now passes, with the total `at least` naming the Driver.
- The assertions on the changed refusal texts follow; the `agents set` step after them stays.
- `scenario/README.md` (about lines 698-718): take "a transcript that cannot be read" out of the list of `--stopped` refusals and describe the new passes.

## Out of scope

- CR-565's other named gaps: a priced close that keeps the Chief of Staff's error text with a path; the full path `--stopped` records for an agent that reads as running; the wording of `final cost <cause>`; a `.meta.json` that is valid JSON but no object; "a Explore"; the `foreman transcript <uuid>` docstrings.
- A Chief of Staff transcript that is gone or cut on a Foreman-steered batch: it does not stop `close` today and does not change; `--unpriced` stays refused there. Q10 is read as the case that stops, the `.meta.json` one.
- The end check on Copilot and T3 Code, and pricing floors other than Q12's.
- A held Driver cleared with `agents set` leaves its missing calls out of the total with no `at least` mark, as today. An emptied Foreman transcript on a batch with several steering sessions prices as no calls, as today. Name both in the PR's Known gaps.
- `pause` and the budget check on an unreadable `.meta.json` (see the open points).
- Any new flag.

## Evidence

In-process tests under `skills/chantier/scripts/cli/tests/`, few and parametrized, on made-up transcripts:

1. **Fails at the base, passes at the head** (Q6): a paused Claude Code batch whose current Foreman's transcript is gone. At the base `close` is refused with every flag and combination. At the head: still refused with no flag, `--yes`, `--unpriced --yes`, the refusal naming `--stopped <session id>`; `close --stopped <id>` then refuses on pricing and names the command with both flags; `close --stopped <id> --unpriced --yes` closes. `batch-NN.json` and `batch-NN.md` hold no temp path, projects folder or session id.
2. A cut last line (needs both flags) and a held Driver with no file, named by either spelling: closes with `--stopped`, the total `at least` naming the unit, no path (Q12).
3. **A running agent is still refused** (Q6, Q7): the Foreman's transcript gone and a held agent that reads as running: `--stopped <foreman>`, with and without `--unpriced` and `--yes`, is refused naming that agent, and no file changes. A recorded stack agent: refused with every flag.
4. A held agent with no file and a live lease, once by its expiry and once kept by a long gate: refused with every flag, its own `--stopped` included; the text names the lease, and the gate when there is one, and holds no `agents set` (Q8, Q11).
5. An unreadable `.meta.json`, on Claude Code and on T3 Code: `close` with no flag still raises; `--unpriced --yes` closes with `closed_unpriced` and no path (Q9). Beside a Chief of Staff's subagent on a priceable Foreman-steered batch: `--unpriced --yes` keeps the total and marks only those lines unknown (Q10). `test_cost_receipt.py::test_a_read_that_stopped_the_command_still_stops_it` stays unchanged and green.
6. A Copilot `events.jsonl` that cannot be decoded: refused as unpriced, closed with `--unpriced --yes`, no path kept.
7. `just check`, `just eval-dry-run` (a change under the CLI's `src/`), and `just scenario` green at the head (the pipeline's ubuntu job, and the local Windows gate as the batch's rules ask). Card tests read the shipped files at the head.

## Open points for the Chief of Staff

Found while folding the answers; the specification takes the reading given.

1. An unreadable `.meta.json` also stops `pause`, so a batch that is not yet paused when the file goes bad cannot be paused, and `close` needs a paused batch: Q9's `--unpriced` does not reach it. Read here: `pause` stays unchanged (as asked), Q9 holds for a paused batch, and the gap is named in the PR's Known gaps. The other reading: `pause` records `Spent: unknown` on that error, as on any pricing error.
2. The stop of `close` with no flag on that file is a Python error that names neither the file nor a command, while Q3 asks that the refusal name the command. Read here: Q9's "stops as it does" wins, and only the cards name `--unpriced`. The other reading: `close` alone words that stop, naming the file and `close --unpriced`.
