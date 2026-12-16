# Lighter context: worker notes open with a verdict, shorter CLI lines

## Goal

A CR Driver stays open for the whole life of its CR, and everything it reads stays in its context and is paid again at each call. Today it reads its workers' notes files whole, and some CLI commands print it far more than it needs.

After this CR:

1. each notes file a worker leaves for the Driver opens with a block of at most 15 lines: the verdict and the open points. The Driver reads that block, then only the part its next step needs;
2. the two heaviest outputs of chantier's own CLI, `status` and the `context:` line, give a Driver the essential and leave the rest behind a pointer.

No check is dropped and no proof is shortened: the notes keep all their detail.

This is part 2 of a split. Part 1, `lighter-context`, shortens what each agent reads at its start. Each ships without the other.

## Measured

Batch-35, Claude Code transcripts, 2026-12-10 to 12. Context = input + cache read + cache write, in tokens.

| Role | Sessions | Context at the first call | Average over the calls |
| --- | ---: | ---: | ---: |
| CR Driver | 35 | 69,888 | 136,990 |
| Verifier | 88 | 31,127 | 89,901 |
| Inspector | 80 | 30,851 | 75,126 |
| Coder | 60 | 31,663 | 96,080 |

What the 35 Driver sessions received as tool results, about 4.9M characters in all:

| Source | Reads | Characters | Longest or average |
| --- | ---: | ---: | --- |
| `r<n>.md` | 18 | 129.7k | 28.8k longest |
| `verify.md` | 17 | 122.4k | 16.8k longest |
| `investigation.md` | 8 | 65.9k | |
| `status`, plain | 24 | 120.8k | 5.0k average, 9.1k longest |
| `context:` line | 291 | 39.4k | about 135 each |
| Worktree listings | 14 | about 86k | |
| `help` pages | 163 | 1.31M | 27 % of the total, an upper bound |

- The notes are about 6 % of what a Driver receives: the gain is real and modest.
- The workers' replies are already short (247 replies, 1,322 characters on average, 2,956 at most): nothing to gain there.
- Plain `status` prints the whole batch: every CR, merged ones twice, other batches, the board, the watchers.
- On T3 Code the `context:` line never changes: the host gives no per-agent record, so nothing can be measured.
- The `help` pages are the largest source. They are not shortened here (see "Out of scope").

## Order and overlaps

Runs in batch-36, recorded `after CR-640` (`verify-once`), which rewrites the same cards. Write each card edit on the text as CR-640 leaves it, and keep CR-640's rules: one check of the description, the delta given to a repeat pass, nothing re-checked after a clean move, short passes that write their own file.

| CR | What both touch |
| --- | --- |
| CR-640 | `cr-path.md`, `verifier.md`, `topics/conflicts.md`, `test_cr_path.py`, `test_help_topics.py`, `commands/delivery.py`, `driver.py`, `driver_notes.py` |
| CR-642 (surface slots) | `commands/batch_status.py`, `driver.py`, `next_advice.py`, `test_help_topics.py` |
| CR-638 (Timeline slots) | no file of its own in common; its branch carries CR-642's changes |
| CR-645 (free slots) | `status/`, `next_advice.py`, and the cards' totals |

Only CR-640 is waited for. With the three others, whichever lands second rebases.

## What changes

### 1. A verdict block at the head of each notes file

**The block.** The first lines of the file, title included, 15 at most:

- the verdict or the result, in one line;
- the open points, one line each, with the heading under which the detail stands; `open: none` when there is none;
- when the points do not fit, the last line says how many more there are and under which heading.

The detail follows under headings, as each card asks today. The files have no length limit, and `pr-body.md` gets none either.

| File | Card | First line of the block | Open points |
| --- | --- | --- | --- |
| `verify.md` | `verifier.md` | `VERIFIED` or `NOT VERIFIED`, with the `Head: <full SHA>` line inside the block | each failed claim, each `UNVERIFIED` claim |
| `coder/r<n>.md` | `coder.md` | the round's result and its fast gate's | each checklist item marked `open`, **and each item left unmarked** |
| `investigator/investigation.md` | `investigator.md` | the smallest change, in one line | the questions only the user can answer, the risks |
| `debugger/diagnosis.md` | `debugger.md` | the cause, in one line | what is not proved |
| `conflict-resolver/conflicts.md` | `conflict-resolver.md` | the rebase's result and the fast gate's command and result | each conflict whose two intents it could not keep |

