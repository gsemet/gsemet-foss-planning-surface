# A mini status at each wake of the Chief of Staff

## Goal

At every wake of the Chief of Staff, the owner reads a short plain message in their own language instead of nothing or a bare "nothing to do". It says first whether anything needs them, what the Chief of Staff did at the wake, what each open ask really is, where each CR of the batch stands, and the spend. The full Progress report stays for "status?", a CR ready to merge and the end of a batch; the mini status does not replace it. Cards only: no CLI change.

## What changes, area by area

All paths are under `skills/chantier/references/`.

### 1. A new page, `topics/wake-status.md` (the one home of the rule and the shape)

A topic of about 1.5 KB, read by `help wake-status`, with the rule and the shape below. It is registered in `topics.json` as `wake-status`: `readings: ["topics/wake-status.md"]`, `roles: ["chief-of-staff"]`, `trigger: "a wake of yours: a watcher block, a scheduled check"`. It is also added to the readings of the `steering` topic, after `steering-reports-p2.md`, as that topic bundles the Chief of Staff's running-batch pages.

**When (answer 2).** At every wake of the Chief of Staff: each watcher event block (a streaming block closed by `... still watching`, or a plain watcher's end) and each scheduled check (the host's heartbeat wake in direct mode, the host's scheduled task of the `run-watcher` row on T3 Code), even with nothing to do. A wake that needs the owner's action says so first. It is not sent for: the owner's own message (answered as always), a host notice that the Foreman ended a turn (no line, no tool call, `topics/steering-reports-p1.md` stays true), or any wake of the Foreman, a Driver or another role. A wake that finds a CR ready to merge, or the batch at its end, is answered by the Progress or Completion report as before (`status-layout.md`), once: one message per wake, the report's **For you** saying first what the owner must do. The mini status is not added to it.

**How.** The wake's one tool call is `$CHANTIER status` (plain, read-only; in direct mode the heartbeat wake's own `status --refresh --batch <batch> --epoch <n>` is that call). The message is written from what `status` prints and from what the Chief of Staff did in this turn, and states no figure, round, step, time or cost the CLI did not print.

**Shape (answer 1), in the owner's language, no table, no icon, no code block:**
1. One first sentence: nothing needs the owner, or what does; and what the Chief of Staff did at the wake (for example, restarted the watcher). Only what it did in this turn; with nothing done, nothing is claimed. The watcher lines of `help watcher-events` that were told ("one line, no action") are said here, in a few words, not in a message of their own.
2. Each open ask in one sentence, saying what it really is (the owner's decision behind the CR's state, from `status`'s `ask` words and the CR's `handed back:` line), not the CLI's words. No open ask: this part is left out.
3. One line per CR the batch still holds (queued, working, waiting, ready, blocked; merged and dropped CRs are not listed): `CR-<n> <slug>`, a few words of subject, and its step in plain words, from what `status` prints: the round (`r2/3`, "last round, 3 of 3"), the `step:` word ("rebase", "coder r2", "checking the pushed code against its spec"), `waits for CR-<k>` ("queued behind CR-<k>"). A step `status` does not print is not guessed: the state is copied as printed.
4. One last line: the spend against the budget, copied as `status` prints it (`spent unknown`, `at least $x`, `none yet`, `budget none`), never an invented 0.

With no batch running or paused, the message is the first sentence alone (parts 2 to 4 have nothing to say).

The page names the full report as the answer to "status?" and says the mini status is not a report: no `status --refresh`, no cost tables, no delivery time.

### 2. `chief-of-staff.md`: one bullet

One sentence, a paragraph of its own just before the `Direct mode` paragraph: "At each wake of yours (a watcher block, a scheduled check) answer with the mini status, even with nothing to do (`help wake-status`)." The card carries it because it applies at every wake, not as a rare case, so `wake-status` is not added to the Rare-cases list.

### 3. The sentences that become false

