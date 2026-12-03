# Cut what agents read: help text and help round trips

Short name: `help-cut`. Destination: the running batch batch-33, one stack with the other seven
CRs of 2026-12-03, which ends with the cost eval (CR `cost-eval`). One CR, not split
(help-cut-Q9).

## Goal

The owner (help-cut-Q1): this much card text is not normal. The rework was meant to cut the cards
read at start and to use progressive disclosure and the CLI's tools to the full. It cut the cards
and briefs read by 60 to 70 %, then `help` gave it back: run 8 of `real-foreman` printed 858,000
characters of help in 297 help requests (run 7: 287,000 in 92 topic requests), and agents hit 68
CLI usage errors.

What an agent reads must go down, not move (help-cut-Q2). This CR:

1. shortens the most asked help topics to what the asking role needs;
2. has the CLI print the needed line at the moment it matters, instead of naming a topic;
3. lets `help` take the batch option and several topics in one call;
4. removes the usage errors that a form with one meaning causes;

and grows no role's start text.

## The measured baseline (cost study of 2026-12-03, run 8 at 58942c0)

- Help requests: 297 = 243 `help <topic>` requests + 54 `--help` calls. Five topics are 42 % of
  the topic requests, asked by almost every agent of their role: `session-shell` 31,
  `inspector-audit` 26, `verifier-description` 22, `pr-extras` 13, `verifier-review-box` 11.
- Their sizes today (bytes of the topic file, at 58942c0): `session-shell` 2,796;
  `inspector-audit` 1,130; `verifier-description` 1,334; `verifier-review-box` 464; `pr-extras`
  prints `pr-extras.md` 1,905 and `pr-images.md` 1,891.
- Usage errors: 68, most of them a `help` request carrying `--batch` (`help` is declared
  `NO_BATCH` in `declare/help.py`, so argparse refuses the option every batch command takes);
  `next` and `inbox` called without a required option.
- Cards plus help read: 0.68 M characters in run 7, 1.41 M in run 8.
- The figure "help requests" in this CR's targets counts both forms (`help …` and `--help`/`-h`),
  as the 297 does (help-cut-Q6).

## What changes

### A. The five topics, cut (`skills/chantier/references/topics/`, `topics.json`, the cards)

Each line of the five topics is kept only where its reader needs it. For every line cut from a
topic, exactly one of these holds (help-cut-Q3), and the PR lists it (section E):

- the CLI says it at the moment it matters (name the command and the line);
- a CLI refusal enforces it (name the refusal);
- it moves into a role's card, inside that role's brief figure (section C);
- it is removed, with why.

Per topic, the intended placement (the Coder may choose another placement that meets the same
rules, and says why in the PR):

