# Lighter context: short AGENTS.md, notes read by range, lean CLI output

## Goal

Every session of chantier's own project pays, at each call, for text it does not use. The user
asked for a lighter prefix and a leaner Driver thread, after the cost study of batch-35. Three
things change:

1. `AGENTS.md`, loaded whole by every session, keeps only the rules every session needs. The CLI's
   scope, its named exceptions and their history move to `CONSTITUTION.md`, read on demand. A test
   keeps `AGENTS.md` short.
2. A worker's notes file opens with a short block of verdict and open points. The Driver reads that
   block, then only the range it must act on.
3. The heaviest CLI outputs a Driver reads in its loop get shorter, and a test holds their size.

Expected, not a target: about 9k tokens less per session, from the 36 KB that leave `AGENTS.md`.

Destination: batch-36, stacked after `verify-once` (CR-640). The two CRs share files and no result,
so there is no `depends.json`. "Today" below is main at `d0979f60`; the text to edit is the one at
the stack's base, with CR-640's edits in it.

## Decisions (`02-answers.md`)

| Answer | Decision |
|---|---|
| Q1 | Lever 2 (lighter prefix) and the Driver half of lever 3 are here; the rest is in `verify-once`. |
| Q2 | Grilled alone, for batch-36 in stack mode. The overlap with CR-640's cards is said, card by card (section 4). |
| Q3 | `AGENTS.md` keeps the short rules, 5 to 8 lines of principle on the CLI's scope and one sentence that sends to the moved text. It keeps no per-exception list. |
| Q4 | How a Driver starts does not change: only `AGENTS.md` gets lighter. The host row `start-driver` is updated. A Driver started as a native `Agent` is a separate study. Replaces the intent's outcome 2. |
| Q5 | Each worker notes file opens with a block of at most 15 lines; the Driver reads the block, then a range, never the whole file again. No cap on the notes' length, none on `pr-body.md`. |
| Q6 | The heaviest measured outputs are shortened: the essential first, the rest behind a pointer. A test guards their size in a normal state. No general cap, no spill-to-file rule for every command. |
| Q7 | `AGENTS.md` holds at most 500 lines and at most 18 KB. The test's message says to move text to the guidelines, never to raise the limit. The rules left are not rewritten. |
| Q8 | The moved text goes to one `CONSTITUTION.md` at the repository's root. Replaces Q3's `docs/cli-scope.md`. |
| Q9 | Three figures are reported by the next real batch's retro, with an expectation and no target. Only the size guard and the frozen eval's audit pass or fail. |
| Q10 | Grilled enough; running batch, alone, after CR-640. |
| Q11 (1) | `CONSTITUTION.md` opens with an index and has one heading per theme, so a pointer names a section (section 1). |
| Q11 (2) | The baseline of a Driver's first call is 69.9k tokens, measured the same way on batch-35's transcripts. The 62k of Q9 stays as the 2026-12-04 trial's figure. |
| Q11 (3) | This PR writes batch-35's figure on the host row, dated and marked "before the shorter `AGENTS.md`". The first small CR after the next real batch's retro writes the new one (section 6). |
| Q11 (4) | `cr-path.md` gets "never `git worktree list`" next to "Never `git branch -a`" (section 4). The CI reads (`gh pr checks`) are filed apart. |

## What was measured

Source: the Claude Code transcripts of batch-35 (2026-12-10 to 2026-12-12), read by the
spec-writer. A context is the sum of a call's input, cache read and cache write tokens.

| Role | Sessions | First call, average | Context, average over a session |
|---|---|---|---|
| CR Driver | 35 | 69,888 | 136,990 |
| Verifier | 88 | 31,127 | 89,901 |
| Inspector | 80 | 30,851 | 75,126 |
| Coder | 60 | 31,663 | 96,080 |

- **The Driver's start.** The baseline is batch-35's own 69.9k tokens. The 62k that Q9 gives is the
  2026-12-04 trial's figure, kept as such (Q11).
