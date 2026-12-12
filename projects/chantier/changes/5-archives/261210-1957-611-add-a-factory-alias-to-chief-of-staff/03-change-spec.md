# Add a factory alias to Chief of Staff

## Goal

The user wants one invocation, `/chief-of-staff factory`, that sets the Chief of Staff up for a
continuous flow of change requests: a Foreman steers, a batch is always open (opened empty and
paused when none exists), stack mode with `continuous-stack` delivery is the default, and each
CR the user calls grilled enough is offered to that open batch first, the user still choosing
its destination. The same invocation words also let the user name the next batch's mode
(`parallel`, `series`, `stack`, `continuous-stack`, `final-stack`) after `foreman`, `direct` or
`factory`, and the host shows these words as completion through the skill's `argument-hint`.
Every existing batch and approval safeguard stays (the request: "Preserve existing batch and
approval safeguards").

## What exists today (read, not changed by this CR unless said)

- `chantier open` with no CR opens the batch paused (`declare/opening.py`, "with no CR the batch
  is born paused"; `commands/opening.py`, `record_born_paused`); `--mode parallel|series|stack`,
  `--delivery continuous-stack|final` (continuous-stack is the stack default). `open` writes the
  batch's `brief.md`, which the Chief of Staff completes from the grill (`topics/foreman-start.md`).
- The end of a batch's last CR pauses the batch and keeps it open until `close`
  (`topics/batch-pause.md`); `order add --note <folder>` joins a CR to a paused batch and the next
  `take` sets it running.
- At each pause the Foreman writes the retro and then sends `final` (`references/foreman.md`,
  "End:"; `topics/retro.md`); the Chief of Staff reads it, offers it by route, then the close
  (`references/chief-of-staff.md`, "End:"; `topics/batch-pause.md`; `topics/batch-close.md`, which
  offers the close only after the retro critic handed back). `retro draft` covers the events
  since the pause before this one; `retro draft --since 0` covers every event of the batch
  (`commands/retro.py`, `_start`). The CLI's end-of-batch `next:` line says "the retro (with its
  critic), then offer the close" (`commands/endpause.py`).
- The invocation's first word `foreman` or `direct` forces the steering mode for the session
  (`skills/chief-of-staff/SKILL.md`, last paragraph; `topics/batch-plan-mode.md`, "Steering
  mode"); a batch keeps its steering until the user's word switches it (`batch-plan-mode.md`).
- The destination of a specified CR (`topics/where-cr-goes.md`, `topics/grill-options.md`, both
  served to the Chief of Staff and the Griller): asked at "grilled enough?", before the
  spec-writer starts; `A. Specify, for the next batch (3-ready) (recommended)`,
  `B. Specify, for the running batch <batch-id> (4-batch/1-pending/)`, `C. Back to the backlog`
  (no specification now), `D. Not yet`.
- No skill of the plugin has an `argument-hint` today.

This CR is a card and skill change; it needs no new CLI command or option.

## What changes

### 1. `skills/chief-of-staff/SKILL.md`

- Frontmatter: add `argument-hint: "[foreman|direct|factory] [parallel|series|stack|continuous-stack|final-stack]"`
  (factory-Q3: the stack choices named are `stack`, meaning continuous-stack, `final-stack` and
  `continuous-stack`). The frontmatter stays readable by the test helper `_front` of
  `skills/chantier/scripts/cli/tests/test_plugin_files.py` (one `key: value` per line). Copilot
  lists the same skill (`.github/plugin/plugin.json`); whether it reads `argument-hint` is
  unproved, and so is T3 Code's reading of it.
- The last paragraph (first word `foreman` or `direct`) gains `factory` and the second words:
  - First word `factory` (factory-Q1): Foreman mode for the session, plus the factory behaviour
    of `help factory` (below).
  - Words after `foreman`, `direct` or `factory` that are batch words set the next batch's mode
    and delivery (answers, "Factory behavior", third point): `parallel`, `series` and `stack` are
    batch modes; `continuous-stack` is `stack` with `continuous-stack` delivery; `stack` alone
    means `stack` with `continuous-stack` delivery (factory-Q3); `final-stack`, and `stack final`
    (factory-Q3, "Accepted as well"), mean `stack` with `final` delivery.
  - Only these spellings are batch words ("Settled by the Chief of Staff": `parallel` and
    `continuous-stack` only). `factor`, `paralell` and `continue-stack` are not accepted: like any
    other text after the first word, they stay the user's request, as today (`direct Run the
    campaign …` is `direct` plus a request).
  - `reload` keeps its present meaning and sets no mode; the factory mode of an open batch is
    read back from its `brief.md` (part 2, point 2), not from the reload's argument.
- The paragraph points at `help factory` for the rest, so the skill file stays short.

### 2. New help topic `factory` (`skills/chantier/references/topics/factory.md`, entry in `references/topics.json`, served to the Chief of Staff only)

It says, as rules for the Chief of Staff:

1. **Factory opening.** `/chief-of-staff factory` selects Foreman mode for the session. With no
   batch open (none running or paused), it opens an empty, paused batch: `open --mode stack`
   (with `--delivery continuous-stack`) by default, or the mode and delivery the batch words
   give, then starts its Foreman (answers, "For example": "`/chief-of-staff factory` starts a
   Foreman and, if no batch exists, opens an empty, paused batch with continuous-stack
   delivery"). Typing the command is the user's go for that opening and that Foreman
   (factory-Q7: « Oui »): no further yes is asked; the preflight of `help batch-plan` still runs
   first, all or nothing, and the plan (mode, delivery, steering, "no CR yet") is shown as a
   report, after the preflight, not as a question. A failed preflight condition opens nothing and
   is said as today. A host that cannot start a Foreman refuses as a forced `foreman` does
   (`batch-plan-mode.md`), never swapped silently to direct.
2. **The factory mark, in `brief.md`** (critic finding 3, settled: "the factory mode is written in
   the batch's `brief.md` and read back from it"). At a factory opening, and when the user makes
   an open batch a factory batch, the Chief of Staff writes one line in the batch's `brief.md`:
   `Factory: yes. The retro waits for the close.` A Chief of Staff that starts, reloads after a
   compaction, or takes the seat over reads `brief.md` and holds the factory mode while that line
   is there, with no `factory` word typed again. The user's word ends it ("no factory"): the
   Chief of Staff removes the line.
3. **A batch already open.** The open batch (running or paused) is the factory's current batch;
   nothing new is opened, and the factory line is added to its `brief.md`. Batch words on the
   invocation then apply to the next batch only (answers: "parameters for the next batch"); the
   open batch's mode or delivery changes only by `order mode` or `order delivery` on the user's
   word, as today.
   - **A batch steered direct** (critic finding 7, settled): it keeps its steering
     (`batch-plan-mode.md`: "A batch keeps its steering until the user's word switches it"); the
     Chief of Staff says so in one line and offers the switch to a Foreman (`help
     direct-mode-switch`). Until the switch, the factory rules below hold with the Chief of
     Staff doing the Foreman's part (the retro at the close included).
4. **Conflicting words** (answers: "resolve conflict reasonably following what the user wants"):
   a batch word overrides the factory default (`factory series` is a series batch, no
   continuous-stack); `final-stack` or `stack final` overrides the `continuous-stack` default.
5. **`foreman <mode words>`** (answers: "`/chief-of-staff foreman parallel` starts a foreman and
   note that the next batch will be started in parallel. The CoS recommends to start the batch in
   parallel in pause mode"): Foreman mode as today; the words are recorded as the next batch's
   mode; the Chief of Staff recommends opening that batch now, empty and paused, in that mode,
   and opens it (with the preflight and the Foreman start of `help foreman-start`) only on the
   user's yes. Unlike `factory`, this entry is not itself the go: it is today's `foreman`.
6. **`direct`** (answers: "`/chief-of-staff direct` just set the chief of staff role without
   start a foreman, it does not start a batch"): direct mode as today; batch words after it are
   recorded as the next batch's mode, nothing is opened.
7. **The destination ask in factory mode** (answers, "Factory behavior", fourth point;
   factory-Q6: « Au "assez grillé ?" », as today, before the specification). The "grilled
   enough?" ask, in factory mode, is:
   - `A. Specify, for the current batch <batch-id> (4-batch/1-pending/) (recommended)`
   - `B. Specify, for the next batch (3-ready)`
   - `C. Specify, then file in the backlog`, with the priority (P1, P2, P3 or P4) asked in the
     same tool call as a second question, the CR's present priority row marked as the
     recommended one ("Settled by the Chief of Staff": "the CR's current priority row is marked
     as the recommended one"; a CR from the inbox has no row: no priority is marked)
   - `D. Not yet`

   The recommended answer is never taken without the user's answer (request: "the current batch
   is the default, not an automatic answer"). Filing the CR back with no specification
   (today's `Back to the backlog`) stays reachable by the tool's free answer, and the text says
   so (factory-Q8: « Spécifier puis ranger »). Recorded at once in `02-answers.md`:
   `Destination: running batch batch-<n>.`, `Destination: next batch (3-ready).`,
   `Destination: backlog P<n>, specified.` (new; it differs in words from the board's
   `Destination: back to the backlog (board)`, which still means no `triage` and no `order`), or,
   on the free answer, `Destination: back to the backlog.` (nothing specified, nothing moved).
8. **Acting on it**, once the specification is final (`where-cr-goes.md`'s conditions,
   unchanged): current batch, `order add --note <folder>` at once and the order relayed to the
   Foreman, which takes it ("added promptly and the Foreman can take it"); next batch,
   `triage <folder> --ready`; backlog, `triage <folder> --priority P<n>` (which clears a
   running-batch mark). `order add` refused: `where-cr-goes.md`'s fallback, unchanged.
9. **An empty batch stays open, the retro waits for the close** (answers: "When the batch is
   empty, it pauses and stays open, awaiting another CR"; factory-Q4: « À la fermeture », one
   retro when the user closes the batch). When the last CR ends, the CLI pauses the batch as
   today (its `next:` line, unchanged, still names the retro: in a factory batch the card's rule
   prevails). At that pause the Foreman writes no retro and sends `final`; the Chief of Staff
   gives the Completion report with the cost to date, offers neither the retro nor the close, and
   the paused batch stays the current batch for the next CR.
10. **The close, on the user's word only.** When the user says to close the factory batch, the
    Chief of Staff sends `[chief-of-staff→foreman] retro <batch>` (a new line; the Foreman's card
    gains it, part 5); the Foreman writes the one retro of the batch from every event
    (`retro draft --since 0 --epoch <n>`, then its critic, as `help retro` says), in one section
    covering all the batch's CRs, and sends `final`; the Chief of Staff then offers the retro by
    route and the close, as `help batch-close` says, unchanged. In a direct-steered factory batch
    the Chief of Staff does the same itself.
11. **A batch closed during the session** (factory-Q5: « Il te demande »): after the close, the
    Chief of Staff asks whether to open a new empty, paused batch (with the session's batch words,
    else the factory default) or to stop the factory. A new batch is opened only on the yes;
    "stop" ends the factory mode for the session.
12. **The user overrides**: any word of the user (another destination, another mode, "close it",
    "no factory") prevails over these defaults, for that CR or for the session as the user says.

### 3. `skills/chantier/references/topics/batch-plan-mode.md`

- "Steering mode": the argument's first word is `foreman`, `direct` or `factory` (`factory` is
  Foreman mode plus `help factory`); the batch words after it answer the mode question of the
  next batch.
- "A stack batch: the plan says its delivery …": a batch word `final-stack` or `stack final` is
  the user's `final`.

### 4. `skills/chantier/references/topics/where-cr-goes.md` and `topics/grill-options.md`

One sentence each (critic finding 5, settled: "the factory ask is the Chief of Staff's only; the
Griller keeps today's"): in a Chief of Staff session in factory mode, the "grilled enough?" ask,
its options, its recommended answer and its record lines are `help factory`'s (point 7); a
Griller, and the Chief of Staff outside factory mode, keep today's ask (`Next batch`
recommended).

### 5. `skills/chantier/references/foreman.md` (critic finding 2, settled)

The "End:" rule gains: in a batch whose `brief.md` holds `Factory: yes`, write no retro at the
pause, send `final`; write the batch's one retro (`retro draft --since 0`, its critic) on
`[chief-of-staff→foreman] retro <batch>`, then send `final`. The orders the Chief of Staff relays
to a factory batch's Foreman say "the retro waits for the close" (part 2, point 2's line in
`brief.md` says it at the start). The agent files (`agents/`, `com.github.copilot/agents/`) are
not touched: the card holds the role's contract.

### 6. `skills/chantier/references/chief-of-staff.md`

`factory` added to the "Rare cases" list; the "End:" rule gains "(factory batch: no retro or
close offer at a pause; `help factory`)". Nothing else, so the Chief of Staff's brief grows by a
few words only. CR-601 (`4-batch/2-actives/601-the-owner-s-comment-on-an-issue-starts-a`) also
adds a line to this file: same-file CRs for the batch's plan.

### 7. Docs and host rows

- `README.md` lines 30, 48, 52, 59 and 322, `docs/use-cases.md` (27-28),
  `docs/use-cases-foreman.md` (12) and `docs/tutorial-claude-code.md` (73) name
  `factory` beside `foreman` and `direct`, with the batch words. Every README example is written
  in the prefixed form, `/chantier:chief-of-staff factory …` (line 322 is bare today): CR-606
  (`4-batch/1-pending/606-document-prefixed-and-unprefixed-skill-c`, same batch) rewrites these
  README lines and its test fails on a bare form in `README.md`; same-file CRs for the batch's
  plan.
- Host rows, the source of the proofs lines: `skills/chantier/references/hosts/claude-code.json`
  line 55 (`/chantier:chief-of-staff [foreman|direct]`) gains `factory` and the batch words;
  `hosts/copilot.json` line 54 ("how Copilot passes the arguments `foreman`, `direct` or `reload`
  is not known") names `factory`, the batch words and `argument-hint` among the unknown;
  `hosts/t3code.json`'s `skills` row (`untested`) gains one sentence: the arguments and
  `argument-hint` are unproved there. Then `docs/proofs/claude-code.md` line 28 and
  `docs/proofs/copilot.md` line 29 follow their rows: the argument's handling now covers the
  first word and the batch words, unproved until a session shows it; the `argument-hint`
  completion is unproved until seen on Claude Code, Copilot and T3 Code.

### 8. Tests (all under `skills/chantier/scripts/cli/tests/`)

- `test_plugin_files.py`: the chief-of-staff `SKILL.md` frontmatter holds the `argument-hint`
  line above, read from the shipped file at the head under test.
- `test_help_topics.py`: `factory` is a topic served to the Chief of Staff only, its file exists;
  `TOPIC_BYTES` gains a `factory` figure and the figures of the grown topics are set to their new
  sizes: `batch-plan-mode`, `where-cr-goes`, `grill-options`.
- The brief size figures (`test_brief.py`, the Chief of Staff's and the Foreman's, which grow with
  `chief-of-staff.md` and `foreman.md`) are set to the new sizes.
- No scenario change: the CLI is unchanged.

## Decisions of `02-answers.md`, each kept

- factory-Q1: the alias is `/chief-of-staff factory`, `factor` a typo → part 1, part 2 point 1.
- factory-Q2: `continuous-stack` is a stack that grows as CRs join, the user asked to merge as
  the mergeable stack grows → part 2 point 1 (the default delivery, already the CLI's
  `continuous-stack`, `topics/stack-final.md`).
- "Factory behavior": Foreman mode and the empty paused batch → point 1; stack mode with
  continuous-stack by default, the user may say otherwise → points 1, 4, 12; parameters `stack`,
  `parallel`, `series`, `continuous-stack` for the next batch → part 1, points 3, 5, 6; the
  destination ask with the current batch recommended → point 7; added promptly, the Foreman
  takes it → point 8; the empty batch pauses and stays open → point 9.
- `direct` starts no Foreman and no batch → point 6. `foreman parallel` → point 5.
- `argument-hint` for completion → part 1.
- Conflict resolution (`factory series`) → point 4.
- factory-Q3: the stack names `stack` (= continuous-stack), `final-stack`, `continuous-stack` in
  the hint, and `foreman stack final` accepted → part 1.
- factory-Q4: one retro at the close → points 9, 10, part 5.
- factory-Q5: a batch closed during the session, the Chief of Staff asks → point 11.
- factory-Q6: the destination asked at "grilled enough?" → point 7.
- factory-Q7: the invocation is the go, the plan a report → point 1.
- factory-Q8: "Backlog" is specify then file; unspecified filing by the free answer → point 7.
- Settled by the Chief of Staff: spellings `parallel` and `continuous-stack` only → part 1; the
  present priority row recommended → point 7.
- Settled from the critic: finding 2 → part 5 and point 10; finding 3 → point 2; finding 5 →
  part 4; finding 7 → point 3; findings 1, 8, 9, 10, 11 applied (below).

## Out of scope

- Any CLI change (no `--factory` flag, no factory state in `batch.json`, no change to the
  end-of-batch `next:` line): the factory mode lives in the batch's `brief.md`, read by the
  cards.
- The Griller skill's and the board Griller's destination asks (`griller-skill.md`,
  `griller.md`): unchanged (part 4).
- The pause mechanics, `order add`, `open`, `close`, `retro draft` and the merge asks of
  `continuous-stack` (`stack-asks.md`, `stack-final.md`): unchanged. The Foreman's card changes
  only by part 5.
- The agent files of both hosts: unchanged.
- Floor rules and the approval safeguards (preflight, merge words, release asks, the close's
  `--yes`): unchanged.

## Evidence

- `just check` green (the tests of part 8, link check of the cards, help topics).
- A read of `skills/chief-of-staff/SKILL.md` at the head under test shows the `argument-hint`
  line; `$CHANTIER help factory` prints the topic; `$CHANTIER help --for chief-of-staff` lists
  it and `$CHANTIER help --for griller` does not.
- A real-session trial, reported in the PR as untested until done, on the host the batch runs on
  (T3 Code for batch-35) and, when available, Claude Code: `/chantier:chief-of-staff factory` on
  a project with no open batch opens one paused, stack, continuous-stack, writes the factory line
  in `brief.md`, starts a Foreman, and shows the plan as a report; a CR then called grilled
  enough gets the factory ask with the current batch recommended; the `argument-hint` completion
  is seen or reported unproved per host.
