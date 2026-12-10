# Review watcher: stream changes when the agent has a monitor tool

Short name: `watcher`. Product revision read: `9e20055e` (main).

## Goal, in the owner's terms

The review watcher must work with every coding agent according to the tools the agent actually
has, not the name of its host:

- When the agent has a tool that wakes it on **each output line** of a running command (Claude
  Code's `Monitor` is one), the watcher keeps running and prints each change as it happens.
- When it has none, the watcher stays as today: it reports one change and ends, the agent acts
  and starts it again, and the next wait compares with what was last reported, so no change is
  lost.
- A saved comment reaches the agent sooner: the quiet delay goes from 10 s to 3 s.

## Decisions of `02-answers.md`, carried into this specification

| Answer | Decision | Where it lands |
| --- | --- | --- |
| Q1 | A `--stream` option in `watch.py`. The skill picks it when the agent has a tool that wakes it on each output line, otherwise the one-shot wait. | §1, §2 |
| Q2 | Without such a tool, the one-shot wait may run as a background command, provided the end of a command wakes the agent promptly; otherwise it is a blocking shell call, as today. | §2 (step 2) |
| Q3 | Quiet delay 3 s by default (10 s today). | §1 |
| Q4 | The late wake of the reported session came from the tool used, which wakes the agent only at the end of the command; no watcher defect to fix there. Copilot has, for now, no equivalent of Claude Code's `Monitor`, so on Copilot the skill takes the one-shot wait. | §2, Out of scope |
| Destination | Running batch batch-14. | — |
| Spec critic | Yes (the behaviour depends on what each agent host really does). | — |

## Today, in the code

- `skills/review/scripts/watch.py` (SwRS-MDOKFSTUDIO-REVIEW-232) is one-shot: `run()` loads each
  file's baseline from the state folder (`state_file`, SHA-256 of the resolved path; `--fresh`
  takes the current content), polls every `--interval`, and once a file differs from its baseline
  and nothing changed for `--delay` it calls `report()`, writes the reported content of every file
  as its state entry (`write_atomic`; a deleted file's entry is removed) and returns `CHANGED` (0).
  `--timeout` (540 s) ends it with `no change in <n> s` and `TIMED_OUT` (3); an unreadable file at
  start gives `REFUSED` (2); Ctrl+C gives 130 with the state unchanged. Defaults in `parse()`:
  `--delay 10.0`, `--timeout 540.0`, `--interval 1.0`. Output goes through `print()` with no
  explicit flush (block-buffered when stdout is a pipe, which is harmless today because the
  process exits right after the report).
- `skills/review/SKILL.md` (SwRS-MDOKFSTUDIO-REVIEW-234), step 2 "Wait", tells the agent to run
  the watcher as a blocking shell call and names no monitoring tool. The file has 87 lines (limit
  160).
- `test/build/test_review_skill.py` runs the shipped scripts with short timings (`FAST`, `SLOW`)
  and a state folder of the test; it runs in `just release-tests` (part of `just check`).
- What a monitor tool does, read from Claude Code's `Monitor` tool definition (the one known host
  with such a tool): each stdout line of the command is an event delivered to the agent while it
  keeps working; lines within 200 ms are batched into one notification; only stdout is the event
  stream (stderr is not); every stage must flush per line or events sit unseen; a monitor that
  emits too many events is stopped; every monitor expires after its `timeout_ms` (default 5 min,
  at most 30 min), is killed, and the agent is told and may re-arm it. Claude Code's Bash
  `run_in_background` wakes the agent once, when the command ends.

## What changes

### 1. The watcher `skills/review/scripts/watch.py`

- **Delay (Q3).** The default of `--delay` becomes `3` seconds. The usage line and docstring
  follow.
- **`--stream` (Q1).** A new flag. Without it, behaviour is exactly today's (one report, exit 0;
  timeout, exit 3; refusal, exit 2), apart from the new delay.
