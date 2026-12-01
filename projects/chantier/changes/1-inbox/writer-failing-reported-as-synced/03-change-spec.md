# A failing surface writer is reported as failing, never as synced

## Goal

When the surface's writer cannot publish, `chantier sync`, `chantier status` and `chantier preflight` say so: that it fails, since when, and with the last error. Nothing says "synced" while changes stay unpublished, and a batch does not start with a failing writer. The CR also looks for the cause of the failure of 2026-11-27 (see "Cause").

## What happened (the case)

On 2026-11-27 the surface's writer, in a board process started on 2026-11-24, failed at every cycle from 09:10 to 09:34 (38 cycles) with `…\projects\agentic-planning-surface is not inside a git repository (the surface)`, while `preflight` printed `P13 ok   the surface's writer runs: synced, pushed 09:07` and `sync` printed `writer: synced, pushed 09:07`, and the surface held unpublished changes. A restart of the board (new PID) published them at once. The same git check worked from the terminal of the session that had started the board.

## Cause: what the code shows, and what is not proved

Proved by reading the code (all under `skills/chantier/scripts/cli/src/chantier/`):

1. **The text** comes from `core/repo.py`, `Repo._external`: it runs `git rev-parse --show-toplevel` and `--git-common-dir` in a project's folder with `check=False`, and raises `ChantierError("<folder> is not inside a git repository (the surface)")` when either answers empty. `git()` (`core/git.py`) with `check=False` turns any git failure into an empty answer, so the text does not say why git answered nothing.
2. **The writer runs it at the start of every cycle**: `Writer._run` (`writer/cycle.py`) calls `Surface._projects()` (`writer/surface.py`), which builds a `Repo._external` for every folder of `projects/` that holds a `checkout.yml` or a `changes/`. One project's folder that git cannot read ends the whole surface's cycle, for every project, before the changes are even looked at.
3. **Why the state said synced.** `_projects()` is called before the `try` of `_run` that catches `Failed`; the error is a `ChantierError`, not a `Failed`, so it leaves `Writer.cycle` and reaches `WriterThread._run` (`writer/loop.py`), which calls `WriterLoop.note_error` → `Writer.note_error`. That method records `failure` (`step` 0, `text`, `cycles`) and publishes, but never changes `state`, `reason` or `text` of the entry, and does not refresh `pending` or `ahead` (the reads that set them come after `_projects()`). `Writer.cycle`'s `finally` stamps `last_cycle` whatever happened. So the entry kept the state of the last good cycle, `synced`, with a fresh `last_cycle` and a `pending` of 0. `lines.state_line` and P13 (`lines.LIVE_STATES`) read `state` only and never `failure`, hence "synced, pushed 09:07" for 24 minutes. The same hole holds for any exception a cycle raises outside `Failed` (an `OSError`, a `ChantierError` of another reader), not only this one.
4. For a git step that fails with `Failed` (a hook, a refused commit), the writer already works: `pending` at the first cycle, `blocked (git-error)` from the second, one `sync-blocked@1` line (`test_a_failed_git_step_waits_a_cycle_then_blocks_once_and_resumes`).

Not proved, and the CR looks for it: **why git answered nothing in that folder** for 24 minutes in a process started three days earlier, while a terminal of the same machine read it. The two candidates the code allows: (a) a state the long-lived process carried and a fresh one does not (a `GIT_*` variable of the environment it was started in, which `git()` passes on with `os.environ`, or the working folder it was started from); (b) a transient condition of that folder (a lock, an ownership or `safe.directory` refusal, a path git could not read) that `check=False` hid. The CR tries to reproduce each, in a test where it can. It records in its PR what it found, and which of the two it proved or ruled out. A cause it proves, it fixes. A cause it cannot prove, it states as not proved; the reporting defect above is the delivery in either case. The look is time-boxed: if the cause stays unfound after it, the PR's Known gaps say so, with what was tried, and the rest ships (the cause of 2026-11-27 is expected to stay unfound).

When the cause stays unproved, `Repo._external`'s refusal may carry git's own message (its standard error) after the existing text, in the message only: the condition that raises, the exception type and the text's first part (`<folder> is not inside a git repository (the surface)`) do not change, so no command's behaviour changes. This is what makes the next occurrence say why git answered nothing; it needs `Repo._external` to read the stderr that `git(check=False)` drops today. Tests that match the old text by prefix keep passing; one that matches it whole is changed with it.

## What changes

### 1. The writer's cycle never leaves a failure unreported (`writer/cycle.py`, `writer/loop.py`)

- A cycle that raises any exception (not only `Failed`) is told in the entry as a failed cycle, in the same way as a failed git step: `failure` is recorded or counted (`cycles` rises while the step and the text are the same), the state is no longer `synced`, the reason is `git-error`, the text is the exception's text cut as `rec.cut` does, and the `sync-blocked@1` line is appended once per episode and `sync-resumed@1` when a cycle completes again, as for a failed git step today. `last_cycle` is still stamped at the end of the cycle.
- A cycle that raised before the writer read the surface's changes (the incident's case: `_projects()` raised) shows `blocked` (reason `git-error`) at the first such cycle, not after a second one: the writer cannot say whether changes are pending, and the surface is not being published. The git step's "wait a cycle" rule (`pending` at the first, `blocked` at the second, `CYCLES_TO_BLOCK`) stays for a failed git step, unchanged. `pending` and `ahead` are not left from an earlier cycle as if they were read now: the entry does not carry the old values as current while the cycle did not read them.
- The first cycle that completes after the failures ends the episode: state back to `synced` or `pending` by the existing rule, `failure` back to `null`.

### 2. The `writer:` line says since when, how many cycles and the last error (`writer/lines.py`)

- `lines._blocked` (the line `sync`, `status`, `seat` and P13 all print through `lines.state_line` and `commands/writer_line.py`) adds the time the failure began (the entry's `since`, which `Writer._set` moves only when the state or the reason changes) and, for `git-error` and `path-too-long`, the count of cycles in a row when the entry holds it (`failure.cycles`). Shape: `writer: blocked (git-error) since 09:10, 38 cycles: <last error>; for the Chief of Staff: <way out>`. The exact words are the CR's, the three facts are fixed.
- The `git-error` way out in `hub/sync_text.WAY_OUT` keeps its meaning. It says, besides, that a writer started before the fix may need `$CHANTIER serve --restart` (the Chief of Staff runs it on the user's yes, as the cards say), only if the CR proves that a long-lived process is a cause; otherwise it is left unchanged.
- No new state is kept: `since`, `failure.cycles` and `failure.text` are already in the entry. The failing line (`blocked`, which a raised cycle reaches at the first cycle and a failed git step at the second) says `since HH:MM` and the last error, in the owner's night default wording `failing since HH:MM: <last error>` or the shape above; the "synced" word is never printed while paths are pending.
- `STATUS.json`'s `writer` (`status/write.py`, `_picked(writer, ("pid", "state", "text"))`) adds `since`, so the dashboard reads the same facts as the line.

### 3. P13 goes red (`commands/preflight.py`, `_check_writer`)

- P13 passes with `ok` for `synced`, `pending` and `syncing` as today. When the writer's state is `blocked` (every reason) or `stopped`, P13 is a `FAIL`, not a `warn`: it makes `preflight`'s report not ok, so the Chief of Staff does not start a batch on it. Its line is the `writer:` line of section 2. `offline`, `conflict` and `off` (no writer running) stay `warn` as today, as do the other P13 lines (the surface's rules name its autosync tool or a hand pull or push). `_check_writer` passes `warn=` by state to `_Report.check`, which already takes it per call.
- `_check_writer`'s docstring ("Read-only, warn-only") and `LIVE_STATES`'s comment (`# P13's ok`) are corrected to say what they now do.

