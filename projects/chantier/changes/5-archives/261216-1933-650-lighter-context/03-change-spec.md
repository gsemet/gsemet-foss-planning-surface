# Short AGENTS.md: the CLI's scope moves to a root CONSTITUTION.md

## Goal

Every session of chantier's own project loads `AGENTS.md` whole, and pays for it again at each call.
The file is 51.7 KB, and about 36 KB of it describe the CLI's scope and its named exceptions, which
few sessions need. After the cost study of batch-35, the user asked for a lighter start:

1. `AGENTS.md` keeps the rules every session needs. The CLI's scope, its named exceptions and their
   history move to `CONSTITUTION.md`, at the repository's root, read by section when needed.
2. A test keeps `AGENTS.md` short.
3. The host row `start-driver` gives batch-35's measured first call of a Driver, and the script that
   measured it is kept, so the next real batch is measured the same way.

Expected, not a target: about 9k tokens less per session.

**This CR is part 1 of two** (Q12). Part 2 is the inbox CR `lighter-context-part-2-worker-notes-head`:
the head block of the workers' notes, the Driver's reads by range, the shorter CLI outputs, and the
cards that say so. It runs after `verify-once` (CR-640). This CR waits for no other: no `depends`, no
`order after`. Its destination is the running batch, batch-36.

"Today" below is main at `d0979f60`. Sizes count CRLF as LF, and a KB is 1,000 bytes.

## Decisions (`02-answers.md`)

| Answer | Decision | Where |
|---|---|---|
| Q1 | Filed from the batch-35 cost study as two P1 CRs: `verify-once` and this one. | Goal |
| Q2 | Grilled alone, for batch-36 in stack mode. Its overlap with CR-640's cards now concerns part 2. | Section 5 |
| Q3 | `AGENTS.md` keeps the short rules, 5 to 8 lines of principle on the CLI's scope and one sentence that sends to the moved text. It keeps no per-exception list. | Section 1 |
| Q4 | How a Driver starts does not change: only `AGENTS.md` gets lighter. The host row `start-driver` is updated and says what the host does not allow. A Driver started as a native `Agent` is a separate study. | Section 3 |
| Q5, Q6 | The notes' head block and the CLI outputs. | Part 2 |
| Q7 | `AGENTS.md` holds at most 500 lines and at most 18 KB. The test's message says to move text, never to raise the limit. The rules left are not rewritten. The tests that pin phrases follow the text. | Sections 1 and 2 |
| Q8 | The moved text goes to one `CONSTITUTION.md` at the root. Replaces Q3's `docs/cli-scope.md`. | Section 1 |
| Q9 | The next real batch's retro reports three figures, with an expectation and no target. Only the size guard and the frozen eval's whole audit pass or fail. The PR gives the size of `AGENTS.md` before and after. | Section 4, Evidence |
| Q10 | Grilled enough; running batch. Its order after CR-640 is replaced by Q12. | Goal |
| Q11 (1) | `CONSTITUTION.md` opens with an index and has one heading per theme. | Section 1 |
| Q11 (2) | The baseline of a Driver's first call is 69.9k tokens, from batch-35's transcripts. The 62k of Q9 stays as the 2026-12-04 trial's figure. | Sections 3 and 4 |
| Q11 (3) | This PR writes batch-35's figure on the host row, dated and marked "before the shorter `AGENTS.md`". The first small CR after the next real batch's retro writes the new one. | Section 3 |
| Q11 (4) | "Never `git worktree list`" in `cr-path.md`. The CI reads are filed apart. | Part 2 |
| Q12 | Split in two. This CR keeps `AGENTS.md`, `CONSTITUTION.md`, the size guard, the host row, the baseline and its script, and does not wait for CR-640. | Goal |

## What changes

### 1. `AGENTS.md` and `CONSTITUTION.md`

**What moves.** Two bullets leave `AGENTS.md` whole: "The CLI's scope: …" (lines 77 to 405 today)
and "The CLI has named git exceptions: …" (lines 406 to 415). Together they are 36.4 KB.

