# Review watcher: stream changes when the agent has a monitor tool

Short name: `watcher`. Product revision read: `9e20055e` (main).

## Goal, in the owner's terms

The review watcher must work with every coding agent according to the tools the agent actually
has, not the name of its host:

- When the agent has a tool that wakes it on **each output line** of a running command (Claude
  Code's `Monitor` is one), the watcher keeps running and prints each change as it happens: the
  **stream wait**.
- When it has none, the watcher stays as today: it reports one change and ends, the agent acts
  and starts it again, and the next wait compares with what was last reported, so no change is
  lost: the **one-shot wait**, always run as a blocking shell call (Q13).
- A saved comment reaches the agent sooner: the quiet delay goes from 10 s to 3 s.

Vocabulary (F7): the two waits are called "stream wait" and "one-shot wait" everywhere (this
specification, the SwRS text, the skill). The word "form" stays reserved for the chat and inline
forms of the review (SwRS-MDOKFSTUDIO-REVIEW-234, StRS-MDOKFSTUDIO-REVIEW-019).

## Decisions of `02-answers.md`, carried into this specification

| Answer | Decision | Where it lands |
| --- | --- | --- |
| Q1 | A `--stream` option in `watch.py`. The skill picks it when the agent has a tool that wakes it on each output line, otherwise the one-shot wait. | §1, §2 |
| Q2, replaced by Q13 | No background wait: without a per-line monitoring tool, the one-shot wait is always a blocking shell call. | §2, Out of scope |
| Q3 | Quiet delay 3 s by default (10 s today). | §1, §4 |
| Q4 | The late wake of the reported session came from the tool used, which wakes the agent only at the end of the command; no watcher defect to fix there. Copilot has, for now, no equivalent of Claude Code's `Monitor`, so on Copilot the skill takes the one-shot wait. | §2, Out of scope |
| Q6, refined by Q10 | Stream wait with no change: no timeout by default, it runs until the limit of the monitoring tool; `--timeout` applies when passed with `--stream`. | §1, §2, §3 |
| Q12 | A `--timeout` passed with `--stream` counts from the start, then again from each report. | §1, §3 |
| Q7, confirmed by Q11 | No end-of-report line or other marker. The skill says a report may come in several notifications and a new report starts at a `changed:` or `deleted:` line. | §1, §2 |
| Q8 | No manual Copilot run required for the pull request; the one-shot wait is covered by tests. | Evidence |
| Q9, step 2 removed by Q13 | Order of choice, by the agent's own tools: 1. a Monitor-like tool that notifies per line, stream wait; 2. otherwise a blocking shell call, one-shot wait. | §2 |
| Q14 | With `--stream`, the refusal line is also printed on stdout, so it reaches the agent as an event. | §1, §3, §4 |
| F3 (second critic) | Each file's part of a report starts at a `changed:` or `deleted:` line, and one report may hold several. Stated in the spec, SwRS-232 and the skill. | §1, §2, §4 |
| F4 (first critic) | When leaving (steps 4 and 7), the agent stops the stream with the tool's own stop. | §2 |
| F4 (second critic) | SwRS-234's normative text and description gain the same clause as its S1. | §4 |
| F5 (first critic) | Whenever the stream ends without the agent stopping it, the agent starts it again without `--fresh`; exit code 2 stops the review. | §2 |
| F5 (second critic) | SwRS-234 (text and S1) and the skill-text test also require the order of choice, the restart without `--fresh` and the stop on leaving. | §3, §4 |
| F6 | SwRS-MDOKFSTUDIO-REVIEW-232 states the 3 s default; the default-delay test points at a named scenario. | §3, §4 |
| F7 | "Stream wait" and "one-shot wait", never "forms", for the two waits. | All |
| Destination | Running batch batch-14. | — |
| Spec critic | Yes (the behaviour depends on what each agent host really does). | — |

## Today, in the code

- `skills/review/scripts/watch.py` (SwRS-MDOKFSTUDIO-REVIEW-232) is one-shot: `run()` loads each
  file's baseline from the state folder (`state_file`, SHA-256 of the resolved path; `--fresh`
  takes the current content), polls every `--interval`, and once a file differs from its baseline
  and nothing changed for `--delay` it calls `report()`, writes the reported content of every file
  as its state entry (`write_atomic`; a deleted file's entry is removed) and returns `CHANGED` (0).
  `report()` prints, per file that differs, `changed: <path>` and the unified diff, or
  `deleted: <path>`. `--timeout` (540 s) ends it with `no change in <n> s` and `TIMED_OUT` (3).
  An unreadable file at start prints `watch: cannot read <name>: <reason>` on stderr only and
  returns `REFUSED` (2). Ctrl+C gives 130 with the state unchanged. Defaults in `parse()`:
  `--delay 10.0`, `--timeout 540.0`, `--interval 1.0`. Output goes through `print()` with no
  explicit flush (block-buffered when stdout is a pipe, which is harmless today because the
  process exits right after the report).
- `skills/review/SKILL.md` (SwRS-MDOKFSTUDIO-REVIEW-234), step 2 "Wait", tells the agent to run
  the watcher as a blocking shell call and names no monitoring tool; step 4 (default mode) and
  step 7 "Leave" end the review. The file has 87 lines (limit 160).
- `test/build/test_review_skill.py` runs the shipped scripts with short timings (`FAST`, `SLOW`)
  and a state folder of the test; it runs in `just release-tests` (part of `just check`). Every
  watcher test passes `--delay`, so none relies on the 10 s default.
- What a monitor tool does, read from Claude Code's `Monitor` tool definition (the one known host
  with such a tool): each stdout line of the command is an event delivered to the agent while it
  keeps working; lines within 200 ms are batched into one notification; only stdout is the event
  stream (stderr is not); every stage must flush per line or events sit unseen; a monitor that
  emits too many events is stopped; every monitor expires after its `timeout_ms` (default 5 min,
  at most 30 min), is killed, and the agent is told and may re-arm it.