### 4. Cards and documents

- `skills/chantier/references/topics/writer.md`: the `blocked` bullet says that a `git-error` that lasts is a failing writer, the line gives since when and the last error, tell the user once per episode, and that P13 is red while it lasts.
- `skills/chantier/references/topics/writer-off.md`: only if the CR's change to P13 (red) makes its first bullet or its `asks "writer off"` rule say something false; otherwise unchanged.
- `docs/planning-modes.md` (the "Preflight P13 warns…" paragraph, section "The surface's writer"): says that P13 fails when the writer fails, besides its two warnings.
- `docs/server-api.md`: the `writer` entry of `board.get` already carries the whole entry; no change unless the CR adds a field to it (it adds none).

### 5. Not changed

- The web client (`clients/web/`), which shows `blocked` with its text already; the entry's states are unchanged, so its `DESIGN.md` is not touched.
- The surface server's writer's git commands, its cycle times, the journal's line types.

## Decisions of `02-answers.md`

- **Answer 1:** a writer that fails is reported as failing by `sync`, `status` and `preflight`, with since when and the last error (sections 1 and 2); nothing says "synced" while changes stay unpublished (section 1); the CR looks for the cause of the 2026-11-27 failure, the old board process being suspected, not proved ("Cause", with the two candidates and the rule that an unproved cause is said unproved).
- **Answer 2, writer-Q1, option A:** P13 goes red when the writer fails, so a batch does not start with a failing writer; `status` and `sync` show it too (sections 2 and 3).
- **Destination:** the running batch, batch-33.
- **Defaults for the night (2026-12-01), taken for the owner on « Stop les questions »:** no new state unless needed; after two failed cycles in a row the writer line says `failing since HH:MM: <last error>`, and "synced" never prints while paths are pending (sections 1 and 2); P13 goes red (section 3); the cause of 2026-11-27 stays unfound: said in Known gaps, and the rest ships; no automatic restart of the board (out of scope). General rules for the batch's stack: a card sentence only where an old one becomes false; an `AGENTS.md` edit only where a rule becomes false; tests parametrized in existing files (within the 30 s allowance of `just test`).
- **The Chief of Staff's five answers, taken for the owner (2026-12-01):** (1) a cycle that raised before reading the changes is `blocked` at once (section 1); (2) P13 is red for `blocked` and `stopped` only (section 3); (3) the forge hub's stale read of 08:26 is a separate CR (`forge-hub-missed-a-merge-the-watcher-nev`, same batch), not here; (4) a hung writer (`last_cycle` stale, state unchanged) is not here, Known gaps; (5) if the cause stays unproved, `Repo._external`'s refusal may carry git's stderr, in the message only (section "Cause").