The paths are today's, from the CR's work folder; `verify.md` is at its root, where the CLI reads it.

**When `verify.md` gets its block.** The verdict is known last, so the block is written last, but before `$CHANTIER verdict`: the CLI refuses `VERIFIED` until `verify.md` holds the `Head:` line (`_verify_note_gap`, `commands/delivery.py`). `verifier.md` says it in those words: write the block last, and before `verdict`. The `Head:` line keeps the form the CLI reads: at the start of a line, the SHA first. The CLI code needs no change for it.

**An unmarked item is an open point.** The Driver's next round takes from `r<n>.md` what is marked `open` or left unmarked. Without this rule the block would say `open: none` over a forgotten item.

### 2. The Driver reads the block, then a range

`topics/cr-path.md` gives the rule once: read the first 15 lines of a worker's notes file, then only the section or lines the next step needs, by heading or by a search in the file. Never the whole file again.

| Next step | What it reads past the block |
| --- | --- |
| Validate the evidence plan, before round 1 | that section of `investigation.md` |
| Next round's checklist | the items of `r<n>.md` marked `open` or unmarked |
| Check of a reply's format | each gate's command and result |
| Act on a diagnosis | the reproduction command, the cause and the place to fix |
| Closing, step 1 | the `Wording:` lines, each claim's SHA, the `UNVERIFIED` claims |
| The `closing: VERIFIED at` note | the evidence files `verify.md` names, the `UNVERIFIED` claims |

Two other pages send the Driver to these files and change with it:

- `topics/restart.md`, `resume: closing`: today it says to read `work/verify.md` with no range. It becomes: its block, then each claim's SHA, the evidence files it names and the `UNVERIFIED` claims. `pr-body.md` is still read whole.
- `topics/conflicts.md`, the format check of a conflict resolver's reply: today it asks for `conflicts.md` with each hunk and its choice, and the fast gate's command and result. It becomes: the block first, which gives the gate; then the hunks by range when one is open.

**A file with no block.** When the file is otherwise right, the Driver reads it by its headings, writes a note (`note <cr> "<file> has no head block"`) and goes on. It restarts no worker for that: the missing block is not "out of format" in the sense of `help trouble-worker`. What is out of format today stays so (a claim with no SHA or command, a `conflicts.md` with no fast gate line).

The CLI checks none of this: these are card rules. The workers keep reading the previous notes as their cards say, and their replies do not change.

### 3. `status <cr>`: one CR's view

`status` takes an optional CR. `$CHANTIER status <cr>` is read-only and prints, in this order:

1. the batch's first line, as plain `status` prints it;
2. the CR's own row, with its waits, and its `handed back:` line when it has one;
3. the row of each CR it is directly stacked on, and of each CR directly stacked on it, merged ones included;
4. the last line, `full: status`.

Nothing else: no other CR, batch, board, watcher or order. The rows use the same words as plain `status`, from the same functions.

- An unknown CR is refused as the other commands refuse one.
- With `--refresh`, `--since`, `--epoch` or `--stop-heartbeat` it is a usage error that names the plain form (`status` with no CR).
- `--notes` adds the last note of the rows shown, as in the plain form.
- Plain `status` and all its options print what they print today.

`cr-path.md` tells the Driver to use `status <cr>`, never the plain form. The steering session's cards do not change.

Files: `declare/batch_status.py` (the argument), `commands/batch_status.py`, `commands/batch_status_rows.py`.

### 4. The `context:` line, short where nothing is measured

On a host that gives no per-agent record (T3 Code and Copilot), `round`, `note` and `phase --note` print:

```text
context: not measured
```

and nothing after it, whether or not an agent is recorded. `phase <release> release` uses the same code and prints the same line.

- Elsewhere the line is unchanged: the measured size with its limits, `; maximum reached`, and the other "not measured" cases of Claude Code (no agent, no transcript).
- `stack`, `next stack` and a QA order's `lease renew` keep the whole line on every host.
- The limits stay readable with `playbook --context`. On these two hosts the maximum cannot apply, since nothing is measured, so the Driver loses nothing it could act on. `take` records the limits and does not print them; that does not change.
- `docs/agents-and-models.md`, the table of hosts: the Copilot and T3 Code rows say `not measured` alone for a Driver's `round`, `note` and `phase`, and name `playbook --context` for the limits.

Files: `commands/context_size.py` and its callers in `driver.py` and `driver_notes.py`. The cards that act on `; maximum reached` need no edit.

### 5. No worktree listing