## What changes

### 1. The watcher `skills/review/scripts/watch.py`

- **Delay (Q3).** The default of `--delay` becomes `3` seconds. The usage line and docstring
  follow.
- **`--stream` (Q1).** A new flag. Without it, behaviour is exactly today's one-shot wait (one
  report, exit 0; timeout, exit 3; refusal on stderr, exit 2), apart from the new delay.
- **Refusal (Q14).** With `--stream`, the start is unchanged (same refusal of an unreadable file
  before any wait, exit 2, state folder unchanged; same baseline from the state folder or
  `--fresh`), except that the refusal line `watch: cannot read <name>: <reason>` is printed on
  stdout as well as on stderr, and flushed, so a monitor tool delivers it as an event.
- **Each quiet change** in the stream wait (a file differs from its baseline and no watched file
  changed for `--delay`):
  - it prints the same report as the one-shot wait, and **flushes stdout** at once, so a monitor
    tool sees the report without waiting for the process to end;
  - it writes the reported content of every watched file as its state entry, exactly as the
    one-shot wait does before exiting (a deleted file's entry is removed);
  - it takes the reported content as the new baseline of each file (a deleted file has no
    baseline, so its re-creation is reported against empty content), and keeps watching.
  - So, when the stream is killed at any moment (a monitor expiring, the agent stopping it), the
    state holds what was last reported, and the next run without `--fresh` reports any change
    saved since, as today between two one-shot waits.
- **Shape of a report (F3, Q7, Q11).** In both waits, each file's part of a report starts at a
  `changed: <path>` or `deleted: <path>` line, and one report may hold several such parts. A
  stream report is exactly the one-shot report: no end-of-report line or other marker is added.
- A touch, or a change reverted to the baseline, prints nothing in the stream wait either.
- **Timeout in the stream wait (Q6, Q10, Q12).** With `--stream` and no `--timeout` passed, there
  is no timeout: with no change the stream never exits by itself and never prints
  `no change in <n> s`; it runs until the monitoring tool's own limit ends it (or the agent stops
  it). With `--stream` and `--timeout <n>` passed, the timeout applies: the stream ends with
  `no change in <n> s` on stdout and exit code 3 (`TIMED_OUT`), the state as last written. The
  timeout clock starts with the process and starts again after each report, so the stream ends
  after `<n>` s with no report. Without `--stream`, `--timeout` keeps its default of 540 s. The
  usage line and docstring say all of this.
