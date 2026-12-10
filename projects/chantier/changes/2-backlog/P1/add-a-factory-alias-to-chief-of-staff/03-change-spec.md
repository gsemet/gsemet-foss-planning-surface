# Add a factory alias to Chief of Staff

## Goal

The user wants one invocation, `/chief-of-staff factory`, that sets the Chief of Staff up for a
continuous flow of change requests: a Foreman steers, a batch is always open (opened empty and
paused when none exists), stack mode with `continuous-stack` delivery is the default, and each
CR that finishes its specification is offered to that open batch first, the user still choosing
its destination. The same invocation words also let the user name the next batch's mode
(`parallel`, `series`, `stack`, `continuous-stack`, `final-stack`) after `foreman`, `direct` or
`factory`, and the host shows these words as completion through the skill's `argument-hint`.
Every existing batch and approval safeguard stays (the request: "Preserve existing batch and
approval safeguards").

## What exists today (read, not changed by this CR unless said)

- `chantier open` with no CR opens the batch paused (`declare/opening.py`, "with no CR the batch
  is born paused"; `commands/opening.py`, `record_born_paused`); `--mode parallel|series|stack`,
  `--delivery continuous-stack|final` (continuous-stack is the stack default).
- The end of a batch's last CR already pauses the batch and keeps it open until `close`
  (`topics/batch-pause.md`); `order add --note <folder>` joins a CR to a paused batch and the next
  `take` sets it running.
- The invocation's first word `foreman` or `direct` forces the steering mode for the session
  (`skills/chief-of-staff/SKILL.md`, last paragraph; `topics/batch-plan-mode.md`, "Steering
  mode").
- The destination of a specified CR (`topics/where-cr-goes.md`, `topics/grill-options.md`):
  `A. Next batch (3-ready) (recommended)`, `B. Running batch <batch-id>`, plus "Back to the
  backlog" and "Not yet" in the "grilled enough?" ask.
- No skill of the plugin has an `argument-hint` today.

This CR is a card and skill change; it needs no new CLI command or option.

## What changes

### 1. `skills/chief-of-staff/SKILL.md`

- Frontmatter: add `argument-hint: "[foreman|direct|factory] [parallel|series|stack|continuous-stack|final-stack]"`
  (factory-Q3: the stack choices named are `stack`, meaning continuous-stack, `final-stack` and
  `continuous-stack`). The frontmatter stays readable by the test helper `_front` of
  `tests/test_plugin_files.py` (one `key: value` per line) and by Copilot, which lists the same
  skill (`.github/plugin/plugin.json`).
- The last paragraph (first word `foreman` or `direct`) gains `factory` and the second words:
  - First word `factory` (factory-Q1): Foreman mode for the session, plus the factory behaviour
    of `help factory` (below). The word `factor` is not accepted (factory-Q1: a typo).
  - Words after `foreman`, `direct` or `factory` that are batch words set the next batch's mode
    and delivery (answers, "Factory behavior", third point): `parallel`, `series` and `stack` are
    batch modes; `continuous-stack` is `stack` with `continuous-stack` delivery; `stack` alone
    means `stack` with `continuous-stack` delivery (factory-Q3); `final-stack`, and `stack final`
    (factory-Q3, "Accepted as well"), mean `stack` with `final` delivery.
  - Any other text after the first word stays the user's request, as today (`direct Run the
    campaign …` is `direct` plus a request).
  - `reload` keeps its present meaning and sets no mode.
- The paragraph points at `help factory` for the rest, so the skill file stays short.

### 2. New help topic `factory` (`skills/chantier/references/topics/factory.md`, entry in `references/topics.json`, served to the Chief of Staff)

It says, as rules for the Chief of Staff:

1. **Factory opening.** `/chief-of-staff factory` selects Foreman mode for the session. With no
   batch open (none running or paused), it opens an empty, paused batch: `open --mode stack`
   (with `--delivery continuous-stack`) by default, or the mode and delivery the batch words
   give, then starts its Foreman (answers, "For example": "`/chief-of-staff factory` starts a
   Foreman and, if no batch exists, opens an empty, paused batch with continuous-stack
   delivery"). The invocation is the user's go for that opening; the preflight of
   `help batch-plan` still runs first, all or nothing, and the plan is shown in one block (mode,
   delivery, steering, "no CR yet"), with no mode question when the words or the factory default
   answer it (`batch-plan-mode.md`: "A word the user gave earlier answers the question"). A
   failed preflight condition opens nothing and is said as today. A host that cannot start a
   Foreman refuses as a forced `foreman` does (`batch-plan-mode.md`), never swapped silently to
   direct.
2. **A batch already open.** The open batch (running or paused) is the factory's current batch;
   nothing new is opened. Batch words on the invocation then apply to the next batch only
   (answers: "parameters for the next batch"); the open batch's mode or delivery changes only by
   `order mode` or `order delivery` on the user's word, as today.
3. **Conflicting words** (answers: "resolve conflict reasonably following what the user wants"):
   a batch word overrides the factory default (`factory series` is a series batch, no
   continuous-stack); `final-stack` or `stack final` overrides the `continuous-stack` default.
4. **`foreman <mode words>`** (answers: "`/chief-of-staff foreman parallel` starts a foreman and
   note that the next batch will be started in parallel. The CoS recommends to start the batch in
   parallel in pause mode"): Foreman mode as today; the words are recorded as the next batch's
   mode; the Chief of Staff recommends opening that batch now, empty and paused, in that mode,
   and opens it (with the preflight and the Foreman start of `help foreman-start`) only on the
   user's yes.
5. **`direct`** (answers: "`/chief-of-staff direct` just set the chief of staff role without
   start a foreman, it does not start a batch"): direct mode as today; batch words after it are
   recorded as the next batch's mode, nothing is opened.
6. **The destination ask in factory mode** (answers, "Factory behavior", fourth point): the user
   is asked whether the CR goes to the current batch, the next batch, or the backlog at P1, P2,
   P3 or P4. `A. Current batch <batch-id> (4-batch/1-pending/) (recommended)`,
   `B. Next batch (3-ready)`, `C. Backlog`, with the priority (P1, P2, P3 or P4) asked in the
   same tool call as a second question; the recommended answer is never taken without the user's
   answer (request: "the current batch is the default, not an automatic answer"). When the ask
   is also the "grilled enough?" ask, `Not yet` stays its fourth option. Recorded as today:
   `Destination: running batch batch-<n>.`, `Destination: next batch (3-ready).`, or a new form
   `Destination: backlog P<n>.`
7. **Acting on it**, once the specification is final (`where-cr-goes.md`'s conditions, unchanged):
   current batch, `order add --note <folder>` at once and the order relayed to the Foreman, which
   takes it ("added promptly and the Foreman can take it"); next batch, `triage <folder> --ready`;
   backlog, `triage <folder> --priority P<n>` (which clears a running-batch mark). `order add`
   refused: `where-cr-goes.md`'s fallback, unchanged.
8. **An empty batch stays open** (answers: "When the batch is empty, it pauses and stays open,
   awaiting another CR"): when the last CR ends, the CLI pauses the batch as today; in factory
   mode the Chief of Staff gives the Completion report at the Foreman's `final` but does not offer
   the close: the paused batch stays the current batch for the next CR, and `close` runs only on
   the user's own word (then `help batch-close`, unchanged).
9. **The user overrides**: any word of the user (another destination, another mode, "close it",
   "no factory") prevails over these defaults, for that CR or for the session as the user says.

### 3. `skills/chantier/references/topics/batch-plan-mode.md`

- "Steering mode": the argument's first word is `foreman`, `direct` or `factory` (`factory` is
  Foreman mode plus `help factory`); the batch words after it answer the mode question of the
  next batch.
- "A stack batch: the plan says its delivery …": a batch word `final-stack` or `stack final` is the
  user's `final`.

### 4. `skills/chantier/references/topics/where-cr-goes.md` and `topics/grill-options.md`

One sentence each: in factory mode the ask, its options, its recommended answer and the backlog
destination are `help factory`'s (point 6), and its record lines include `Destination: backlog
P<n>.`; outside factory mode nothing changes (`Next batch` stays recommended).

### 5. `skills/chantier/references/chief-of-staff.md`

`factory` added to the "Rare cases" list; the "End:" rule gains "(factory mode: no close offer,
`help factory`)". Nothing else, so the Chief of Staff's brief grows by a few words only.

### 6. Docs

`README.md` (lines near 52, 59 and 322), `docs/use-cases.md` (27-28) and
`docs/use-cases-foreman.md` (12) name `/chantier:chief-of-staff factory` beside `foreman` and
`direct`, with the batch words. `docs/proofs/claude-code.md` (line 28): the argument's handling
now covers the first word and the batch words, unproved until a session shows it; the
`argument-hint` completion is unproved until seen on Claude Code and on Copilot.

### 7. Tests

- `tests/test_plugin_files.py`: the chief-of-staff `SKILL.md` frontmatter holds the
  `argument-hint` line above, read from the shipped file at the head under test.
- `tests/test_help_topics.py` (or its present home for topic data): `factory` is a topic served
  to the Chief of Staff, its file exists.
- The brief and card size figures that `tests/test_brief.py` and the help-page tests hold are
  set to the new sizes if they move (the latest commit `511b6e37` shows such figures are kept).
- No scenario change: the CLI is unchanged.

## Decisions of `02-answers.md`, each kept

- factory-Q1: the alias is `/chief-of-staff factory` → part 1, part 2 point 1.
- factory-Q2: `continuous-stack` is a stack that grows as CRs join, the user asked to merge as
  the mergeable stack grows → part 2 point 1 (the default delivery, already the CLI's
  `continuous-stack`, `topics/stack-final.md`).
- "Factory behavior": Foreman mode and the empty paused batch → point 1; stack mode with
  continuous-stack by default, the user may say otherwise → points 1, 3, 9; parameters `stack`,
  `parallel`, `series`, `continuous-stack` for the next batch → part 1, points 2, 4, 5; the
  destination ask with the current batch recommended → point 6; added promptly, the Foreman
  takes it → point 7; the empty batch pauses and stays open → point 8.
- `direct` starts no Foreman and no batch → point 5. `foreman parallel` → point 4.
- `argument-hint` for completion → part 1.
- Conflict resolution (`factory series`) → point 3.
- factory-Q3: the stack names `stack` (= continuous-stack), `final-stack`, `continuous-stack` in
  the hint, and `foreman stack final` accepted → part 1.

## Out of scope

- Any CLI change (no `--factory` flag, no recorded factory state in `batch.json`): the session
  holds the factory mode, as it holds a forced `foreman` or `direct` today.
- The Griller skill's and the board Griller's destination asks (`griller-skill.md`,
  `griller.md`): unchanged; factory is the Chief of Staff session's mode.
- The Foreman's card, the pause mechanics, `order add`, `open`, `close` and the merge asks of
  `continuous-stack` (`stack-asks.md`, `stack-final.md`): unchanged.
- Floor rules and the approval safeguards (go, preflight, merge words, release asks): unchanged.

## Evidence

- `just check` green (structure tests above, link check of the cards, help topics).
- A read of `skills/chief-of-staff/SKILL.md` at the head under test shows the `argument-hint`
  line; `$CHANTIER help factory` prints the topic; `$CHANTIER help --for chief-of-staff` lists it.
- A real-session trial, reported in the PR as untested until done: `/chantier:chief-of-staff
  factory` on a project with no open batch opens one paused, stack, continuous-stack, starts a
  Foreman, and shows the plan; a CR then specified gets the destination ask with the current
  batch recommended.

## Questions for the Chief of Staff

1. **When is the destination asked?** The answers say "at the end of each specification". Today
   the destination is the answer to "grilled enough?", asked before the spec-writer starts, and
   acted on once the specification is final. In factory mode, is it still asked at "grilled
   enough?" (the spec above's point 6, "When the ask is also the 'grilled enough?' ask"), or
   after the specification is final, as a separate ask?
2. **The retro at each pause.** In factory mode the batch may empty and pause many times. Today
   the Foreman writes `4-batch/retro.md` after each pause and sends `final`; `retro draft --write`
   appends only when the file has no draft section. Does the Foreman write a retro at each pause,
   only at the close, or never in factory mode?
3. **A batch closed during a factory session.** After the user closes the batch, does the factory
   open a new empty paused batch at once (with the same mode words), wait for the next invocation,
   or ask?
4. **Spellings.** The answers' hint lines spell `paralell` and `continue-stack`; the spec above
   uses `parallel` and `continuous-stack` (factory-Q3's text, and factory-Q1's precedent that
   `factor` was a typo). Should `paralell` and `continue-stack` be accepted as well, or not?
5. **The backlog priority question.** Point 6 asks the priority in a second question of the same
   tool call, with no recommended priority. Should the CR's present priority (its `2-backlog/P<n>`
   row before the grill) be marked as recommended?
