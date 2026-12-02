# T3 Code: no turn ends on a wait; steering wake 30 min

## Goal

On T3 Code a Driver or stack driver must never end its turn to wait for CI (or any background
command): its thread then completes, the command's end does not wake it, and the notice "Background
shell command didn't finish before the previous session ended" is lost. Eval run 6 showed it: three
such notices in CR-105's Driver; of the Foreman's 20 wakes on a Driver's completion, 13 were
hand-backs and 7 were stops on a wait, each costing a resume; the Foreman had 50 wakes against 7 in
run 4, with a heartbeat every 15 minutes. After this change, on T3 Code a Driver waits inside its
turn with a bounded poll, the Foreman's heartbeat default is calmer (30 minutes), and `help stack`
says when a stack is rebuilt and which hand-back follows. Claude Desktop and Copilot keep their text
and behaviour unchanged. The owner's order (2026-12-02): fix it and run again; T3 Code support must
be first-rate.

## What changes, area by area

### 1. The T3 Code host row `end-turn-background` (decision Q1, point 1)

File: `skills/chantier/references/hosts/t3code.json`, capability `end-turn-background` (name,
roles and the four-role list stay). Its `means` (2 to 4 lines of at most 160 characters; the tests
refuse history words such as dates, `batch-N`, `CR-N`, `proved`, `untested`, `trial`, which the
mark and the printed sentence carry instead) say:

- A thread that completed is not woken by its background task: its end, and a printed line, wake
  no one, and the command's last output is lost with the notice above.
- Never end the turn on a background wait; wait inside the turn with a bounded poll (`help ci`),
  and stop any background task of your own before the final answer (`host stop-own-background-task`).

The existing lines "A delegated child stops its own background tasks before returning its final
answer" and "Follow `delegate_task`'s completion notice instead of polling with `task_status`" are
folded into these (the second stays true for the parent and moves nowhere else: `subagent-stops`
already says it). The mark stays `untested` (so `host` still prints the sentence that the path was
never tried for real here); eval run 6's observation is recorded in `docs/proofs/t3code.md`,
section `## end-turn-background` (today the one word "Untested."), as an observation: what was seen
(the lost notice, three times in one Driver), still not a proof of the poll.

The Claude Code and Copilot rows of the same capability are not touched.

### 2. The cards on T3 Code: a bounded in-turn poll (decisions Q1, Q2, point 2)

The text a Driver reads on a long wait says today: one command in a background shell, `lease … hold`,
end the turn, the command's end wakes you. On T3 Code it becomes (Q2): one command that waits for
the check and returns, within the shell tool's own timeout; if the check is not done when it
returns, the Driver runs the next such command, after renewing the lease (`lease <unit> hold
--lease <n>`) when its time is long; never a loop that holds the turn past the tool's timeout, and
never an end of turn. Other hosts: today's text.

- `skills/chantier/references/topics/ci.md`: its first paragraph (the long wait) is today the same on
  every host. The `ci` topic in `references/topics.json` already supports a host-map reading
  (`{claude, copilot, t3code}`, all three keys required by `load_topics`, resolved by `help ci`'s
  detected host): the wait paragraph moves to two files, one for Claude Desktop and Copilot (the
  current text, byte for byte in meaning) and one for T3 Code (the bounded poll), the rest of
  `ci.md` (the only source, the head first, judging, notes, failure logs, a stack driver's "PR")
  stays for everyone. The T3 Code paragraph names the forge's watch command as the thing the poll
  runs (`gh pr checks <pr> --watch`, `glab ci status --live`) in a form that returns within the
  tool's timeout and that works on Windows as well as POSIX (the project runs PowerShell 5.1 and
  Git Bash: no command that only one of them has), and says what to do on a return with the check
  still running (poll again) and on a return with a result (judge it as `ci.md` says).