**What stays.** Everything else, 15.3 KB, not rewritten. That includes the bullet "The plugin must
work with no setup …" (lines 30 to 62), which lists the files chantier writes and its uses of the
network, and the bullet on roles (lines 65 to 76), which names two exceptions (the cost code and the
board's Griller). Only cross-references change: a "below" that pointed into the moved text names
`CONSTITUTION.md` instead (`chantier login`, the forge calls, the cleanup at a batch's end, the
`[griller→board]` line).

**What replaces the moved bullets**, one bullet of 5 to 8 lines, to this effect:

> - The CLI's scope: the CR lifecycle, the batch's frame, the means to synchronise and a few tools.
>   The agents do the work, git and the forge included; a new CLI tool comes from measured
>   token-costly behaviour, never from speculation. The CLI runs no git write and no forge call but
>   those `CONSTITUTION.md` names. That file is part of the project's rules, with the same rank as
>   this one, read by section: before you change what a command, the Chantier Board, a watcher or the
>   planning sync reads, writes or runs, read its section there. A new exception is written there,
>   not in this bullet; a new written file or use of the network also goes in the "no setup" bullet.

This bullet lists no exception. The two kept bullets above still name theirs.

**`CONSTITUTION.md`:**

- It holds the moved text with nothing lost: every rule, named exception, user's answer and "no
  measured cost" mention. The text is cut into sections and may be re-wrapped. A sentence is reworded
  only where its place made its sense ("below", "the fifth exception below").
- It opens with a short paragraph: what it is, that it is part of the project's rules with the rank
  of `AGENTS.md`, and that it is read by section. An index of its headings follows.
- It has one heading per theme:
  - the scope and how a tool is added;
  - the end of a batch's last CR;
  - the Chantier Board: its keys, newer data, one process per surface, what it serves and edits;
  - the Board's exceptions: a batch's PRs, the merges it sees, the configuration saves, the board's
    Griller, a client's command;
  - the forge reader; the watchers; the planning sync;
  - the commands, one subheading each: `push`, `lease`, `interests` and `journal add`, `msg` and
    `inbox`, `login` and `logout`, `web`, `wait`, `access`, `conflicts`, `next`, `brief`, `models`,
    `host`, `issues`, `help`, `judge`, `retro draft`, `live`;
  - the forge calls of the batch's commands; the git exceptions.
- `AGENTS.md`, and the files it links, name it as code (`` `CONSTITUTION.md` ``), never as a Markdown
  link. `chantier rules` lists the linked Markdown files two levels deep, and roles read what it
  lists: a link would load the 36 KB again at each start. Since `rules` does not list the file, the
  bullet above is what gives it its rank.

**Pointers that follow the text:**

- `CONTRIBUTING.md`, where it says `AGENTS.md` names the forge calls or the exceptions (lines 46, 99
  and 188 today);
- `docs/protective-rules.md`, row C26, whose quoted phrase on `models set` moves;
- the header of `skills/chantier/scripts/cli/src/chantier/board/griller.py`, which cites "AGENTS.md,
  the fourth exception".

The Coder searches for any other.

### 2. The size guard and the tests that follow

One new test, beside `test_the_cards_stay_within_their_totals` in
`skills/chantier/scripts/cli/tests/test_help_topics.py`. It reads the root `AGENTS.md` at the head
under test, not a copy, counts CRLF as LF, and fails over 500 lines or over 18,000 bytes. Its message
gives both figures and says: move text to `CONSTITUTION.md` or to a guideline in
`.agents/guidelines/`; never raise the limit.

The limit leaves room: the kept text is 15.3 KB today and 15.8 KB with CR-642's edits, and the new
bullet adds under 1 KB.

In the same `tests` folder, the tests that read `AGENTS.md`:

| Test | Change |
|---|---|
| `test_board_running_lane.py`, `test_watch_seatless.py` | They read their phrases from `CONSTITUTION.md`. |
| `test_board_read_key.py`, `test_command_names.py` | They check `CONSTITUTION.md` as well as `AGENTS.md`. |
| `test_card_homes.py` | `CONSTITUTION.md` joins `OTHER_PAGES`, the pages searched for the old `fallback` wording. The phrases it pins in `AGENTS.md` do not move. |
| `test_launch_modes.py`, `test_gate_refusals.py` | No change: their phrases stay in `AGENTS.md`. |

One more test holds that `chantier rules`, run on the shipped repository, does not list
`CONSTITUTION.md`.

### 3. The host row `start-driver`

In `skills/chantier/references/hosts/t3code.json`, the line on a Driver's first call (62-69k tokens
today) becomes, to this effect:

> Driver's first call in chantier's repo, 2026-12-10/12, before the shorter `AGENTS.md`: 69.9k
> tokens; no setting cuts it: `docs/proofs/t3code.md#start-driver`.

`test_host_rows.py` allows 160 characters a line and four lines a row. The row is full, so the line
is replaced, not added.

In `docs/proofs/t3code.md`, section `start-driver`, the 2026-12-04 figures stay, dated. The section
adds batch-35's figure with its dates, the same mark, the number of Drivers (35) and the script that
gives it (section 4). It still says what the host does not allow: no `delegate_task` setting removes
the host's own text, tools, skills or agents from a Driver's start.

A Driver's start loads the main checkout's `AGENTS.md`, so the figure with the shorter file exists
only after the merge. This PR writes neither that figure nor an estimate of it. The first small CR
after the next real batch's retro writes it in both files.

`REFERENCES_TOTAL` is nearly full on main (about 100 bytes left). This CR does not raise it: if the
new line is longer than the old one, the PR removes as much elsewhere in `references/`.

### 4. The baseline and its script

**The figures.** Batch-35's Claude Code transcripts, 2026-12-10 10:20 UTC to 2026-12-12 19:52 UTC,
in tokens:

| Role | Sessions | First call, average | Context, average per session | Context, average per call |
|---|---|---|---|---|
| CR Driver | 35 | 69,888 | 130,417 | 136,991 |
| Verifier | 88 | 31,127 | 70,202 | 89,902 |
| Inspector | 80 | 30,851 | 65,331 | 75,126 |
| Coder | 60 | 31,663 | 78,527 | 96,080 |

The two averages come from the same calls. The one per session is the reference for the retro: each
session counts once, however long it is. The one per call gives long sessions more weight; it is kept
because the first version of this specification used it under the wrong name.

**The method**, which the script follows and its README states:

- A session is one transcript file, subagents' files included. Its role is the one named by the line
  `chantier <role> for …` in its first user message. That line may not be the first: T3 Code puts a
  line of its own before it.
- A call is one assistant message of a Claude model, inside the window. A message written several
  times in the transcript (same message id) counts once, at its first record.
- A call's context is its input, cache read and cache write tokens, added.
- First call: the context of a session's first call, averaged over the role's sessions.
- Average per session: the mean of each session's calls, then the mean of those means.
- Average per call: the sum over all the role's calls, divided by their number.

**The script.** The Coder writes `experiments/context.py` in this CR's folder on the planning surface,
with a `README.md` giving the method and the command. It takes the transcripts' folder and the two
ends of the window as arguments, reads only, uses only the Python standard library, and prints the
table above. It holds no home path and no user name, and no transcript text is copied into the folder.
It is not shipped in the repository. `docs/proofs/t3code.md` names it by the CR's number and the
file's name, as the retro's report does later.

`experiments/roles.py` of CR-640 gives the same first call and the average per call, but not the
average per session.

### 5. Overlap with the other CRs of batch-36

None is a dependency. Whichever lands second rebases.

| CR | What it edits in common |
|---|---|
| CR-642 (surface slots) | `AGENTS.md`: the kept "no setup" bullet (the surface's `chantier.yaml`, `surface-slots.json` and its lock) and the moved text (the forge reader, the watchers, the journal's lines). Also the figures in `test_help_topics.py`. |
| CR-638 (timeline) | Its branch carries the same edits of `AGENTS.md` and of the figures as CR-642's. |
| CR-640 (`verify-once`) | `AGENTS.md`: the `brief` paragraph, which moves. Also `CONTRIBUTING.md` and `test_help_topics.py`. |
| CR-645 (free slots, queued) | `AGENTS.md`: the watcher, `next` and `retro draft` paragraphs, which move. Also the figures in `test_help_topics.py`. |

