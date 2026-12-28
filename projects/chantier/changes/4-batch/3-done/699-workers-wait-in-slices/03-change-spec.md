# Workers wait for a long command in slices, so their cache stays warm

## Goal

A chantier worker that waits more than 5 minutes on one foreground command loses its prompt cache:
its next call writes its whole context again, at the user's cost. After this change, the five roles
that run tests or long checks (Coder, Verifier, Inspector, Debugger, Conflict resolver) start a
command that may last more than 4 minutes once, then wait for it in calls of 4 minutes at most, so
that each call finds the cache still warm. This holds on Claude Code and T3 Code. Nothing changes for
a shorter command, for `$CHANTIER gate`, for the other roles or on Copilot. The checks still give the
same proof: the command and its real exit code.

The study simulated a gain of $0.73 per CR (Coder 0.49, Verifier 0.20, Inspector 0.04) for about
7 more small calls per CR. That figure counts the waits on the long gate, which stay as they are, so
the owner accepted a smaller gain; how much smaller was not computed. Batch-38, where this CR goes
first, is its real trial. At that batch's close the owner decides from the costs whether to keep the
rule.

## Why

- A worker is a native Claude Code subagent whose cache lasts 5 minutes. Batch-37, as the study read
  it: 70 waits of 8 to 10 minutes in 14 of 16 CRs. Whole contexts written again: Coder 54 ($9.49),
  Verifier 21 ($4.06), Inspector 5 ($0.77).
- The commands behind them: `just check-changed`, `just scenario`, `just test`, `pytest`,
  `gh pr checks`, `gh run watch`, `sleep`, and the long gate (out of this rule).
- An earlier campaign on T3 Code measured the method on 2 models: a command in a background shell,
  waited for in foreground slices of 255 s, kept the cache through a simulated 15-minute build. The
  cache was warm at 291 s and cold at 311 s.
- The rule in force forbids it: `help worker-shell` says "No `sleep`, no polling loop, no background
  task: run what you wait for in the foreground."

**The owner's technical limit, and why this does not meet it.** The owner withdrew this CR from
batch-37 because a subagent's background command does not wake it. Nothing here relies on a wake: the
worker stays in its turn and looks for the end itself, in foreground calls.

## What changes

### 1. `skills/chantier/references/topics/worker-shell.md`: the rule and its one exception

The first bullet keeps its rule (no `sleep`, no polling loop, no background task; what you wait for
runs in the foreground), its Verifier's probe and its `gate <cr> --stop`. It gains one exception, for
a command that may last more than 4 minutes. The wording is the Coder's; the page must say all of
this.

**Who, where and what:**

- **For**: Coder, Verifier, Inspector, Debugger, Conflict resolver.
- **Not for**: the other roles that read this page (demo-driver, investigator, spec-writer and the
  critics and reviewers), nor a project's added review step. The page names who is excluded.
- **Hosts**: Claude Code and T3 Code. On Copilot, where the method was never tried, the rule of the
  first bullet holds whole. One page serves the three hosts and names them in its text: no host map is
  needed in `topics.json`.
- **Not `$CHANTIER gate`**: it is run and waited for as today, whatever its length.
- A forge watch that may last more than 4 minutes (`gh pr checks --watch`, `gh run watch`) follows
  the exception.

**How:**

1. **Start it once**, as a host background shell, with a time limit set above the time it may take.
   The page sets a ceiling on that limit: 2 hours (question 2).
2. **Its output goes to a file of its own**, new for each run, in the CR's `work/gates/` (created if
   missing). The name does not end in `.log`: see "The file's name" below.
3. **The same shell writes the real exit code** as the last line of that file, after the command
   ends, with a marker that the command's own output will not hold. The code is the command's, not a
   pipe's or the `echo`'s.
4. **Wait in foreground calls of 4 minutes at most each**, one wait per call. A call returns as soon
   as the end line is there, else near its 4 minutes: shorter waits only add calls. The call's own
   time limit is set above the wait. The page sets no ceiling on the total wait.
5. **No end line means still running**: wait again, never start the command again. The same holds for
   a foreground command that the host moved to the background at its time limit (seen on T3 Code,
   `docs/proofs/t3code.md`): it is still running, so no second copy.