- `session-shell` (17 roles, 31 asks). Its trigger, "a shell call that chains, assigns, waits,
  backgrounds or changes folder; a file write; a text for the forge; a step that is the user's",
  covers ordinary work, so nearly every agent asks it. Cut it so that an agent reads only the lines
  of its own kind: a worker (coder, conflict resolver, debugger, investigator, inspector, verifier,
  demo explorer, spec writer, spec critic, retro critic) reads no line that only a Driver or a
  steering session needs (the steering session's `cd` rule, `CHANTIER_ROOT`, the forge texts, the
  user's step, the merge `pending` wait). The split may be two topics or a shorter single one; the
  trigger of each names only what is rare for its readers. A rule every agent of a role needs on
  its first shell call goes in that role's card (C), not in a topic it must fetch.
- `inspector-audit` (inspector only, 26 asks: about every inspector). After the cut, its lines go
  into `references/inspector.md` in place of its `Rare cases` pointer, and the topic and its
  `topics.json` entry go, only if the inspector's brief figure does not rise overall and no check
  of the audit is lost (help-cut-Q7); otherwise it stays a topic, shorter, and the PR says why.
- `verifier-review-box` (verifier, 11 asks) and `verifier-description` (verifier, 22 asks): asked
  together on a description pass (the second points at the first). Merged into one shorter topic,
  so that a description pass costs one request. `verifier.md`'s pointer line names the merged topic
  once.
- `pr-extras` (Drivers and verifier, 13 asks). It prints `pr-extras.md` and `pr-images.md`
  (3,796 bytes). The verifier asks it for images only (`verifier-description.md`,
  `verifier-scratch.md`, `verifier-before-after.md` point at `help pr-extras` for the look of an
  image): those pointers name `pr-images` instead. The archive rules are said by the CLI where they
  apply: the `archive: in the PR at <path>` line of `take` and `handoff` (`commands/facts.py`) and
  `ship`'s `archive missing from the PR at <path>` say in one line what to write there; the topic
  keeps only the rare cases (a prototype above 1 MB or 10 MB, an ignored `.agents/changes/`, an
  image found after a move).

Every pointer to a removed or renamed topic, in the cards, the topics and the CLI's lines, is
updated (`test_every_help_pointer_of_the_cards_names_a_topic` and
`test_every_topic_a_line_names_exists` guard it).

Other topics may be cut in the same way when run 8's figures show them asked by most agents of a
role; this is not required.

The guard (help-cut-Q5, Q8): `skills/chantier/scripts/cli/tests/test_help_topics.py` holds one
figure for every topic of `topics.json`, its printed size in bytes at this CR's head, read from
the shipped files; a topic that grows past its figure fails the test, so no topic grows without
its figure changed in the same PR. A topic added later needs its figure to pass.

### B. The CLI says the line where it is needed

Where a CLI line or refusal names one of the five topics for a single rule, it prints that rule
instead (one line), and names the topic only for the rare case. Today no CLI line names the five
topics (the cards do); this applies to the archive lines of section A and to any line a cut moves
into the CLI. No command's output grows past its current line limit (`cli.py`'s `MAX_LINES`, or
its `FULL_OUTPUT` membership, unchanged).

### C. No role's start text grows (help-cut-Q2)

- `skills/chantier/scripts/cli/tests/test_brief_bytes.py`'s `BRIEF_BYTES` keeps every figure at or below its value at
  58942c0; the figures of the roles whose cards lose a pointer line or a long trigger go down to
  the new measure, rounded up to the next 100 as today.
- A topic moves into a brief (a card) only when the role's brief figure does not rise. The room
  comes from the card's own `Rare cases` line: its triggers are cut to what is rare once the
  topics are cut (the `session-shell` trigger alone is about 200 bytes, repeated whole in 12 cards).
- The host rows and the floor are not touched by this CR.

### D. `help`: the batch option, several topics, no usage error

`skills/chantier/scripts/cli/src/chantier/declare/help.py` and `commands/help.py`:

- `help` accepts `--batch <b>` and ignores it (it reads no batch), as `rules` accepts and ignores
  `--lease` (`registry.IGNORED_LEASE`); its `--help` text says so. It prints nothing more for it.
- `help <topic> [<topic> …]` prints each topic named, whole, in the order given, each under its
  own `topic <name>: …` header, a topic named twice printed once. One unknown name refuses the
  whole call, exit 2 (`EXIT_USAGE`), naming every unknown name with its near match, and prints no
  topic. A topic with `--for` stays refused.
- `help`'s output stays whole (`FULL_OUTPUT`).
- The brief's closing line (`brief.CLOSING`) and the cards' pointer lines may say that several
  topics go in one call, only within section C's figures.

The rule for every usage-error form:

- a form that can mean only one thing is accepted, rewritten before parsing in
  `near_misses.normalize` (`skills/chantier/scripts/cli/src/chantier/near_misses.py`) or accepted
  by the command, as the existing near misses are;
- a form with more than one meaning keeps its refusal, and the refusal prints the exact form to
  run, filled with what the CLI knows; it never prints the batch's current `--epoch` number to a
  caller that did not give it (the stale-Foreman check of `core/batch.require_epoch` and
  `check_epoch` stays a refusal);