- `status-layout.md`, intro ("The shape of a Progress report and of a Completion report ... a report in another shape is a defect"): add one sentence: a wake's mini status (`help wake-status`) is a third message with its own shape, not a report; this layout does not govern it.
- `topics/wakes-p2.md`: "A turn ends when `status` shows nothing you can act on." becomes "... A turn ends when `status` shows nothing you can act on; the Chief of Staff's wake ends with its mini status (`help wake-status`), the Foreman's with nothing more."
- `topics/watcher-events-p2.md`:
  - "Then one message, in the report format, of what was recorded and told." becomes "Then the mini status (`help wake-status`): what was recorded and told is its first sentence."
  - the `config changed on the board` line's "A `specifying.parallel` or role-key line: one line of a few words, no tool call, no action" becomes "...: a few words in the mini status's first sentence, no action"; the `tracker saw ...` and `surface pull brought` / `another session wrote` lines' "one line to the user, no tool call" become "said in the mini status's first sentence". The wake's `status` is the one tool call; "no action" and "record nothing" stay.
- `hosts/t3code.json`, `run-watcher` row, line "Its prompt runs `$CHANTIER status`, starts the watcher by this row on its `watch: not running` line, and deletes the task when no batch runs or is paused.": add "and answers with the mini status (`help wake-status`)". No other host row changes: Claude Code's and Copilot's rows describe the watcher's wake, which `wake-status` already covers; the heartbeat pages describe the Foreman's wake and stay.

Nothing else is touched: no CLI, no board, no `agents/` or `com.github.copilot/agents/` file, no `roles.yaml`, no `status` skill (`/chantier:status` keeps giving the full report).

## Decisions of `02-answers.md`

- Answer 1 (mini-status-Q1): the shape above, its four parts, spend `unknown` when not measured, never an invented 0.
- Answer 2 (mini-status-Q2): every wake, each watcher event and each scheduled check, even with nothing to do; a wake that needs the owner says so first.
- Answer 3 (mini-status-Q3): the full report unchanged, kept for "status?", a CR ready to merge and the end of a batch, with its table; the mini status does not replace it.
- Answer 4: grilled enough; destination the running batch, batch-33.
- Defaults for the night: an open point takes the default, noted below as taken for the owner; a card sentence only where an old one becomes false (area 3 lists them); tests parametrized in existing files; it goes after CR-521, as it touches the Chief of Staff's cards and the watcher and report pages that CR-516 to CR-521 rewrite (the batch's order records the dependency; the Coder rebases onto their result); a wake's mini status never states a figure the CLI did not print (in the page, area 1).

## Out of scope

- Any CLI change: no new command, flag or `status` field; a mini-status writer in the CLI would come only from a measured cost.
- The Foreman's wakes and heartbeat, a Driver's, the board, the live client, and the full Progress and Completion reports.
- A project's own wake rules (they rank above these cards).
- The `chantier:status` skill.

## Evidence

- `just check` passes on Linux, macOS and Windows. It already covers, with no new test file: every topic resolves on both hosts, every topic file has a topic, every topic a line names exists (`tests/test_help_topics.py`), and the card and name checks (`test_card_homes.py`, `test_card_names.py`, `test_plugin_files.py`).
- One new parametrized row in an existing test of those files (`test_help_topics.py`): `help wake-status` prints the page whole with no project, and `help --for chief-of-staff` lists `wake-status` while `help --for foreman` does not.
- A cards-only change: no `just eval-dry-run`, no long gate owed (AGENTS.md).
- The PR's Deliverables carry one real sample: the mini status the Chief of Staff writes from a real `$CHANTIER status` of a running batch, side by side with that output, so the reader checks every figure of the message against a printed one (a CR's `step:` and round, the `spent` word). Not a screenshot: the board pane is untouched.

## Questions for the Chief of Staff (each taken by default, for the owner, to confirm)

1. Taken: the direct-mode heartbeat wake, where the Chief of Staff is the Foreman, gets the mini status too, as "each scheduled check" says. It is a message every 15 to 55 minutes while a batch runs; a quiet one for direct mode is the owner's to ask.
2. Taken: at a wake that finds a CR ready to merge, the full Progress report is the one message, not the report plus a mini status.
3. Taken: the CR lines list the CRs the batch still holds; merged and dropped CRs are left out of the message (the full report lists them).
4. Taken: a plain `status` (no `--refresh`) at a watcher wake, so the spend is the last recorded one as `status` prints it, possibly old. If the owner wants a fresh spend at every wake, it is `status --refresh` and a cost computation each time.
5. Taken: with no batch running or paused, the message is the first sentence alone.
