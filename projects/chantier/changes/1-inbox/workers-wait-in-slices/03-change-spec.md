# Workers wait for a long command in slices, so their cache stays warm

## Goal

A chantier worker (Coder, Verifier, Inspector and the other subagents) that waits more than
5 minutes on one foreground command loses its prompt cache: its next call writes its whole context
again, at the user's cost. After this change, a worker starts a command that may last more than
4 minutes once, then waits for it in calls of 4 minutes at most, so that each call finds the cache
still warm. Nothing changes for a shorter command, and the gates still give the same proof: the
command and its real exit code.

The study simulated a gain of $0.73 per CR (Coder 0.49, Verifier 0.20, Inspector 0.04) for about
7 more small calls per CR. It is a simulation: batch-38, where this CR goes first, is its real trial.
At that batch's close the owner decides from the costs whether to keep the rule.

## Why

- A worker is a native Claude Code subagent whose cache lasts 5 minutes. Batch-37, as the study read
  it: 70 waits of 8 to 10 minutes in 14 of 16 CRs. Whole contexts written again: Coder 54 ($9.49),
  Verifier 21 ($4.06), Inspector 5 ($0.77).
- The commands behind them: the long gate, `just check-changed`, `just scenario`, `just test`,
  `pytest`, `gh pr checks`, `gh run watch`, and `sleep`.
- The method was measured on 2 models by an earlier campaign on T3 Code: a command in a background
  shell, waited for in foreground slices of 255 s, kept the cache through a simulated 15-minute
  build. The cache was warm at 291 s and cold at 311 s.
- The rule in force forbids it: `help worker-shell` says "No `sleep`, no polling loop, no background
  task: run what you wait for in the foreground."

**The owner's technical limit, and why this does not meet it.** The owner withdrew this CR from
batch-37 because a subagent's background command does not wake it. Nothing here relies on a wake: the
worker stays in its turn and looks for the end itself, in foreground calls.

## What changes

### 1. `skills/chantier/references/topics/worker-shell.md`: the rule and its one exception

The first bullet keeps its rule (no `sleep`, no polling loop, no background task; what you wait for
runs in the foreground), its Verifier's probe and its `gate <cr> --stop`. It gains one exception, for
a command that may last more than 4 minutes. The page must say all of this; the wording is the
Coder's:

1. **Start it once**, as a host background shell, with a time limit above the time it may take (the
   host's default for a background command is 30 minutes).
2. **Its output goes to a file of its own**, new for each run, in the CR's `work/gates/` (created if
   missing). The name does not end in `.log`: see "The file's name" below.
3. **The same shell writes the real exit code** as the last line of that file, after the command
   ends, with a marker that the command's own output will not hold. The code is the command's, not a
   pipe's or the `echo`'s.
4. **Wait in foreground calls of 4 minutes at most each**, one wait per call. A call returns as soon
   as the end line is there, else near its 4 minutes: shorter waits only add calls. The call's own
   time limit is set above the wait, since the shell tool's default is 2 minutes.
5. **No end line means still running**: wait again, never start the command again. If the shell has
   ended with no end line, there is no result: say so, never report a pass.
6. **Never end the turn while it runs**: the host can stop a subagent's background shell at the
   subagent's final reply, and no message can be counted on to wake it.

The page gives the start and the wait in a form that can be copied, for Git Bash and for Windows
PowerShell 5.1. The two forms below were tried on 2026-12-27 on Windows, on a quick command that
exits 3 with no final newline; both files ended with `wait-end exit=3`. They are a starting point,
not a required text:

```sh
<command> > "$L" 2>&1; printf '\nwait-end exit=%s\n' "$?" >> "$L"
```