`topics/cr-path.md`, "Workers": `git worktree list` joins `git branch -a` in the sentence that says never to run it. `take` and `handoff` already give the worktree's path.

### 6. The cards do not grow

The totals of `test_the_cards_stay_within_their_totals` are not raised (`TOPICS_TOTAL` 370,500 and `REFERENCES_TOTAL` 701,500 today, or CR-640's figures if it changes them). Main is about 100 bytes under the second: each sentence added is paid by text cut in the cards this CR edits, with no rule lost. The agent files (`agents/`, `com.github.copilot/agents/`) do not change.

## Decisions

| Decision | From |
| --- | --- |
| Split from `lighter-context` in two CRs | the user, 2026-12-16 (Q1, Q12) |
| A block of at most 15 lines, then reads by range; no length limit on the notes nor on `pr-body.md` | Q5 |
| The heaviest CLI outputs are shortened, a test guards their size; no general limit, no rule that sends long output to a file | Q6 |
| The gain is an expectation, with no target; pass or fail is the closing cost eval's audit | Q9 |
| `git worktree list` is barred in `cr-path.md`; the CI reads are filed apart | Q11 |
| `help` pages are not shortened here: their volume is stated and goes to the P2 item "lighter cards" | Q13 |
| A right file with no block: read by headings, a note, no restart | Q14 |
| Batch-36, after CR-640; the overlaps are named | Q15 |

## Out of scope

- The `help` pages: 27 % of a Driver's tool results, for the P2 item "lighter cards" (`lighter-cards-the-cli-says-the-step-the-`).
- What each agent reads at its start, `AGENTS.md`, `CONSTITUTION.md`, the size guard, the Driver's start on a host, the baseline script: part 1, `lighter-context`.
- Which checks run and when: CR-640.
- The steering session's wakes and plain `status`.
- The CI reads (`gh pr checks`, 176 reads, about 152k characters): filed apart.
- The workers' replies, the notes' length, `pr-body.md`, the specification.
- A block in `matrix-r<n>.md`, `before-after.md` and the short passes' own files (`verify-description.md`, `verify-image.md`).
- The other CLI commands: `log`, `rules`, `take`, `verdict`, `lease`, `gate`, `push` and `next` measured small.

## Evidence

Tests. Those on cards read the shipped files of the repository at the head under test, never a copy.

- **The cards.** Each of the five worker cards holds the block's rule: 15 lines, `open: none`. `coder.md` counts an unmarked item as open. `verifier.md` says last, and before `verdict`. `cr-path.md` holds the read rule, the parts the closing reads, the no-block case with no restart, `status <cr>` and `git worktree list`. `restart.md` and `conflicts.md` send to the block first.
- **The verdict.** `verdict <cr> VERIFIED` is recorded with a `verify.md` whose `Head:` line is inside the block, and still refused with no `Head:` line.
- **`status <cr>`.** The four parts and nothing else; a CR in the middle of a chain shows both neighbours, a merged one included; waits and `handed back:` shown; an unknown CR and each of the four refused options; plain `status` unchanged.
- **Its size.** On a prepared batch of 12 CRs, 7 of them merged, with the CR in the middle of a chain of three, `status <cr>` prints at most 1,500 bytes.
- **The `context:` line** (`test_context_line.py`). Exactly `context: not measured` for `round`, `note` and `phase --note` on T3 Code and on Copilot, with and without an agent; whole on Claude Code; whole for `stack`, `next stack` and `lease renew` on every host.
- **The totals.** `test_the_cards_stay_within_their_totals` passes with neither figure raised.

Before and after, in the PR: the output of `status` and `status <cr>` on the same prepared batch, and the `context:` line on T3 Code, each with its size in bytes.

Gates:

- each worker: `just check-changed <base>`;
- at the PR's head, the CI's `just check` jobs and `just eval-dry-run` jobs;
- the long gate, since the CLI and the cards change: the pipeline's `just scenario (ubuntu-latest)` job, and the local Windows run as the project's rules say for a stack (the CR on top owes it).

After the merge, neither blocks the PR:

- the batch's closing cost eval, on its frozen 5 CRs, passes or fails on its whole audit, J6 (the Verifier's checks) included;
- the next real batch's retro reports three figures beside the first table above: a Driver's context at its first call, a Driver's average context, and a worker's context at its start. This part acts on the second; the two others are mostly part 1's. A smaller drop than hoped is a retro point, not a failure.

## Open points

None.