- With `--stream`, the start is unchanged (same refusal of an unreadable file before any wait,
  exit 2; same baseline from the state folder or `--fresh`). Then, on each quiet change (a file
  differs from its baseline and no watched file changed for `--delay`):
  - it prints the same report as the one-shot form (`changed: <path>` and the unified diff, or
    `deleted: <path>`, only for files that differ), and **flushes stdout** at once, so a monitor
    tool sees the report without waiting for the process to end;
  - it writes the reported content of every watched file as its state entry, exactly as the
    one-shot form does before exiting (a deleted file's entry is removed);
  - it takes the reported content as the new baseline of each file (a deleted file has no
    baseline, so its re-creation is reported against empty content), and keeps watching.
  - So, when the stream is killed at any moment (a monitor expiring, the agent stopping it), the
    state holds what was last reported, and the next run without `--fresh` reports any change
    saved since, as today between two one-shot waits.
- A touch, or a change reverted to the baseline, prints nothing in stream mode either.
- `--timeout` in stream mode: see question 1. The specification's proposal is that it keeps its
  meaning (the stream exits with code 3 and `no change in <n> s` when `<n>` seconds pass with no
  report, counted from the start or from the last report), so a forgotten stream does not run
  forever.
- Ctrl+C or the host killing the process: exit 130 (or the signal's own end), no traceback, state
  as last written.
- No third-party import; the PEP 723 block is unchanged (SwRS-MDOKFSTUDIO-REVIEW-234).

### 2. The skill `skills/review/SKILL.md`, step 2 "Wait"

The rule is written by capability, never by host name (the request: "the tools they actually
expose, not the name of the host"). The exact wording is the coder's; every point is required:

- **If you have a tool that wakes you on each output line of a running command** (for example
  Claude Code's `Monitor`), start `uv run <skill folder>/scripts/watch.py --stream FILE...` with
  it (`--fresh` on the first start of the review only). Each report it prints is one change: go
  to step 3, then come back to listening; do not start a second watcher. Give the tool its longest
  allowed duration; when the tool or the watcher ends (expiry, timeout, exit), start it again
  without `--fresh`: the watcher reports what was saved meanwhile.
- **Otherwise**, the one-shot wait of today: `uv run <skill folder>/scripts/watch.py FILE...`,
  with exit codes 0, 3 and 2 as now. Run it as a background command only if your host wakes you
  promptly when a background command ends (Q2); otherwise as a blocking shell call with a timeout
  above `--timeout`, as today.
- Exit code 2 (a file cannot be read) stops the review in both forms: tell the writer.
- Step 6 "Own edits" applies to both forms unchanged: the agent's own edits and replies appear in
  the next report and get no reaction.
- The file stays under 160 lines, self-contained, English, no emoji (SwRS-MDOKFSTUDIO-REVIEW-234).

### 3. Tests, `test/build/test_review_skill.py`

All run the shipped `skills/review/scripts/watch.py` at the head under test, never a copy.

- **Default delay.** A run with no `--delay` (and short `--interval`, `--timeout`) reports a
  single save after at least 3 s and well under 10 s (bound chosen so a loaded machine does not
  flake; for example report between 2.9 s and 8 s after the save).
- **Stream, two changes in one process.** `--stream` with `FAST` timings: a first save is read
  from the process's stdout **while the process is still running** (a line read through the pipe
  with a deadline, which proves the flush); the state entry then holds the first reported
  content; a second save gives a second report whose diff is against the first report (not the
  original); the process is still alive after both; the test then stops it.
- **Stream, no report without a change.** A touch and a change reverted to the baseline print
  nothing in stream mode.
- **Stream, a kill loses nothing.** After one report, the stream is killed; the file is saved
  again; a one-shot run without `--fresh` reports that save with its diff against the last
  stream report.
- **Stream, refusal.** An unreadable file at start: exit 2, the message of today, state folder
  unchanged.
- **Stream, timeout** per the answer to question 1.
- **Skill text.** `SKILL.md` mentions `--stream` and still has at most 160 lines (extends
  `test_skill_front_matter_and_size` or a new test under SwRS-MDOKFSTUDIO-REVIEW-234#S1).
- The existing tests keep passing; the ones that rely on the 10 s default (none pass no
  `--delay` today) need no change.

### 4. Requirements

Per `requirements/guidelines/project.guidelines.md` "During a change":

- **SwRS-MDOKFSTUDIO-REVIEW-232**: the normative text gains the stream form (each quiet change
  printed and flushed while the watcher keeps running, the state written after each report, the
  reported content as the new baseline). A new scenario S5 "Stream mode reports each change and
  keeps watching", with the kill-then-restart case. The `@tests_req` markers of §3 point at it.
  S1's "delay of 0.5 s" stays (tests pass the delay); the default of 3 s is stated where defaults
  are named, if anywhere.
- **SwRS-MDOKFSTUDIO-REVIEW-234**: S1 THEN gains "the skill names the stream form and the
  one-shot form of the wait".
- **StRS-MDOKFSTUDIO-REVIEW-019** is unchanged (the agent still wakes with the change and waits
  again); "within seconds" in its user need is served better by the 3 s delay.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 5. Changelog

A line under `## Unreleased` in `CHANGELOG.md`, in the project's form (with the CR and PR) (the review watcher
streams changes to agents with a monitor tool; a comment reaches the agent after 3 s of quiet
instead of 10 s).

## Out of scope

- Host detection by name, or any host-specific code in the watcher: the choice is the agent's,
  from the tools it has (Q1).
- An equivalent of `Monitor` for Copilot or another host (Q4: none exists for now); the one-shot
  wait covers them.
- File-system events (inotify, watchdog): polling stays, no dependency.
- `comment.py`, the comment syntax, the extension (`src/`), the plugin manifests: unchanged.
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax changes.

## Evidence

- `just check` green, with the new and changed tests of `test_review_skill.py` in
  `release-tests`.
- `just security-scan` green, no new allow-list entry.
- `okfreq validate` and coverage pass with SwRS-232 S5 linked to its tests;
  `just requirements-ids-check` passes.
- A manual run, described in the PR (screenshots only if they show no username or home folder):
  in Claude Code, `/markdown-okf-schema-studio:review` on a document; the agent starts the
  watcher with `Monitor` and `--stream`; two comments saved a minute apart each wake the agent
  about 3 s after the save, with no restart of the watcher between them. The same review on a
  host with no monitor tool (Copilot) runs the one-shot wait and still answers both comments.
- `just preflight` passes.

## Questions for the Chief of Staff

1. **`--timeout` in stream mode.** The answers do not say. Proposal above: it keeps its meaning
   (exit 3 after `<n>` s with no report, counted from the start or the last report; default
   540 s), so a stream the agent forgot ends by itself, and the skill restarts it on that exit as
   on a monitor expiry. The alternative: the stream ignores `--timeout` and only the host's
   monitor deadline (30 min at most for `Monitor`) bounds it, which wakes the agent less often
   when nothing happens. Which one?
2. **End of a report in stream mode.** A report is several lines; `Monitor` batches lines within
   200 ms, so a flushed report arrives as one notification. Should each stream report also end
   with a fixed line (for example `--- end of report`) so an agent whose tool splits lines can
   tell where a report ends? The specification adds none unless asked.
3. **The manual run on a host without a monitor tool.** The evidence asks for a Copilot run of
   the one-shot wait. Is that run required for the PR, or is the Claude Code `--stream` run
   enough, the one-shot path being covered by the existing tests?