## Out of scope

- The forge hub's reads: the project's last forge read dated from 08:26 on that morning (the hub, not the writer). Answer 3 of the Chief of Staff: a separate CR, `forge-hub-missed-a-merge-the-watcher-nev`.
- A writer that is alive but hung (a git call that never returns): its `last_cycle` goes stale with the state unchanged. Answer 4: not here. The PR's Known gaps say it is not covered.
- Starting, stopping or restarting the board by the CLI on its own: the restart stays the Chief of Staff's, on the user's yes.
- A change to `Repo._external`'s condition, exception type or the start of its text, or to any command's behaviour: only git's own message may be added to the text (answer 5).
- An automatic restart of the board when the writer fails.

## Evidence that proves it

Tests of the existing writer suite, few and parametrized (`just test` stays within its time), driven as the loop is driven (`rig.tick` calls `WriterLoop.poll`, which does not catch; the test calls `note_error` for what `WriterThread._run` catches, or drives `WriterThread` itself):

1. A cycle whose `_projects()` raises a `ChantierError` with the incident's text (the test replaces `Surface._projects`): after the first such cycle, the entry's state is `blocked` (`git-error`), not `synced`, its `failure` holds the text and `cycles` 1, then 2, 3 on the next cycles; `lines.state_line` for it says `blocked (git-error)` with a since and the text and, from the cycle the state is blocked, the cycle count; with changes pending in the surface, none of the `writer: synced` lines is printed. The case is parametrized with an `OSError`, to prove the hole is closed for any exception.
2. After the raise stops, the next cycle ends the episode: state `synced` (or `pending` with changes), `failure` `null`, and the journal holds one `sync-blocked@1` then one `sync-resumed@1`, as in `test_a_failed_git_step_waits_a_cycle_then_blocks_once_and_resumes`.
3. `test_p13_is_the_writer_check_and_never_fails_the_report` (`tests/test_writer_commands.py`) is renamed and changed: for `blocked` (each reason) and `stopped`, `P13 FAIL writer: …` and the report is not ok; for `synced`, `pending`, `syncing` it is `ok`; for `offline`, `conflict` and no writer it stays `warn` and the report stays ok.
4. `sync`, `status` and `seat`, run on a prepared failing entry, print the same `writer: blocked (git-error) since <hh:mm>…` line (they all call `lines.state_line`; one test over the three commands).
5. For the cause: a test, or a note in the PR with the command run, for each of the two candidates (a `GIT_DIR` or `GIT_WORK_TREE` in the writer's environment; a folder git refuses). It says which one reproduces the text, or that none does. If neither does, the PR's Known gaps say the cause is unfound; and, if `Repo._external` carries git's message, one test shows the message holds git's stderr and the text's start is unchanged.
6. `just check` passes on Linux, macOS and Windows. The CR changes the CLI's `src/`, so the Driver also runs `just eval-dry-run`, and the long gate (`scenario`) passes before the PR, as `AGENTS.md` says. No change to `hooks/` or `types/`.

## Known gaps (to be said in the PR)

- The cause of the failure of 2026-11-27 is expected to stay unfound; the PR says what was tried and that it is not proved.
- A hung writer (a git call that never returns, `last_cycle` stale with the state unchanged) is not detected here.
- The forge hub's stale read of that morning is another CR.

## Questions for the Chief of Staff

None: the five earlier questions are answered (see "Decisions of `02-answers.md`").