6. **A command that hangs**: the worker waits until the background shell's time limit. A shell that
   has ended, or passed its limit, with no end line gives no result: the worker says so and never
   reports a pass.
7. **Never end the turn while it runs.** The page says this holds whatever the `end-turn-background`
   host row says. That row is printed in the worker's brief, and on Claude Code it says "a background
   shell's end wakes the subagent". A trial on Claude Code saw the opposite: the task was killed at
   the subagent's final reply, and no notice followed (source: "Tried" in
   `changes/2-backlog/P2/keep-the-prompt-cache-warm-in-chantier-s/intake/request.md`). The page names
   that trial in a few words, without the planning path. The host rows do not change.

**Host behaviour to check, not to assume.** These were seen on Claude Code and are not proved in the
repository: a background command's default limit of 30 minutes, the shell tool's default limit of
2 minutes, and the refusal of a call that starts with a bare `sleep`. C4 to C6 record what is seen. The
page states such a figure only as C4 to C6 saw it.

**The form to copy.** The page gives the start and the wait for Git Bash and for Windows PowerShell
5.1. The two starts below were tried on 2026-12-27 on Windows, on a quick command that exits 3 with no
final newline; both files ended with `wait-end exit=3`. They are a starting point, not a required
text:

```sh
<command> > "$L" 2>&1; printf '\nwait-end exit=%s\n' "$?" >> "$L"
```