- Ctrl+C or the host killing the process: exit 130 (or the signal's own end), no traceback, state
  as last written.
- No third-party import; the PEP 723 block is unchanged (SwRS-MDOKFSTUDIO-REVIEW-234).

### 2. The skill `skills/review/SKILL.md`

The rule is written by capability, never by host name (the request: "the tools they actually
expose, not the name of the host"), with the words "stream wait" and "one-shot wait" (F7). The
exact wording is the coder's; every point is required.

**Step 2 "Wait"**, choose in this order, by your own tools (Q9, Q13):

1. **A tool that wakes you on each output line of a running command** (for example Claude Code's
   `Monitor`): the stream wait. Start `uv run <skill folder>/scripts/watch.py --stream FILE...`
   with it (`--fresh` on the first start of the review only). Give the tool its longest allowed
   duration; do not pass `--timeout` (the stream has none by default, Q6). Each report is one
   change: go to step 3, then come back to listening; do not start a second watcher. A report may
   arrive in several notifications; each file's part starts at a `changed:` or `deleted:` line,
   and one report may hold several (F3, Q11).
2. **Otherwise**: the one-shot wait, `uv run <skill folder>/scripts/watch.py FILE...`, as a
   blocking shell call, with a timeout above the watcher's `--timeout`, as today (10 minutes for
   the default of 540 s; lower `--timeout` below a shorter host limit). Never as a background
   command (Q13).

For both waits:

- One-shot wait exit codes, as today: 0, a change printed as a diff per file (step 3); 3, no
  change before the timeout, run it again saying nothing.
- Whenever the stream ends without you stopping it (the tool's expiry, a kill, an exit), start it
  again without `--fresh`: the watcher reports what was saved meanwhile (F5).
- Exit code 2, or a `watch: cannot read` line in the stream (a file cannot be read), stops the
  review in both waits: tell the writer (F5, Q14).
- `--fresh` only on the first wait of the review, in both waits.

**Steps 4 and 7 (leaving).** When leaving the review, stop a running stream with the monitoring
tool's own stop (F4).

**Step 6 "Own edits"** applies to both waits unchanged: the agent's own edits and replies appear
in the next report and get no reaction.

The file stays under 160 lines, self-contained, English, no emoji (SwRS-MDOKFSTUDIO-REVIEW-234).

### 3. Tests, `test/build/test_review_skill.py`

All run or read the shipped `skills/review/` files at the head under test, never a copy.

- **Default delay** (`@tests_req SwRS-MDOKFSTUDIO-REVIEW-232#S6`, F6). A run with no `--delay`
  (and short `--interval`, `--timeout`) reports a single save after at least 3 s and well under
  10 s (bound chosen so a loaded machine does not flake; for example report between 2.9 s and
  8 s after the save).
- **Stream, two changes in one process** (`#S5`). `--stream` with `FAST` timings minus
  `--timeout`: a first save is read from the process's stdout **while the process is still
  running** (a line read through the pipe with a deadline, which proves the flush); the state
  entry then holds the first reported content; a second save gives a second report whose diff is
  against the first report (not the original); the process is still alive after both; the test
  then stops it.
- **Stream, no report without a change** (`#S5`). A touch and a change reverted to the baseline
  print nothing in the stream wait.
- **Stream, a kill loses nothing** (`#S5`). After one report, the stream is killed; the file is
  saved again; a one-shot run without `--fresh` reports that save with its diff against the last
  stream report.
- **Stream, refusal** (`#S4`, Q14). An unreadable file at start with `--stream`: exit 2, the
  message of today on stderr **and** on stdout, state folder unchanged. The existing one-shot
  refusal test keeps its stderr check.
- **Stream, no timeout by default** (`#S5`). `--stream` with no `--timeout` and no change: the
  process is still running after a few seconds (for example 3 s) and has printed nothing (no
  `no change in` line); the test then stops it.
- **Stream, a passed timeout applies** (`#S5`, Q12). `--stream --timeout 1` with no change: exit
  3 and `no change in 1 s`, state as it was. With a save before the timeout, the stream reports
  it and is still running 1 s after the start (the clock restarted at the report), then ends with
  code 3.
- **Skill text** (`SwRS-MDOKFSTUDIO-REVIEW-234#S1`, F5). `SKILL.md` mentions `--stream`, names
  the "stream wait" and the "one-shot wait", states the order of choice (the per-line tool first,
  the blocking shell call otherwise), the restart of an ended stream without `--fresh`, and the
  stop of the stream on leaving, and still has at most 160 lines (extends
  `test_skill_front_matter_and_size` or a new test). The checks look for stable words (for
  example `--stream`, "stream wait", "one-shot wait", "without `--fresh`", "stop"), not whole
  sentences.
- The existing tests keep passing unchanged.

### 4. Requirements

Per `requirements/guidelines/project.guidelines.md` "During a change":

- **SwRS-MDOKFSTUDIO-REVIEW-232** (`requirements/tiers/swrs/review-annotations/`):
  - the normative text (and `description`) gains the default delay of 3 s and the stream wait:
    each quiet change printed and flushed while the watcher keeps running, the state written
    after each report, the reported content as the new baseline, each file's part of a report
    starting at a `changed:` or `deleted:` line with possibly several per report (F3), no
    end-of-report line, no timeout unless `--timeout` is passed (counted from the start and again
    from each report), and the refusal also on stdout in the stream wait (Q14);
  - a new scenario **S5 "The stream wait reports each change and keeps watching"**, with the
    second report against the first, the kill-then-restart case, no timeout by default and a
    passed timeout ending it with code 3;
  - a new scenario **S6 "With no delay given, a change is reported after 3 s of quiet"** (F6),
    which the default-delay test points at;
  - S4's GIVEN or WHEN covers both waits ("the script starts, with or without `--stream`") and
    its THEN adds the refusal line on stdout with `--stream`;
  - S1's "delay of 0.5 s" stays (the tests pass the delay).
- **SwRS-MDOKFSTUDIO-REVIEW-234**: S1 THEN gains "the skill names the stream wait and the
  one-shot wait, chooses the stream wait when a tool wakes the agent on each output line and the
  one-shot wait as a blocking shell call otherwise, starts an ended stream again without
  `--fresh`, and stops the stream on leaving"; the normative text and `description` gain the same
  clause (F4, F5 of the second critic). Its title and the word "forms" keep meaning chat and
  inline (F7).
- **StRS-MDOKFSTUDIO-REVIEW-019** is unchanged (the agent still wakes with the change and waits
  again); "within seconds" in its user need is served better by the 3 s delay.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 5. Changelog

A line under `## Unreleased` in `CHANGELOG.md`, in the project's form (with the CR and PR): the
review watcher streams changes to agents with a monitor tool; a comment reaches the agent after
3 s of quiet instead of 10 s.

## Out of scope

- Host detection by name, or any host-specific code in the watcher: the choice is the agent's,
  from the tools it has (Q1, Q9).
- A background one-shot wait, woken by the end of a background command (Q13).
- An equivalent of `Monitor` for Copilot or another host (Q4: none exists for now); the one-shot
  wait covers them.
- An end-of-report marker (Q7, Q11).
- File-system events (inotify, watchdog): polling stays, no dependency.
- `comment.py`, the comment syntax, the extension (`src/`), the plugin manifests: unchanged.
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax changes.

## Evidence

- `just check` green, with the new and changed tests of `test_review_skill.py` in
  `release-tests`.
- `just security-scan` green, no new allow-list entry.
- `okfreq validate` and coverage pass with SwRS-232 S5 and S6 linked to their tests;
  `just requirements-ids-check` passes.
- A manual run, described in the PR (screenshots only if they show no username or home folder):
  in Claude Code, `/markdown-okf-schema-studio:review` on a document; the agent starts the
  watcher with `Monitor` and `--stream`; two comments saved a minute apart each wake the agent
  about 3 s after the save, with no restart of the watcher between them; asked to leave, the
  agent stops the monitor. No manual run on a host without a monitor tool (Copilot) is required
  (Q8): the one-shot wait is covered by the tests of §3.
- `just preflight` passes.

## Questions for the Chief of Staff

None.
