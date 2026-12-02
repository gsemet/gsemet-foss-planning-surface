# T3 Code: no turn ends on a background wait

## Goal

On T3 Code a Driver or stack driver must never end its turn to wait for CI, a gate or any
background command: its thread then completes, the command's end does not wake it, and the notice
"Background shell command didn't finish before the previous session ended" is lost. Eval run 6
showed it: three such notices in one Driver (CR-105's); of the Foreman's 20 wakes on a Driver's
completion, 13 were hand-backs and 7 were stops on a wait, each costing a resume. After this change,
on T3 Code, every card that sends a Driver to a long wait tells it to wait inside its turn, one
bounded command at a time, and the T3 Code host row says why. Claude Desktop and Copilot keep their
text and their behaviour. The owner's order (2026-12-02): fix it and run again; T3 Code support must
be first-rate.

This CR is the waits only. The intent's other two points, the steering wake default (30 minutes) and
`help stack`'s two lines on a stack down to one PR, are a separate CR, "t3-steering-wake-and-help-stack"
(decision Q10); it comes after CR-553 and CR-554 (it edits `stack.md` against their final wording)
and after this one. The Chief of Staff files it; this specification does not write it.

## What changes, area by area

All of it is plugin text and data: host row, topic files, `topics.json`, three cards, one proof file
and tests. No CLI code, command or flag changes (see Out of scope).

### 1. The T3 Code host row `end-turn-background` (decisions Q1, Q13)

File: `skills/chantier/references/hosts/t3code.json`, capability `end-turn-background` (its name,
its four roles and its mark `untested` stay). Its `means` are three lines of at most 160 characters
(the tests refuse more than four, a longer line, and history words: dates, `batch-N`, `CR-N`,
`proved`, `untested`, `documented`, `trial`). The two lines of today are replaced by these, in
substance (the exact words are the implementer's; the tests of area 6 match the stable words in
bold):

1. A thread that completed is **not woken** by its background task: the command's end and its
   printed lines reach no one.
2. **Never end the turn** on a background wait: wait inside it with a bounded poll (`help ci`), and
   stop your own background tasks before the final answer.
3. Follow `delegate_task`'s completion notice instead of polling with `task_status` (kept as it is).

The row stays general (Q13): it names no version, no run and no date. The mark stays `untested`, so
`host end-turn-background` still prints the sentence that the path was never tried for real here.
The Claude Code and Copilot rows of the same capability are not touched.

### 2. The proof file records what was seen and what was not tried (decisions Q12, Q13)

File: `docs/proofs/t3code.md`, section `## end-turn-background` (today the one word "Untested."; the
heading must stay, a test matches each capability to a heading). It keeps the word "Untested." for
the poll and adds, as observations only, none a proof:

- Seen (eval run 6, T3 Code): a Driver that ended its turn on a background CI wait was not woken when
  the command ended; the notice "Background shell command didn't finish before the previous session
  ended" was lost, three times in one Driver.
- Not tried (Q13): another T3 Code version; a background task that ends while its parent is still in
  a turn.
- Not tried (Q12): `t3_background_wait`. The cards do not name it; they say to poll only.

### 3. The wait on T3 Code: a bounded in-turn poll (decisions Q2, Q8, Q11, Q12)

What a T3 Code Driver reads where today's text says "start a command in a background shell, `lease
… hold`, end your turn, the command's end wakes you":

- The poll is one command that waits for the check and returns, within the shell tool's own
  timeout (Q2, Q8): no figure in the card, set to the tool's longest where the tool takes a timeout
  setting, no named wrapper (Q11), no `t3_background_wait` (Q12). It is the forge's own watch (`gh pr
  checks <pr> --watch`, `glab ci status --live`; `--fail-fast` where today's card has it), in a form
  that works in PowerShell 5.1 and in Git Bash alike: no command that only one of them has.
- A return by the tool's timeout is no result: the Driver reads the list of checks at the pushed head
  (`help ci`'s source rule) and, if a check still runs, runs the next such command. Never a loop of
  its own that holds the turn past the tool's timeout (`session-shell`'s "no polling loop" stays),
  never an end of turn. A return with a result is judged as `help ci` says.
- Before the first poll, and again after a return with the check still running, the Driver runs
  `lease <unit> hold --lease <n>` when the wait is over 3 minutes (`help lease`'s rule, with "at a
  wake" read, on T3 Code, as a poll's return; `lease.md` itself is not edited).
- A background task of its own started for a wait (a `gate` shell) is stopped by its id before the
  final answer, as the row says (`host stop-own-background-task`).

**The host-map mechanism.** `topics.json` readings may be a host map `{claude, copilot, t3code}`
(all three keys required; `load_topics` checks it, `help` resolves it by the detected host). Each
topic below whose wait text is wrong on T3 Code takes a host map for the reading that holds it: the
`claude` and `copilot` values are today's text (same words, same order; only the file it sits in
moves where noted), the `t3code` value is a new file `…-t3code.md` with the bounded poll. A page
that is short is copied whole into its T3 Code file and edited there; `ci.md`, whose wait is one
paragraph among six bullets, is split.

| Topic (file) | What T3 Code reads instead | Wait text it replaces |
|---|---|---|
| `ci` (`topics/ci.md`) | `topics/ci-wait-t3code.md`; the other bullets (the only source, the head first, judging, notes, failure logs, a stack driver's "PR") stay in `ci.md` for everyone | the first paragraph: "start the forge's watch … as one command in a background shell, run `lease … hold`, end your turn (`host end-turn-background`), and let the command's end wake you; no look in between. A Monitor tool used from a subagent is unproved; use the background shell." |
| `ci-beside-gate` (`topics/ci-beside-gate.md`) | `topics/ci-beside-gate-t3code.md` | the `ci: beside the long gate` line: "start the long gate … and the CI watch …, each in its own background shell, … and end your turn: the first to end wakes you", and the outcomes that depend on "the first to end" |
| `stack-gate` (`topics/stack-gate.md`), also the second reading of `stack-make` | `topics/stack-gate-t3code.md` | the Lease bullet: "Before the local gate, `lease stack hold --lease <n> --minutes 90`, again at each wake while it runs" |
| `trouble-gate` (`topics/trouble-gate.md`) | `topics/trouble-gate-t3code.md` | the last bullet: "When its end wakes you after your hand-back, send nothing and end your turn" |

Notes on the table:

- `ci`: the wait paragraph moves to `topics/ci-wait.md` (read by `claude` and `copilot`, today's
  paragraph unchanged in meaning, with the page's `# CI` title) and to `topics/ci-wait-t3code.md`
  (the bounded poll above, with the same title). The `ci` topic's readings become: the wait map,
  `topics/ci.md` (the six bullets, no wait paragraph), `topics/ci-no-check.md`, and the
  `ci-beside-gate` map. Where the title sits is the implementer's; the printed text on Claude Desktop
  and Copilot is today's, word for word and in the same order. `ci-no-check.md` ("one bounded
  wait, once, a single `sleep`") is a short bounded wait and is true on every host: not touched.
- `ci-beside-gate` (decision Q10): on T3 Code the card says to run the gate and the CI watch one
  after the other in the turn, each bounded as above, never both left to end the turn. The T3 Code
  file keeps every outcome of today's page that can still happen when the two waits run one after
  the other: the project's rules naming a pipeline job as the long gate, the red CR job that stops the gate
  (`gate <cr> --stop`, recorded `stopped`, not a round) with its note, log and debugger, an
  infrastructure failure or a job also red on the default branch (`help trouble-remote`), a gate that
  fails (a round), both done (the `verifier` at the pushed head), the early push of an existing PR
  (`help conflicts-early-push`), and the Known gaps bullet on systems only CI covers. Which of the two
  waits comes first, and the sentences that "the first to end" no longer carries, are the
  implementer's, read against `gate` (`commands/gate.py`, `gate_lock.py`, `gate_run.py`): the page
  states only what the CLI does. If the CLI gives no way to wait on a gate in the turn (a gate longer
  than the tool's timeout, its shell ending with the thread), the page says only what is true, and
  that case is filed as a separate CR, not worked around (the pattern of Q14, taken for the
  owner).
- `stack-gate`: the T3 Code Lease bullet says to renew the hold after each poll that returns with
  the gate still running. Its first two bullets (the local gate at the mergeable top, the hand-back
  line) and its last (`help stack-make`) are copied unchanged.
- `trouble-gate`: on T3 Code the last bullet does not say that the gate's end wakes the Driver. It
  says that a completed thread is not woken (`host end-turn-background`), that the CLI records the
  gate's result for the next Driver, and that the Driver stops only what waits on it. What happens
  to a gate whose shell ends with the thread is read from the CLI by the implementer and stated only
  as the CLI does it, or filed as a separate CR (Q14's pattern); the page does not promise a
  gate that outlives its thread unless the CLI shows it does.
- `host-subagent-signs` (decision Q15): not edited. `topics.json` maps `t3code` to
  `topics/host-claude-only.md` for it, so T3 Code never prints "a background shell's end wakes it";
  the page is the Claude Code host's own and stays true there.

### 4. The shared card lines, reworded host-neutrally (decisions Q6, Q9)

These lines are true only on the hosts where a command's end wakes the Driver, and every host reads
them. They become host-neutral: the host row and `help ci` give the means, and no sentence "the end
of the command wakes you" is left in a shared card. The meaning on Claude Desktop and Copilot is
unchanged, because their text lives in `topics/ci-wait.md` (area 3), and `help ci` prints it.

- `skills/chantier/references/cr-driver.md`: "A long wait is one command in a background shell,
  then `$CHANTIER lease <cr> hold --lease <n>`, then `$CHANTIER host end-turn-background`; the end of
  the command wakes you (`help ci`)." becomes, for example, "A long wait: `$CHANTIER lease <cr>
  hold --lease <n>`, then what `$CHANTIER host end-turn-background` and `help ci` say for your
  host."
- `skills/chantier/references/stack-driver.md`: "A long wait (a gate, CI) is one command in a
  background shell, then `$CHANTIER lease stack hold --lease <n>`, then `$CHANTIER host
  end-turn-background`." becomes the same, with `lease stack hold` and `help ci`, `help
  stack-gate`.
- `skills/chantier/references/release-driver.md`: the same line as the CR Driver's, reworded the same
  way (decision Q10: the release driver's shared line is in this CR).
- Two consequences found in the same family, reworded in the same host-neutral way (decision Q6,
  "the other waits with the same flaw"):
  - `topics/session-shell.md`, the bullet "No `sleep`, no polling loop … A wait is the forge's own
    watch or the gate, in a background task. Two bounded waits, each once …": the clause "in a
    background task" is replaced by a pointer to `help ci` (the means of a wait, by host). The two
    bounded waits it names, and the rest of the bullet, stay.
  - `topics/conflicts-early-push.md`, the bullet "Start the long gate and the CI watch side by side,
    each in its own background shell, by the outcomes of `help ci-beside-gate`": "side by side, each
    in its own background shell" is replaced by the pointer alone (the page `help ci-beside-gate`
    says how, by host); its outcomes sentence stays.
- The exact words are the implementer's. The edit must not grow a Driver's brief past what
  `test_brief_bytes.py` allows (`cr-driver` 8,200, `release-driver` 7,600, `stack-driver` 7,400
  bytes, read after the edit): each line gets shorter, not longer. The pointers count of
  `test_help_topics.py` (`MIN_POINTERS`) is read after the edit and not lowered.

### 5. Proof by hand, before the PR (decision Q11)

The Driver of this CR proves, by hand, on Windows and on a POSIX shell, that a command of the form
the T3 Code `ci` page names (the forge's watch, or any command that waits for a condition) returns
at the tool's timeout and shows its output: the command run through the shell tool the Driver has,
its timeout reached, the output of the return read. The Driver says what it ran, on which system,
and what came back, in the PR's Deliverables. The result does not move the mark: the row stays
`untested` (Q11), and `docs/proofs/t3code.md` section `## end-turn-background` stays an observation
(area 2). A Driver that cannot run it on one of the two systems says so in Known gaps.

## Decisions of `02-answers.md`

- Q1: scope. Of the four intent points, this CR keeps points 1 and 2 (narrowed by Q10); Claude
  Desktop and Copilot keep their text unchanged (area 3's host maps leave their text as it is;
  area 1 edits only the `t3code` row).
- Q2: the bounded in-turn poll is one command that waits for the check and returns within the
  tool's own timeout; a check not done at the return is polled again in a new command; never a loop
  that holds the turn past the timeout and never an end of turn (area 3).
- Q3: the T3 steering wake default is 30 minutes, a project's own `chantier.yaml` value still ranks
  above. Moved to the separate CR "t3-steering-wake-and-help-stack" (Q10); not in this CR.
- Q4: `help stack` gets the two lines of the intent and nothing else. Moved to the same separate CR.
- Q5: tests: a structure test on the t3code row text (area 6, tests 1 and 2); the test on the
  steering wake default belongs to the separate CR.
- Q6: the other waits with the same flaw are in this CR: `ci-beside-gate`, `stack-gate`,
  `trouble-gate`, `host-subagent-signs` and the shared line of `release-driver.md`, reworded the same
  way, other hosts unchanged (areas 3 and 4; `host-subagent-signs` as Q15 says).
- Q7: a stack of one PR hands back as the ordinary ready-to-merge ask on the default branch. It is
  the second line of `help stack`; moved to the separate CR with point 4.
- Q8: the poll's bound is the shell tool's own timeout, no figure in the card (area 3).
- Q9: a host-neutral wording of the shared lines of `cr-driver.md` and `stack-driver.md`, pointing
  to the host row and `help ci`, is accepted (area 4).
- Q10: the CR is split in two: this one keeps points 1 and 2 with Q6, the other waits and
  `release-driver.md`'s shared line; for `ci-beside-gate`, which runs two waits, the card says to run
  the gate and the CI watch one after the other in the turn, each bounded (area 3). Points 3 and 4
  move to "t3-steering-wake-and-help-stack", after CR-553 and CR-554 and after this CR.
- Q11: the poll is stated as one command that waits for the check and returns within the shell
  tool's timeout, no named wrapper; the Driver proves by hand on Windows and POSIX that such a
  command returns and shows the output; the row stays `untested` (areas 3 and 5).
- Q12: the card says to poll only; `t3_background_wait` is not named; `docs/proofs/t3code.md` notes
  it was not tried (areas 2 and 3).
- Q13: `docs/proofs/t3code.md` `## end-turn-background` names what was not tried (another T3 Code
  version; a task that ends while its parent is still in a turn); the printed row stays general
  (areas 1 and 2).
- Q14: for the moved point 4 (`help stack`, a stack down to one PR), the Driver of that CR rereads
  `judge`, the `stacked` flag and `forge-stack` first and states only what the CLI does; if the CLI
  refuses the alone ask, that is filed as a separate CR. Not in this CR; its pattern (state only what
  the CLI does, file the rest) is the one area 3 applies to `gate`.
- Q15: `topics/host-subagent-signs.md` is edited only if T3 Code prints it; it does not (area 3,
  last note), so it is not edited. Out of scope notes that `foreman-idle-wakes` keeps the measure of
  idle wakes.

## Out of scope

- Claude Desktop and Copilot rows, cards and defaults: their text and behaviour stay (Q1).
- The steering wake default (30 minutes), the `steering-wake-bound` row, `host-heartbeat-t3code.md`,
  `docs/hosts.md`, `docs/agents-and-models.md` and `help stack`: the separate CR "t3-steering-wake-and-help-stack"
  (Q10).
- Any CLI change: no command, flag, refusal or code path (`rails.py`, `gate`, `lease`, `host`, `help`
  and `topics.json`'s loader are read, not edited); the change is host row data, topic files, three
  cards, one proof file and tests.
- `topics/host-subagent-signs.md`, which T3 Code does not print (Q15), and
  `foreman-idle-wakes`, which keeps the measure of idle wakes: a Foreman's wakes are not changed by
  this CR.
- `topics/lease.md` (its "at a wake" stays as it is) and `topics/ci-no-check.md` (its one bounded
  `sleep`, true on every host).
- The QA driver's card (`qa-driver.md`), which has no wait text of its own: the `end-turn-background`
  row it reads now says the same to it.
- Marking the T3 Code row `proved`: the next T3 Code eval run does it, in `docs/proofs/t3code.md`
  (Q11). The new run itself, a Driver that waits for CI in one turn with no "Background shell command
  didn't finish" notice, is the owner's, after the merge; this CR does not claim it.
- `t3_background_wait`, `Monitor` and any named wrapper for the poll (Q11, Q12).

## Evidence

The tests stay few, parametrized and fast (`AGENTS.md`); a check on a shipped file reads that file at
the head under test, not a copy.

1. `skills/chantier/scripts/cli/tests/test_host_rows.py`: the `t3code` row `end-turn-background`
   (read from `references/hosts/t3code.json` through `load_rows`) has its means say that a completed
   thread is not woken by a background task and that the turn does not end on a background wait
   (the stable words, not the whole line), and no line is for history. The existing structure tests
   (2 to 4 means, at most 160 characters a line, no history word, `untested` prints the sentence, one
   heading in `docs/proofs/t3code.md` per capability) pass on the new text. The Claude Code and
   Copilot rows are untouched (the PR's diff shows it; no test keeps a copy of their text).
2. The same file: `docs/proofs/t3code.md`'s `## end-turn-background` section is read at the head and
   names the lost notice and both things not tried (one assertion on the stable words), so the
   proof file cannot drop back to one word.
3. `skills/chantier/scripts/cli/tests/test_help_topics.py`: `test_every_topic_resolves_on_both_hosts`
   covers `claude` and `copilot` only; it is renamed and takes `t3code` too, so every host map of
   `topics.json` (the four new ones included) resolves on all three hosts and every file exists and is
   not empty. `test_every_topic_file_has_a_topic` (every file of `topics/` is read by a topic) and
   `test_every_topic_holds_a_text_of_its_own` stay green with the new files.
4. The same file, one parametrized case: `help ci`, `help ci-beside-gate`, `help stack-gate` and
   `help trouble-gate` with `--host t3code` print the bounded-poll text and none of "wakes you",
   "end your turn", "end the turn", "in its own background shell"; with `--host claude` and `--host
   copilot` they print the wait text of today (the stable words "background shell" and "wakes you"
   or "wake" of each page) and none of the T3 Code page's. `help stack-make --host t3code` prints the
   T3 Code `stack-gate` page too.
5. The same file or a card test: the shared lines of `cr-driver.md`, `stack-driver.md` and
   `release-driver.md`, `topics/session-shell.md` and `topics/conflicts-early-push.md` contain none
   of "the end of the command wakes you" and "in its own background shell", read from the files at
   the head; each of the three cards still points to `help ci` or `host end-turn-background`.
   `test_brief_bytes.py` and `test_every_help_pointer_of_the_cards_names_a_topic` pass unchanged.
6. By hand at the head, not in the tests: `$CHANTIER help ci --host t3code` prints the bounded poll;
   `$CHANTIER help ci --host claude` prints today's paragraph, compared with `main`'s `ci.md` first
   paragraph; `$CHANTIER host end-turn-background` in a session whose host is `t3code` (the
   `T3CODE_THREAD_ID` variable set, or a batch recorded on `t3code`; `host` takes no `--host`)
   prints the new row and the sentence that the path was never tried for real here; the proof of
   area 5, on Windows and on a POSIX shell, reported in the PR; `just check` green.

Gates (`AGENTS.md`): `just check` before hand-back (Linux, macOS and Windows) and before the first
push. The change is cards, host row data, topics and docs, with tests, and no change under
`skills/chantier/scripts/cli/src/` or `evals/kit/`: no `just eval-dry-run` (a cards-only change
does not owe it). A change to the cards owes the long gate: the pipeline's `just scenario
(ubuntu-latest)` job, green at the PR's head before the PR is called ready, and the Windows run
(`chantier gate <cr> scenario`) at its head before it is called ready to merge, as the rules say
for the batch's kind (parallel, series or stack). No `hooks/` or `types/` change, so no `just mod`;
no board pane change, so no screenshot. The plugin text stays English.

## Open questions for the Chief of Staff

None. Every point is decided in `02-answers.md` (Q1 to Q15), or is a rule of the pattern of Q14
(state only what the CLI does, file the rest as a separate CR) that the answers set.