- `skills/chantier/references/cr-driver.md`, the bullet "A long wait is one command in a
  background shell, then `lease … hold`, then `host end-turn-background`; the end of the command
  wakes you (`help ci`)", and `skills/chantier/references/stack-driver.md`, the bullet "A long wait
  (a gate, CI) is one command in a background shell, then `lease stack hold`, then `host
  end-turn-background`": these shared lines are true only on the hosts where a command's end wakes
  the Driver. They are reworded host-neutrally so that the host row and `help ci` give the means
  (for example: "A long wait: `$CHANTIER lease <cr> hold --lease <n>`, then what `$CHANTIER host
  end-turn-background` says for your host (`help ci`)"), with no sentence that the end of the
  command wakes the Driver left in the shared card. The meaning on Claude Desktop and Copilot is
  unchanged, since their text moves to the host rows' means and to the topic file of point 2's
  first bullet; the Claude row already says "a background shell's end wakes the subagent".
- The card byte measures (`test_brief_bytes.py` and the like) are read after the edit; the rewording
  must not grow a Driver's brief past what they allow (the line gets shorter, not longer).

### 3. The T3 steering wake default: 30 minutes (decision Q3, point 3)

- `config/chantier.defaults.yml`: `hosts.t3code.timing.steering_wake` from `15m` to `30m` (line 103
  today). The comment block above the file's `timing` description may name the T3 Code value, as it
  does Claude Code's 55m. `cache_ttl: 5m` and `ci_reruns: 1` stay.
- The host row `steering-wake-bound` in `t3code.json` ("The shipped `steering_wake` default for
  `t3code` is `15m`.") says `30m`.
- `skills/chantier/references/topics/host-heartbeat-t3code.md` ("`15m` by default") says `30m`.
- Text that names the value, kept true: `docs/agents-and-models.md` (the line "T3 Code
  `steering_wake` 15m"), `docs/hosts.md` (the table cell "15 minutes by default"), and
  `docs/proofs/t3code.md`, section `## steering-wake-bound` ("Shipped default is `15m`.").
- A user's value in a `chantier.yaml` still ranks above the shipped one, by the existing layering
  (the CLI's `timing_check.py` and `board/state.py` read the layers; no code changes there, and
  `("t3code", "session")` still reads `steering_wake` and `cache_ttl`). A batch keeps the timing it
  opened with (`recorded_timing`), so a running batch is not changed by the new default.
- The note in the `run-watcher` row that the scheduled watcher task is "30-minute" is a separate
  thing (the watcher's own schedule) and is not touched.

### 4. `help stack` says when a stack is rebuilt (decision Q4, point 4)

File: `skills/chantier/references/topics/stack.md`, the `stack` topic (`help stack`, for the Foreman
and the Chief of Staff). Two lines, and nothing else (Q4):

- A stack is rebuilt (`forge-stack rebuild`) only while two PRs remain; with one PR left, the forge
  refuses a stack of one PR (HTTP 422), so there is nothing to rebuild.
- The hand-back that follows then is the one of a CR that is no longer in a stack: the stack
  driver's last hand-back for the remaining CR is its own ordinary ready-to-merge ask on the default
  branch (the `alone asks` rule above it in the same card), not `stack-ready-to-merge`.

The exact wording of the second line is the implementer's, but it names the hand-back by the words
the CLI prints, read from `topics/stack-asks.md`, `topics/merge-stack-ready.md` and the shape line's
`alone asks` rule in the card itself, and contradicts none of them (see the question below).

## Decisions of `02-answers.md`

- Q1: the four points; Claude Desktop and Copilot keep their text unchanged. Done by the host-map
  reading of area 2 and by editing only the `t3code` row of area 1.
- Q2: the bounded in-turn poll is one command that waits and returns within the tool's own timeout;
  a not-done check is polled again in a new command; never a loop past the timeout, never an end of
  turn. Area 2.
- Q3: the T3 steering wake default is 30 minutes, from 15; a project's own `chantier.yaml` value
  still ranks above. Area 3.
- Q4: `help stack` gets the two lines of the intent and nothing else. Area 4.
- Q5: tests below.

## Out of scope

- Claude Desktop and Copilot rows, cards and defaults (Q1).
- Any new CLI command, flag or code path: the change is cards, host row data, one default value and
  docs. The CLI's own behaviour on stacks (`forge-stack rebuild`'s refusals) is not changed: `help
  stack` only tells the Foreman what the forge does.
- Other cards that today tell a Driver to end the turn on a wait (see the questions).
- The Foreman's watcher, the heartbeat mechanism and `schedule_task` use on T3 Code: only the
  default interval changes.
- Marking the T3 Code rows `proved`: the next T3 Code eval run does it, in `docs/proofs/t3code.md`.

## Evidence

Q5 asks for a structure test on the t3code row text and one on the default; the tests stay few,
parametrized and fast (`AGENTS.md`).

1. `skills/chantier/scripts/cli/tests/test_host_rows.py`: for the `t3code` row `end-turn-background`,
   its means say that a completed thread is not woken by a background task and that the turn does
   not end on one (matching the stable words, not the whole line); the `claude` and `copilot` rows of
   that capability are untouched (the PR's diff shows it; no test keeps a copy of their text). The existing
   structure tests (line length, 2 to 4 means, no history word) must pass on the new text.
2. The same file or `test_playbook_timing.py`: the shipped `t3code` `steering_wake` is 30 minutes
   (read from the packaged `chantier.defaults.yml` through the same loader the CLI uses, as the
   Claude 55m is), and a project `chantier.yaml` value for `t3code` still beats it (the existing
   layering test covers Copilot and Claude; one case for `t3code`'s session column is added). The
   `steering-wake-bound` row and `host-heartbeat-t3code.md` name the same number as the default
   (one test reads each from the files at the head and compares: a check on a shipped file reads
   that file, not a copy).
3. `test_help_topics.py` (existing): `help ci` resolves on all three hosts; a new case prints `ci`
   for `t3code` and asserts the bounded poll text and the absence of "end your turn"/"wakes you" in
   it, and for `claude` and `copilot` asserts the existing wait text is present.
4. `test_help_topics.py`: `help stack` contains the two lines (the 422 and the "two PRs" words).
5. By hand at the head, not in the tests: `$CHANTIER help ci` with `--host t3code` prints the new
   paragraph; `$CHANTIER host end-turn-background` prints the new row; `just check` green.
6. The proof that T3 Code now behaves is a new eval run on T3 Code (the owner's "refait un run"):
   a Driver that waits for CI in one turn with no "Background shell command didn't finish" notice,
   and a Foreman with about half the 15-minute heartbeat's wakes. That run is the owner's, after the
   merge; this CR does not claim it.

Gates (`AGENTS.md`): `just check` before hand-back; the change is cards, data and docs under
`skills/chantier/references/`, `config/` and `docs/`, so no `just eval-dry-run` (no `src/` change)
and no long gate `scenario` is owed (cards only); a change to `hooks/` or `types/` is not made, so
`just mod` is not owed. The plugin text stays English.

## Open questions for the Chief of Staff

1. Other cards say the same thing as `ci.md` for a wait and are wrong on T3 Code for the same
   reason: `topics/ci-beside-gate.md` ("start the long gate and the CI watch, each in its own
   background shell … and end your turn: the first to end wakes you", a CR Driver and a release
   driver), `topics/stack-gate.md` ("at each wake while it runs"), `release-driver.md` (the same
   "then `host end-turn-background`" line as the Driver cards, fixed by the row alone), and
   `topics/host-subagent-signs.md`, `topics/trouble-gate.md`. The answers name three files (Q1,
   point 2). Should they be reworded for T3 Code in this CR, or filed as a follow-up? (The spec
   follows Q1 and leaves them out, with `ci-beside-gate` the one most likely to bite on a T3 Code
   run.)
2. Q4's second line, "which hand-back follows": the intent does not say which one. The spec's
   default is the CR's ordinary ready-to-merge ask on the default branch once no stack remains. If
   the owner means another word (for example the stack driver's `hand-back ready to merge <stack
   link>`), that line changes.
3. The poll's concrete command and its timeout: Q2 says "within the tool's own timeout" and gives no
   number. Is it enough for the card to say "the shell tool's timeout" without a figure, with the
   command a single forge `--watch` call wrapped so it returns, or does the owner want a fixed
   bound (for example one minute) in the card?
4. The shared lines in `cr-driver.md` and `stack-driver.md` must be reworded (area 2); confirm that
   a host-neutral wording that points to `host end-turn-background` and `help ci` is wanted, rather
   than a per-host copy of the two cards.