- the line that led the agent to the form (a card, a brief's facts, a `next:` line) gives the
  full form that runs.

Run 8's forms (help-cut-Q9), read again for this specification from the run's transcripts
(`~/.claude/projects/<run 8's workspace folder>`, every session and subagent), counted per error
line printed, so a compound shell call that ran several `help … --batch` counts each; the cost
study's 68 counts per call. Lines from the eval operator's own scripts and from git are left out.

| Form | Count | Printed today | What becomes of it |
| --- | --- | --- | --- |
| `help <topic> --batch <b>` (alone, or several in one shell call; Drivers, verifiers, inspectors, conflict resolvers, coders, the Foreman) | 78 | `chantier: error: unrecognized arguments: --batch batch-01` | accepted and ignored (above); the error is gone |
| `next stack --lease <n>` (the form `references/stack-driver.md` gives, first line) | 4 | `error: unknown CR stack in batch batch-01` | one meaning: the card names a form that runs. Either `next stack --lease <n>` is accepted and prints the stack unit's next step, or the card's line gives the form the CLI already runs for a stack driver; the Coder chooses and the PR says which; a test runs the card's form |
| `next --lease <n>` without the CR | 2 | `error: next --lease <n> needs the CR: next <cr> --lease <n>` | kept refusal (it already prints the form); the line that led there gives `next <cr> --lease <n>` |
| `inbox` without `--epoch` (the Foreman) | 3 | `error: inbox --epoch <n>: the steering session's command; <n> is your number as Foreman …` | kept refusal (stale-Foreman check); the Foreman's card or brief facts give `inbox --epoch <n>` in full |
| `msg steering …` without `--lease` | 1 | `error: msg CR-<n> needs --lease <n> (the number take printed); …` | kept refusal (it prints the form); the Driver's line that names `msg` gives `--lease <n>` |
| `help <name>` of no topic (`foreman-start-checks`, `cost-and-budget`, `topics`, `foreman-claim`, `restack`) | 5 | `error: no topic <name>; did you mean …; help lists them all` | kept refusal with its near match; `help topics` has one meaning and runs as `help` (the list) |
| `claim --help` (no such command) | 1 | `chantier: error: argument <command>: invalid choice: 'claim' …` | kept refusal (several meanings: `take`, `lease`, `foreman`) |

Not usage errors, left as they are: the rails' refusals (`claim lost` 4, `ship`'s `branch not based
on` 3, `no running batch; paused` 1, `unknown batch` 1).

`--help` calls in run 8, by command, read the same way (44 found; the study counts 54 with the
forms this read does not match): `verdict` 4, `inbox` 4, `handoff` 3, `gate` 3, `next` 3, `ship`
3, `stack` 3, `forge-stack` 3, `msg` 3, `foreman` 2, `note` 2, and one each for `claim`, `brief`,
`lease`, `asks`, `judge`, `order`, `agents`, `pause`, `retro`, `seat`, `open`. For each command
asked twice or more: the line that leads its role to it (card, brief facts or `next:` line) gives
its full form, inside section C's figures. The PR gives these counts again at its head if the
kit's count (section F) reads them otherwise.

### E. What the PR carries

- A table, in the PR's Deliverables and in the CR's archive (`work/` is not published: the table
  goes in `delivery.md` or an evidence file): each line cut from a topic, and where it went (CLI
  line, CLI refusal, card) or why it was removed (help-cut-Q3). No rule is dropped without a row.