- **Worker replies are already short (Q5's check).** 247 replies, 1,322 characters on average,
  2,956 at most. The study's "13 reports of about 2k tokens each" is not confirmed as replies.
- **Reads of notes files explain part of it.** In 35 Driver sessions: `r<n>.md` 18 reads, 129.7k
  characters (28.8k the longest); `verify.md` 17 reads, 122.4k (16.8k the longest);
  `investigation.md` 8 reads, 65.9k. A shell call that shows two files counts for each. Together
  they are about 6 % of the 4.9M characters of tool results Drivers received. The head block is
  worth doing, but its gain is modest.
- **CLI outputs (Q6).** Most Driver calls chain the CLI with `cat`, `git` and `gh`, so a volume
  per call overstates the CLI. Counting the CLI's own lines:

| Output | In 35 sessions | Finding |
|---|---|---|
| `help <topic>` | the largest; `cr-path` alone is 10 to 11 KB | Read about once per session. The pages of the Driver's path were already merged and cut in batch-35, and the cards' totals guard them. Not shortened here. |
| `status` | 24 runs in about 19 sessions, 120.8k characters, 5.0k on average, 9.1k at most | A Driver gets the whole batch: the merged CRs twice, the other batches, the board, the watchers. Shortened. |
| the `context:` line | 291 lines, 39.4k characters | On T3 Code it never changes: "not measured", then the limits. Shortened. |
| `log` | 13 runs, 11.6k characters | Small. Not shortened. |
| `rules`, `take`, `verdict`, `lease`, `gate`, `push`, `next` | small | Their long results were files chained in the same call. Not shortened. |

Two larger reads are not CLI outputs. 14 Driver calls that listed the git worktrees returned about
86k characters, nearly all old worktrees: section 4 stops them. 176 reads of `gh pr checks` results
returned about 152k: filed apart (Q11).

The "first CLI listing of 37.7 KB" of the study was not found. Bare `help` and `--help` print about
18 KB today, but no Driver of batch-35 was seen running either.

## What changes

### 1. `AGENTS.md` and `CONSTITUTION.md`

**What moves.** Two bullets of `AGENTS.md` leave it whole: "The CLI's scope: …" (lines 77 to 405
today) and "The CLI has named git exceptions: …" (lines 406 to 415). They are about 36 KB of 51.7.

**What stays.** Everything else, not rewritten: the check, the PR's CI, the long gate, protected
`main`, the bullet "The plugin must work with no setup …" (lines 30 to 62), the agents and the
cards, versions, the one way to run the CLI, tests, evals, the web client's `DESIGN.md`,
screenshots, models, the repository's language and the `chantier` section. Only cross-references
change: a "below" or "above" that pointed into the moved text names `CONSTITUTION.md` instead
(`chantier login`, the cleanup at a batch's end, the `[griller→board]` line).

**What replaces the moved bullets**, 5 to 8 lines, to this effect:

> - The CLI's scope: the CR lifecycle, the batch's frame, the means to synchronise and a few tools.
>   The agents do the work, git and the forge included. A new CLI tool comes from measured
>   token-costly behaviour, never from speculation. The CLI writes nothing with git, calls no forge
>   and knows no role, except where `CONSTITUTION.md` names it.
>   Before you change what a command, the Chantier Board, a watcher or the planning sync reads,
>   writes or runs, read that part of `CONSTITUTION.md`; a new exception is written there, never here.

No exception is listed in `AGENTS.md`.

**`CONSTITUTION.md`**, at the repository's root:

- It holds the moved text with nothing lost: every rule, named exception, user's answer and
  "no measured cost" mention. The text is cut into sections and may be re-wrapped. A sentence is
  reworded only where its place made its sense ("below", "the fifth exception below").
- It opens with one sentence saying what it is and when to read it, then an index of its headings.
- One heading per theme: the scope and how a tool is added; the end of a batch's last CR; the
  Chantier Board (its keys, newer data, one process per surface, what it serves and edits); the
  Board's exceptions (a batch's PRs, the merges it sees, the configuration saves, the board's
  Griller, a client's command); the forge reader; the watchers; the planning sync; the commands,
  one subheading each (`push`, `lease`, `interests` and `journal add`, `msg` and `inbox`, `login`
  and `logout`, `web`, `wait`, `access`, `conflicts`, `next`, `brief`, `models`, `host`, `issues`,
  `help`, `judge`, `retro draft`, `live`); the forge calls of the batch's commands; the git
  exceptions.
- `AGENTS.md` and the files it links name it as code (`` `CONSTITUTION.md` ``), not as a Markdown
  link. `chantier rules` lists the linked Markdown files two levels deep, and the Foreman reads
  what `rules` lists (`foreman.md`): a link would load the 36 KB again at each start.

**Pointers that follow the text:** `CONTRIBUTING.md` where it says `AGENTS.md` names the forge calls
or the exceptions (lines 46, 99 and 188 today); `docs/protective-rules.md`, row C26; the header of
`skills/chantier/scripts/cli/src/chantier/board/griller.py`. The Coder searches for any other.

### 2. The size guard of `AGENTS.md`

One test beside `test_the_cards_stay_within_their_totals` in
`skills/chantier/scripts/cli/tests/test_help_topics.py`. It reads the repository's root `AGENTS.md`
at the head under test, not a copy, counts CRLF as LF, and fails over 500 lines or over 18,000
bytes. Its message gives both figures and says: move the text to `CONSTITUTION.md` or a guideline
in `.agents/guidelines/`; never raise the limit.

Tests that pin phrases of `AGENTS.md`:

| Test | Change |
|---|---|
| `test_board_running_lane.py`, `test_watch_seatless.py` | They read the phrases from `CONSTITUTION.md`. |
| `test_board_read_key.py`, `test_command_names.py` | They check `CONSTITUTION.md` as well as `AGENTS.md`. |
| `test_card_homes.py`, `test_launch_modes.py`, `test_gate_refusals.py` | They stay on `AGENTS.md`: their phrases do not move. |

### 3. The head block of a worker's notes

Each of these files opens with a head block of at most 15 lines, title included: `verify.md`
(Verifier), `r<n>.md` (Coder), `investigation.md` (Investigator), `diagnosis.md` (Debugger) and
`conflicts.md` (Conflict resolver). The block holds:

- the verdict or result in one line. In `verify.md` the `Head: <full SHA>` line is in the block and
  keeps the form the `verdict` command reads;
- the open points, one line each, with the heading where the detail stands; `open: none` when there
  are none. Past the room left, the last line says how many more and under which heading.

The worker writes or updates the block last, so that it matches the file. What each card already
asks of its file stays (the claims and their proof, the fast gate line of `conflicts.md`, the
checklist marks of `r<n>.md`, the evidence plan of `investigation.md`). The notes have no length
limit. The workers' replies do not change.

The Driver reads the head block (the file's first 15 lines), then only the section an open point
names or the part its next step needs: the evidence plan to validate, the `open` items of the next
round, the `Wording:` lines of the closing. It never reads one of these files whole. A file with no
head block is out of format, handled as `help trouble-worker` says. `pr-body.md` has no cap, and
its reads do not change.

The CLI checks nothing here: these are card rules.

### 4. The cards, and the overlap with CR-640

| File | Edit | Also edited by CR-640 |
|---|---|---|
| `references/topics/cr-path.md` | The read rule of section 3, in "Workers" where the reply's format is checked; `status <cr>` (section 5); "never `git worktree list`" next to "Never `git branch -a`" | yes |
| `references/verifier.md` | The head block in the description of `verify.md` | yes |
| `references/coder.md`, `investigator.md`, `debugger.md`, `conflict-resolver.md` | The head block in the description of their file | no |
| `references/cr-driver.md` | Only if its "Never take a large output whole" sentence needs to agree | no |

Paths are under `skills/chantier/`. `inspector.md` and `review-step.md` do not change: an Inspector
returns a short JSON and writes no notes file. CR-640's rules (the delta of a second pass, the
clean move, the closing's single check) are kept as they are.

The cards must not grow. `TOPICS_TOTAL` and `REFERENCES_TOTAL` are nearly full on main (701,396 of
701,500 bytes for the whole folder), and CR-640's rebase stands over them today. This CR removes
from the cards at least what it adds, and raises neither figure.

### 5. The CLI outputs of a Driver's loop

**`status <cr>`**, a new optional argument, read-only, for the Driver who wants to know where its CR
stands among the others. It prints:

1. the batch's first line (state, shape, slots);
2. the CR's own row, with its waits and its `handed back:` line if it has one;
3. the row of each CR it is stacked on or that is stacked on it, merged ones included;
4. a last line, `full: status`.

It prints nothing of the rest: the other CRs, the merged list, the other batches, the board, the
watchers, the asks. The rows have the same words as in plain `status`. An unknown CR is refused as
in the other commands. `status <cr>` does not combine with `--refresh`, `--since`, `--epoch` or
`--stop-heartbeat`: that is a usage error naming the plain form. Plain `status` does not change: the
steering session's reports copy its lines. `cr-path.md` tells the Driver to use `status <cr>`, never
the plain form.

**The `context:` line.** On a host that gives no per-agent record (T3 Code, Copilot), `round`, `note`
and `phase --note` print `context: not measured` alone. `take` still prints the whole line, limits
included, once per Driver. Where the context is measured, and in every other "not measured" case (no
agent recorded, no transcript found), the line does not change, so `; maximum reached` still shows
wherever it can.

**Size test.** One test, on a prepared batch of 12 CRs, seven of them merged, the CR in a chain of
three: `status <cr>` prints at most 1,500 bytes. The exact short `context:` line is checked in
`test_context_line.py`. No limit is set on any other command.

`status <cr>` reads only what `status` already reads, so it needs no new exception in
`CONSTITUTION.md`.

### 6. The host row `start-driver`

In `skills/chantier/references/hosts/t3code.json` and in `docs/proofs/t3code.md`, section
`start-driver`: the row gives batch-35's measured first call of a Driver in chantier's repository
(69.9k tokens on average over 35 Drivers, 2026-12-10 to 2026-12-12), marked "before the shorter
`AGENTS.md`". It still says what the host does not allow: no `delegate_task` setting removes the
host's own text, tools, skills or agents from a Driver's start. The proof page keeps the older
figures, dated, and adds batch-35's with the same mark.

A Driver's start loads the main checkout's `AGENTS.md`, so the figure with the shorter file exists
only after the merge. This PR does not write it, nor an estimate in its place: the first small CR
after the next real batch's retro writes it in both files.

## Out of scope

- Which checks run and when (`verify-once`, CR-640).
- The steering sessions' wakes: the watcher's noise, the heartbeats, plain `status`.
- How a Driver is started, a native `Agent` Driver included.
- The workers' replies, the length of the notes, and `pr-body.md`.
- The Driver's CI reads (`gh pr checks`), which the Chief of Staff files as a separate item.
- The host row's figure with the shorter `AGENTS.md`, written by a later small CR (section 6).
- `verifier/matrix-r<n>.md`, `before-after.md` and the specification, which Q5 does not name.
- Rewriting the rules that stay in `AGENTS.md`, or the rules that move.
- The planning surface's `AGENTS.md`, and those of the eval kit and of users' projects.

## Evidence

| What | Proof |
|---|---|
| `AGENTS.md` is short | The PR gives its lines and bytes before and after, as a command printed them (CRLF as LF). |
| The guard works | The test of section 2 passes at the head. The Verifier shows it fail on a scratch copy of the tree over 500 lines, and on one over 18,000 bytes, with the message of section 2. |
| Nothing is lost in the move | The Verifier compares the two removed bullets at the stack's base with `CONSTITUTION.md` at the head, words only, line breaks ignored, and explains each difference (a heading, the index, a cross-reference). |
| `CONSTITUTION.md` is not loaded at start | `chantier rules` run in the worktree does not list it. A test on the shipped `AGENTS.md` holds that. |
| The pinned phrases follow | The tests of section 2's table pass. |
| The head block is in the cards | A test reads the five shipped worker cards and `cr-path.md`: each names the block, its 15 lines, and the Driver's rule. |
| `verdict` still reads `verify.md` | A test records `VERIFIED` on a `verify.md` whose `Head:` line is inside a head block. |
| `status <cr>` | Tests: its content on the prepared batch, its size, the refused options, an unknown CR; plain `status` is unchanged. |
| The `context:` line | Tests: short on T3 Code and Copilot for `round`, `note` and `phase --note`, whole at `take`, unchanged on Claude Code. |
| The worktree list is ruled out | The Verifier reads "never `git worktree list`" next to "Never `git branch -a`" in `cr-path.md` at the head. |
| The host row is honest | The Verifier reads batch-35's figure, its dates and its mark in `t3code.json` and `docs/proofs/t3code.md`, and no figure given for the shorter file. |
| The cards do not grow | `test_the_cards_stay_within_their_totals` passes with neither figure raised. |

Gates: `just check-changed <base>` for each worker; every `just check` and `just eval-dry-run` job
green at the PR's head; the long gate `just scenario`, since the CLI and the cards change.

After the merge, not a condition of it:

- **The batch's closing eval** (the frozen 5 CRs, on the owner's go): its whole audit passes, J6
  included. It cannot see `AGENTS.md`, so it judges the cards and the CLI only. Its notes files show
  whether the head blocks are written and read.
- **The next real batch's retro** reports a Driver's first call, a Driver's average context and a
  worker's start context, measured as in "What was measured", against batch-35's table there (69.9k
  tokens for a Driver's first call). A smaller drop than expected is a retro point, not a failure.

## Open questions

None.