```powershell
<command> *> $L; "`nwait-end exit=$LASTEXITCODE" >> $L
```

The wait looks for the end line first and sleeps after, in a bounded loop. That loop was not tried
with a real wait.

**The file's name.** A brief's "last gate log" (`_gate_log` in `commands/facts.py`) and the status
page's "long gate log" (`status/views.py`) both take the last `*.log` of `work/gates/` by name. A
worker's file named `*.log` there could be shown as the long gate's log. With another ending, such as
`.txt`, no CLI code changes; the folder is already ignored by git.

**Words the existing tests refuse on this page** (`tests/test_help_pages.py`,
`tests/test_help_topics.py`): "in its own background shell", "the end of the command wakes you",
"pending", "user's", `--body-file` and `CHANTIER_ROOT`. The new text avoids them; the tests stay.

### 2. The five cards' `Shell:` line and the topic's trigger

The page alone is not enough: the Coder, with two thirds of the simulated gain, read
`help worker-shell` 44 times in 456 sessions. The trigger must name the case where the worker meets it.

- `coder.md`, `verifier.md`, `inspector.md`, `debugger.md`, `conflict-resolver.md`: "read
  `help worker-shell` before a wait or a background task" also names a command that may last more than
  4 minutes. The line stays the same in the five.
- `demo-driver.md`, `investigator.md`, `retro-critic.md`, `spec-critic.md`, `spec-writer.md`,
  `study-reviewer.md`: the line does not change.
- `skills/chantier/references/topics.json`: the `worker-shell` trigger, which all 11 roles share,
  names the same case and says it is for the roles that run tests.

### 3. `skills/chantier/references/inspector.md`

"Write nothing: your reply is the output." gains one exception: the output file of a command waited
for in slices, in the CR's `work/gates/`. The Inspector still writes nothing in the worktree and no
report.

### 4. The `Gate:` line

Its form in `coder.md` does not change. The page says what it holds after a wait in slices: the
command itself, not the shell around it, with `pass` only on exit code 0, else `fail:` and the first
failing line, read from the file.

### 5. Size ceilings

Measured on 2026-12-28 at `3988a0c7`, line ends counted as LF. The tests are in
`skills/chantier/scripts/cli/tests/`.

| Figure | Now | Ceiling | Left |
|---|---|---|---|
| `BRIEF_BYTES["coder"]` | 4,389 | 4,400 | 11 |
| `BRIEF_BYTES["conflict-resolver"]` | 4,190 | 4,200 | 10 |
| `BRIEF_BYTES["verifier"]` | 9,194 | 9,200 | 6 |
| `BRIEF_BYTES["debugger"]` | 3,937 | 4,000 | 63 |
| `BRIEF_BYTES["inspector"]` | 5,214 | 5,700 | 486 |
| `TOPICS_TOTAL` | 396,642 | 396,700 | 58 |
| `REFERENCES_TOTAL` | 753,449 | 754,000 | 551 |

The new trigger will cross the first three (`test_brief_bytes.py`) and maybe the Debugger's; the page
will cross `TOPICS_TOTAL` and likely `REFERENCES_TOTAL` (`test_help_topics.py`). The Coder cuts first,
text that says the same thing twice; what is still over raises the ceiling in the same PR, with its
comment line.

## Unchanged

- A command that lasts 4 minutes or less runs in the foreground, in one call.
- `$CHANTIER gate`: how it is run, waited for and stopped, its log, record and queue.
- Which gates each role runs, and who runs them.
- `review-step.md`: a project's added review step still writes no file, does not `sleep` and runs no
  background shell.
- The CLI, `hooks/`, the host rows, the agent files of both hosts and the models.

## Decisions

- **slices-critic** (2026-12-28, accepted by the owner, "ok mais avance stp"):
  1. only Coder, Verifier, Inspector, Debugger and Conflict resolver wait in slices; the other cards
     keep today's line; the page says who is excluded, a project's review step included;
  2. `$CHANTIER gate` is not sliced, and the gain is accepted as smaller than the study's figure;
  3. on a command that hangs, the worker waits to the background shell's time limit, then reports no
     result; the page sets a ceiling on that limit;
  4. Copilot keeps today's rule;
  5. no ceiling on the total wait; the trial reports any wait above 80 minutes.
- **slices-critic-fixes** (2026-12-28, from the spec critic, no owner decision needed): the host
  figures marked as seen and not proved (section 1); the `BRIEF_BYTES` ceilings (section 5); "never
  end the turn" above the host row (section 1, point 7); batch-37's baseline kept as a file (T1); what
  remains in the backlog CR ("Out of scope").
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

The background shell, the file's ending, the card trigger, the Inspector's exception and the single
page for the three hosts are this specification's way to meet those decisions, not answers of the
owner's.

## Out of scope

- The cache lifetime of subagents: the owner handles it in another CR.
- A new CLI command that waits, or a wrapper that slices a command.
- `$CHANTIER gate`, Copilot, and the roles and review steps named above.
- The waits of a Driver or a steering session (`ci-wait*`, `session-shell`).
- The eval kit. Its closing eval has no such wait and cannot show the gain; its "waits" figure may
  rise, as it counts `sleep`.
- `2-backlog/P2/keep-the-prompt-cache-warm-in-chantier-s`, which this CR does **not** close. There
  remain: the command that slices itself, with no instruction to the worker; the settings that give a
  subagent a 1-hour cache; the compaction settings; Copilot, Linux and macOS, never tried; and its own
  open decision on what it delivers.

## Evidence

A check on a shipped page, card or `topics.json` reads that file at the head under test, not a copy.

- **C1**: `$CHANTIER help worker-shell` prints the general rule and the exception: the five roles, who
  is excluded, the hosts, `$CHANTIER gate` left out, and the seven points of "How". A test reads the
  shipped page for the 4-minute limit, the "never start it again" rule, the ceiling on the background
  shell's limit and the exclusion of `gate`; the existing tests on the page pass.
- **C2**: a test reads the shipped cards and `topics.json`: the `Shell:` line names a command that may
  last more than 4 minutes and is the same in the five cards; it does not name it in the six others;
  the trigger names it. The six other cards and `review-step.md` are not in the diff.
- **C3**: the shipped `inspector.md` holds the exception to "Write nothing", for that file only.
- **C4**: in Git Bash on Windows, the page's form as printed runs a command of more than 5 minutes that
  passes and one that fails with a code other than 1. For each: one start, every wait at 4 minutes at
  most, a wait that returns soon after the end, and the true exit code read by a later call. The proof
  records the default limits seen and whether a bare `sleep` is refused.
- **C5**: the same as C4 in Windows PowerShell 5.1.
- **C6**: a worker subagent on Claude Code, given the page at the head under test, follows it on a
  command of more than 5 minutes. Its transcript shows one start, no end of turn before the result, a
  `Gate:` line with the command and its real result, and no call that writes the whole context again
  during the wait. The proof records the host behaviour seen, as in C4.
- **C7**: with a long-gate log and a later worker's file both in `work/gates/`, the brief's "last gate
  log" and the status page's "long gate log" still name the long gate's.
- **C8**: the size tests pass; each ceiling raised (section 5) has its comment line in the same PR.
- **C9**: the project's gates: the PR's `check` and `eval-dry-run` jobs and
  `just scenario (ubuntu-latest)` are green at its head, and the local long gate `scenario` passes on
  Windows as the batch's mode asks. No `just mod`: neither `hooks/` nor `types/` changes.
- **C10**: a command that never ends, started by the page's form with a short limit (over 4 minutes):
  the waits go on to the limit, the file has no end line, and the result reported is "no result",
  never a pass. The proof records what the host does to the shell at its limit.

Host matrix, what each host must show and what is proved:

- **H1**: Claude Code on Windows, the exception applies: C4, C5, C6 and C10.
- **H2**: T3 Code with the Claude provider, the exception applies; its workers are native subagents
  too, and the earlier campaign proved the method there. The PR says whether C6 was also run there.
- **H3**: Copilot, today's rule applies: C1 shows that the page says so. No run is owed.
- **H4**: Linux and macOS: never tried with a real wait. The PR says so unless it was run.

## After the merge: the trial, batch-38

Workers read the cards from the main checkout, so the rule acts only on workers started once this CR
is merged there. The trial is not a condition of the merge, and the CR's Driver does not run it.

- **T1**: `$CHANTIER cost --batch 38 --by role --explain`, run **before** `$CHANTIER close`: `cost`
  reads only the batch that is open, and answers `unknown batch` for a closed one. It is compared with
  batch-37's figures, kept in `work/batch-37-baseline.md` of this CR's folder. That file does not exist
  yet: the Chief of Staff saves it before the CR joins the batch (this role writes no other file). It
  holds the table below, read on 2026-12-27 before batch-37's close.

  | Batch-37, role | Calls | After the cache expired | Share |
  |---|---|---|---|
  | Coder | 3,743 | 175 | 4.7% |
  | Verifier | 3,088 | 50 | 1.6% |
  | Inspector | 1,203 | 26 | 2.2% |

  These count every expired cache, so they are higher than the study's 54, 21 and 5, which count only
  the waits it studied. The other two roles have no recorded figure here. The report gives batch-38's
  cost per CR of the five roles, and names the CRs whose workers started before this CR's merge: they
  do not follow the rule.
- **T2**: the trial's worker transcripts are read for the request's three risks: a command started
  twice, a worker that polls too often (waits well under 4 minutes on a command still running), and an
  exit code lost or wrong. The report also lists every total wait above 80 minutes, the point past
  which the campaign found that slices cost more than one expired cache.
- **T3**: at the close, the owner gets T1 and T2 and decides whether to keep the rule. No threshold is
  set. Removing it is a new CR.

## Sources

- `intake/request.md` and `02-answers.md` of this CR.
- `changes/5-archives/261227-0808-study-fuse-command-sequences/work/study-report.md`, proposal 1 (the
  request names its former place in the inbox).
- `changes/5-archives/261227-0808-help-topics-by-real-use`: how often each role read the page.
- `changes/2-backlog/P2/keep-the-prompt-cache-warm-in-chantier-s`: `work/measures/results.md` (the
  earlier campaign) and `intake/request.md` (the trial of a subagent's background task).

## Questions for the Chief of Staff

1. **Do batch-38's other CRs wait for this one's merge?** The answers say it goes first, not that the
   others wait. Recommended: they do not wait; it takes the first slot, and T1 names the CRs whose
   workers started before its merge.
2. **What is the ceiling on the background shell's time limit?** The answers ask for one and give no
   value. Recommended, and written in section 1: 2 hours, the longest limit Claude Code's shell tool
   offered on 2026-12-28. A ceiling under 80 minutes would cut the long waits that the trial must
   report. The cost: a command that hangs can hold its worker for up to 2 hours.