```powershell
<command> *> $L; "`nwait-end exit=$LASTEXITCODE" >> $L
```

The wait looks for the end line first and sleeps after, in a bounded loop: Claude Code can refuse a
call that starts with a bare `sleep`. The loop itself was not tried with a real wait.

**`$CHANTIER gate`** is waited for in the same way. Its own log, its record and its queue do not
change, and it is still stopped only with `gate <cr> --stop`. A forge watch that may last more than
4 minutes (`gh pr checks --watch`, `gh run watch`) follows the rule too.

**The file's name.** A brief's "last gate log" (`_gate_log` in `commands/facts.py`) and the status
page's "long gate log" (`_documents` in `status/views.py`) both take the last `*.log` of
`work/gates/` by name. A worker's file named `*.log` there could be shown as the long gate's log. With
another ending, such as `.txt`, no CLI code changes; the folder is already ignored by git.

**Words the existing tests refuse on this page** (`tests/test_help_pages.py`,
`tests/test_help_topics.py`): "in its own background shell", "the end of the command wakes you",
"pending", "user's", `--body-file` and `CHANTIER_ROOT`. The new text avoids them; the tests stay.

### 2. The cards' `Shell:` line and the topic's trigger

The page alone is not enough: the Coder, with two thirds of the gain, read `help worker-shell` 44
times in 456 sessions. The trigger must name the case where the worker meets it.

- In the 11 cards that hold the line (`coder`, `conflict-resolver`, `debugger`, `demo-driver`,
  `inspector`, `investigator`, `retro-critic`, `spec-critic`, `spec-writer`, `study-reviewer`,
  `verifier`), "read `help worker-shell` before a wait or a background task" also names a command
  that may last more than 4 minutes. The line stays the same in all of them.
- `skills/chantier/references/topics.json`: the `worker-shell` trigger names the same case.

### 3. `skills/chantier/references/inspector.md`

"Write nothing: your reply is the output." gains one exception: the output file of a command waited
for in slices, in the CR's `work/gates/`. The Inspector still writes nothing in the worktree and no
report.

### 4. The `Gate:` line

Its form in `coder.md` does not change. The page says what it holds after a wait in slices: the
command itself, not the shell around it, with `pass` only on exit code 0, else `fail:` and the first
failing line, read from the file.

### 5. Size ceilings

The tests named in this specification are in `skills/chantier/scripts/cli/tests/`.

On 2026-12-28 `references/` holds 753,449 bytes for `REFERENCES_TOTAL` 754,000, and the topics 396,642
for `TOPICS_TOTAL` 396,700 (`tests/test_help_topics.py`, line ends counted as LF). The change will
not fit without a cut. The Coder first removes text that says the same thing twice; what is still
over raises the ceiling in the same PR, with its comment line, as for `BRIEF_BYTES`
(`tests/test_brief_bytes.py`).

## Unchanged

- A command that lasts 4 minutes or less runs in the foreground, in one call.
- Which gates each role runs, and who runs them.
- `review-step.md`: a project's added review step still writes no file, does not `sleep` and runs no
  background shell.
- The CLI, `hooks/`, the agent files of both hosts and the models. The cards are shared by the
  hosts, so the rule reads the same on Claude Code, T3 Code and Copilot.

## Decisions

- **slices-choices** (2026-12-28, accepted by the owner, "Oui"): this CR goes first in batch-38, so
  the batch is its trial; at the close the owner decides from the costs whether to keep the rule; a
  project's added review step stays outside the rule.
- **slices-back** (the owner, 2026-12-27, "Oui, prends-la"; restatement accepted): workers wait in
  slices of 4 minutes at most, only for a command that lasts longer, with one real trial measured in
  cost. Destination: batch-38. It replaces **slices-withdrawn** (2026-12-24, withdrawn from batch-37
  as a technical limit).
- **slices-open**: slices of 4 minutes at most, only for a command that may last more than 4 minutes;
  no 1-hour cache for workers (simulated, and worse); one real trial in a batch, read in
  `chantier cost`. These were recommendations; the owner accepted the slices and the trial in
  slices-back. The refusal of the 1-hour cache was not in that restatement.
- **eleven-answer** and **handover** (2026-12-24): the scope is `intake/request.md`, and the Chief of
  Staff specifies the CR. Their destination, batch-37, no longer holds.
- From the request, kept whole: the worker never ends its turn while the command runs; the `Gate:`
  line holds the command and its real exit code; the output goes to `work/gates/`.

The background shell, the file's ending, the card trigger and the Inspector's exception are this
specification's way to meet those decisions, not answers of the owner's.

## Out of scope

- The cache lifetime of subagents: the owner handles it in another CR.
- A new CLI command that waits, or a wrapper that slices a command.
- The waits of a Driver or a steering session (`ci-wait*`, `session-shell`).
- A project's added review step.
- The eval kit. Its closing eval has no such wait and cannot show the gain; its "waits" figure may
  rise, as it counts `sleep`.

## Evidence

A check on a shipped page, card or `topics.json` reads that file at the head under test, not a copy.

- **C1**: `$CHANTIER help worker-shell` prints the general rule and the exception with its six points
  (once, own file, exit code, 4 minutes at most, still running, never end the turn). A test reads the
  shipped page for the 4-minute limit and the "never start it again" rule; the existing tests on the
  page pass.
- **C2**: a test reads the 11 shipped cards and `topics.json`: each trigger names a command that may
  last more than 4 minutes, and the `Shell:` line is the same in the 11 cards. `review-step.md` is not
  in the diff.
- **C3**: the shipped `inspector.md` holds the exception to "Write nothing", for that file only.
- **C4**: in Git Bash on Windows, the page's form as printed runs a command of more than 5 minutes that
  passes and one that fails with a code other than 1. For each: one start, every wait at 4 minutes at
  most, a wait that returns soon after the end, and the true exit code read by a later call.
- **C5**: the same as C4 in Windows PowerShell 5.1.
- **C6**: a worker subagent on Claude Code follows the page on a command of more than 5 minutes. Its
  transcript shows one start, no end of turn before the result, a `Gate:` line with the command and its
  real result, and no call that writes the whole context again during the wait.
- **C7**: with a long-gate log and a later worker's file both in `work/gates/`, the brief's "last gate
  log" and the status page's "long gate log" still name the long gate's.
- **C8**: the size tests pass; each ceiling raised has its comment line in the same PR.
- **C9**: the project's gates: the PR's `check` and `eval-dry-run` jobs and
  `just scenario (ubuntu-latest)` are green at its head, and the local long gate `scenario` passes on
  Windows as the batch's mode asks. No `just mod`: neither `hooks/` nor `types/` changes.

By host, what is proved and what is not:

- **H1**: Claude Code on Windows: C4, C5 and C6.
- **H2**: T3 Code with the Claude provider, whose workers are native subagents too: the earlier
  campaign proved the method; the PR says whether C6 was also run there.
- **H3**: Copilot: never tried, and `chantier cost` does not measure its expired caches. The PR says
  "not tried" unless it was run.
- **H4**: Linux and macOS: never tried with a real wait. The PR says so unless it was run.

## After the merge: the trial, batch-38

Workers read the cards from the main checkout, so the rule acts only on workers started once this CR
is merged there. The trial is not a condition of the merge, and the CR's Driver does not run it.

- **T1**: `$CHANTIER cost --batch 38 --by role --explain`, run **before** `$CHANTIER close`: `cost`
  reads only the batch that is open, and answers `unknown batch` for a closed one. The figures to
  compare with are batch-37's, read on 2026-12-27 before its close; they can no longer be read again
  with `cost`. Calls after the cache expired: Coder 175 of 3,743 (4.7%), Verifier 50 of 3,088 (1.6%),
  Inspector 26 of 1,203 (2.2%). They count every expired cache, so they are higher than the study's
  54, 21 and 5, which count only the waits it studied. The cost per CR of these roles is read with
  them. The report names the CRs whose workers started before this CR's merge: they do not follow the
  rule.
- **T2**: the trial's worker transcripts are read for the request's three risks: a command started
  twice, a worker that polls too often (waits well under 4 minutes on a command still running), and an
  exit code lost or wrong.
- **T3**: at the close, the owner gets T1 and T2 and decides whether to keep the rule. No threshold is
  set. Removing it is a new CR.

## Sources

- `intake/request.md` and `02-answers.md` of this CR.
- `changes/5-archives/261227-0808-study-fuse-command-sequences/work/study-report.md`, proposal 1 (the
  request names its former place in the inbox).
- `changes/5-archives/261227-0808-help-topics-by-real-use`: how often each role read the page.
- `changes/2-backlog/P2/keep-the-prompt-cache-warm-in-chantier-s/work/measures/results.md`: the
  earlier campaign.

## Questions for the Chief of Staff

1. **Do batch-38's other CRs wait for this one's merge?** The answers say it goes first, not that the
   others wait. Recommended: they do not wait; it takes the first slot, and T1 names the CRs whose
   workers started before its merge.