- The bytes of each of the five topics before and after, and of each brief figure changed.
- The usage-error forms of run 8 (section D's table) and what became of each.

### F. The eval kit counts the new forms (`evals/kit/behaviour.py`)

`on_tool_use` counts a `help` call with several topics as one help request and counts each topic
it names under its own name (today only the first word after `help` is counted). A `help` call
carrying `--batch` counts as a help request, not a usage error. The cost scorecard of CR
`cost-eval` reads these counts (cost-eval-Q5). This change owes `just eval-dry-run`.

## Decisions (`02-answers.md`)

- help-cut-Q1 (owner): fewer cards read at start, progressive disclosure and the CLI's tools used
  to the full: sections A, B and D.
- help-cut-Q2: what an agent reads goes down, not move; no role's start text grows; a topic goes
  into a brief only if the role's start text still does not grow: section C, and the targets
  below.
- help-cut-Q3: no rule dropped silently; each cut line is said by the CLI, enforced by a refusal,
  or listed as removed with why: sections A and E.
- help-cut-Q4: the targets are measured by the cost eval on its 5 CRs; its audit and judge must
  not get worse: section "Evidence".
- help-cut-Q5 and Q8: a test holds every topic's size at this CR's head as its cap: section A's
  guard.
- help-cut-Q6: "help requests" counts `help` and `--help` calls together: the baseline and the
  targets.
- help-cut-Q7: `inspector-audit` moves into the inspector's card only if that card's start text
  does not grow overall and no check of the audit is lost: section A.
- help-cut-Q9: one CR, not split; run 8's usage-error forms listed here with their counts and
  fates: section D's table.
- Spec critic: yes (role contracts and CLI behaviour across all roles).
- Destination: the running batch batch-33, one stack with the other seven CRs of 2026-12-03,
  ending with the cost eval (the owner: « Non ferme pas le batch. »).

## Out of scope

- The agents' effort setting (CR `set-each-role-s-effort-in-the-config-dri`).
- The Driver's bookkeeping calls, `note`, `phase`, `lease` (CR
  `fold-a-driver-s-note-phase-and-lease-cal`).
- The host prefix of a Driver thread, workers started as threads
  (`start-drivers-with-less-host-text-on-t3-`, `never-start-a-worker-as-a-full-thread`).
- Fewer verifier or inspector passes, the partial-merge path, the Foreman's context.
- The cost eval and its scorecard themselves (CR `cost-eval`), but for section F's counting.
- The host rows and the floor's text.

## Evidence

In the PR, at its head:

- `skills/chantier/scripts/cli/tests/test_help_topics.py`:
  - `help a b` prints `a` then `b`, each whole under its header; `help a a` prints `a` once;
    `help a nope` exits 2, names `nope` (with its near match when one exists) and prints no topic;
    `help a --for coder` stays refused; `help topics` prints what `help` prints.
  - `help --batch batch-4 <topic>` exits 0 with the same output as `help <topic>`.
  - The guard of section A: a figure for every topic of `topics.json`, read from the shipped files
    at the head under test, each topic at or below its figure; for the topics this CR cuts, each
    figure below its 58942c0 value given in the baseline (the merged verifier topic below
    1,334 + 464).
  - The verifier's cards and topics name `pr-images`, not `pr-extras`, for the look of an image.
- The form `references/stack-driver.md` gives for `next` runs (exit 0) on a stack batch with a
  stack lease (section D's table).
- `skills/chantier/scripts/cli/tests/test_brief_bytes.py`: no figure of `BRIEF_BYTES` raised against 58942c0 (the diff shows
  only equal or lower values); the test reads the briefs built from the shipped cards.
- The existing pointer tests (`test_every_help_pointer_of_the_cards_names_a_topic`,
  `test_every_topic_a_line_names_exists`) pass with the removed and merged topics.
- A test per accepted usage-error form of section D (the form runs as its canonical one), and per
  kept refusal (it prints the form to run).
- `evals/kit/`: a test or the dry run shows a multi-topic `help` counted as one request and each
  topic counted; `just eval-dry-run` passes.
- `just check` passes; `just scenario` passes (CLI and cards change).
- Section E's table in the PR and in the archive.

At the batch's end, by the cost eval (`real-foreman`, stack, the 5 frozen CRs, CR `cost-eval`),
against run 8 (help-cut-Q4); a missed target is reported, it does not by itself fail the run
(cost-eval-Q5):

- help requests (`help …` and `--help`) under 60 (run 8: 297);
- CLI usage errors under 10 (run 8: 68);
- help and card characters read below run 7's 0.68 M;
- no role's first call carries more tokens than in run 8;
- the run's audit and judge no worse than run 8's.