- If one of them lands first, this CR's rebase carries its edit: in `CONSTITUTION.md` for the moved
  text, in `AGENTS.md` for the kept text.
- If one lands after this CR, its rebase puts its edit of the moved text in `CONSTITUTION.md`. The PR
  says so, and the Driver's hand-back repeats it for the steering session.
- A conflict in the two removed bullets is never settled by dropping the other CR's words. "Nothing is
  lost" is checked against the base after the last rebase (see Evidence).

## Out of scope

- Part 2: the head block of the workers' notes, the Driver's reads by range, `status <cr>`, the
  `context:` line, `cr-path.md` and the worker cards. The `context:` column of
  `docs/agents-and-models.md` (lines 258 and 259) stays true until part 2 shortens that line, so it
  changes there.
- Which checks run and when (`verify-once`, CR-640), and the steering sessions' wakes.
- How a Driver is started, a native `Agent` Driver included.
- The Driver's CI reads (`gh pr checks`), filed apart.
- The host row's figure with the shorter `AGENTS.md`, written by a later small CR.
- Rewriting the rules that stay in `AGENTS.md`, or those that move.
- The planning surface's `AGENTS.md`, and those of the eval kit and of users' projects.

## Evidence

| What | Proof |
|---|---|
| `AGENTS.md` is short | The PR gives its lines and bytes before and after, as a command printed them (CRLF as LF). |
| The guard works | Its test passes at the head. The Verifier shows it fail on a scratch copy of the tree with `AGENTS.md` over 500 lines, and on one over 18,000 bytes, with the message of section 2. |
| Nothing is lost in the move | After the last rebase, the Verifier compares the two removed bullets, as they stand at the PR's base, with `CONSTITUTION.md` at the head: words only, line breaks ignored. It explains each difference (a heading, the index, the opening, a cross-reference). A later rebase that brings a change to those bullets repeats the check. |
| The kept rules are unchanged | The diff of `AGENTS.md` at the head shows only the removed bullets, the new one and the cross-references. |
| `CONSTITUTION.md` keeps its rank | The Verifier reads, in the new bullet and in the file's opening, that it is part of the project's rules with the same rank. |
| `CONSTITUTION.md` is not loaded at start | The test on `chantier rules` passes. |
| The pinned phrases follow | The tests of section 2's table pass. |
| The pointers follow | A search for `AGENTS.md` finds no text that sends there for a moved exception. |
| The host row is honest | The Verifier reads batch-35's figure, its dates and its mark in `t3code.json` and `docs/proofs/t3code.md`, and no figure for the shorter file. `test_host_rows.py` passes. |
| The baseline can be measured again | The Verifier runs `experiments/context.py` with the README's command on batch-35's window and gets the table of section 4. If the transcripts are no longer on the machine, it says so, and the claim is a known gap. |
| The cards do not grow | `test_the_cards_stay_within_their_totals` passes, with neither figure raised by this CR. |

Gates, as `AGENTS.md` says: `just check-changed <base>` for each worker; every `just check` and
`just eval-dry-run` job green at the PR's head; the long gate `just scenario`, since a file under the
cards' folder changes, with its Windows run before the PR is called ready to merge, owed by the CR
that `AGENTS.md` names for a stack.

After the merge, not a condition of it:

- **The batch's closing eval** (the frozen 5 CRs, on the owner's go): its whole audit passes, J6
  included. Its workspace is outside this repository, so it cannot see the shorter `AGENTS.md`.
- **The next real batch's retro** reports a Driver's first call, a Driver's average context per
  session and a worker's start context (the first call of the Verifier, Inspector and Coder), measured
  with `experiments/context.py`, against section 4's table. A smaller drop than expected is a retro
  point, not a failure.

## Open questions

None.
