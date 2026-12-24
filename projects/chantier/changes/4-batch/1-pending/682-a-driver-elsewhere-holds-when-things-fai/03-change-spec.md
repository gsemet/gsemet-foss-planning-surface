# A Driver on another machine holds when something goes wrong

## Goal

`run-drivers-on-other-t3-code-environment` lets a CR's Driver work from another machine, when all
goes well. This CR makes it hold when something fails: several long gates want the same machine, the
Board is away when a gate ends, the Driver is silent or only waiting, the clocks differ, or a
worktree is left behind there. In each case the user and the Foreman read what is true, and no
result is lost.

## Words, and what is there already

- **Main machine**: the one that runs the Chantier Board. **Elsewhere**: on another machine that
  logged in to the Board under a name, its **environment**.
- Code paths are under `skills/chantier/scripts/cli/src/chantier/`, cards under
  `skills/chantier/references/`.

The CR this one follows (`depends.json`) gives:

- `login --environment <name>`, and the Board's list of machines in `chantier/environments.json`, in
  its git folder, never published;
- `environment` and `places` (the paths there) on the CR's record, and one observation of the
  worktree sent with each command;
- a `gate` in three steps: the Board begins it, the Driver's machine runs it, the Board records it;
- and, to be replaced here: one long gate at a time on a machine elsewhere, `gate --stop` refused
  there, a 90-minute hold of the lease at each gate, and a gate whose result could not be sent
  (`NOT RECORDED on the Board`) has to run again.

Read the code at the branch's base first: names may differ from this text.

## Decisions of the user

The answers are in the `02-answers.md` of `run-drivers-on-other-t3-code-environment`.

| Decision | Answers |
|---|---|
| An unreachable Driver, a lease that lapses while it waits, and clocks that differ are seen and said clearly | Q37 |
| A Driver can be unreachable while the Board and the Foreman work: in the trial, a company proxy blocked its model | Q32 (a finding) |
| What holds when things go wrong is a CR of its own, after the path that works | Q52.2 |

**The rest is a choice of means**, to review at the PR.

## What changes

### 1. Several long gates on one machine

`long_gate.parallel` protects a machine: two full suites at once may break each other
(`commands/gate_lock.py`). So each machine counts its own runs, with the project's number.

- `gate_slots.py`, `gate_queue.py` and `gate_lock.py` take the folder that holds the locks and the
  queue: the planning folder on the main machine, as today; `chantier/elsewhere/` in the clone's git
  folder on another. The Board gives the number when a gate begins.
- A gate that finds no slot waits, as on the main machine. The order elsewhere is arrival order: the
  next merge and `--first` are known on the main machine only.
- `gate <cr> --stop`, typed by the Driver, stops that CR's gate there and records `stopped`, as today.
  Typed on the main machine, it answers that the gate is on `<name>`; so does `gate <cr> --first`.
- While a gate runs or waits there, its command renews the lease every 5 minutes, in place of the
  90-minute hold, and `status` says `gate running on <name>` or `gate queued on <name>`. If that
  machine goes down, the lease runs out within 10 minutes.

### 2. A result that could not be sent

When the Board does not answer at the end of a gate, the result is kept on the Driver's machine,
beside the locks. The command exits 4 and names what sends it:
`gate <cr> --resend --lease <n>`.

- `--resend` runs no gate. It sends every kept result of that CR, prints what was recorded, and
  removes a result only once the Board has it.
- The Board records a run once, whatever the number of sends, by its run id.
- A result whose lease was taken over since is refused as `claim lost` and stays on that machine.
- The head and base are those of the run, so a later commit changes nothing. The event's time is
  the Board's, at the reception.
- With nothing kept: `no result to send for <cr>`, exit 0.

### 3. What is seen of a Driver elsewhere

The Board keeps, in `chantier/environments.json`, the time of the last command heard from each
machine and for each CR there.

| Case | What `status` and `next --epoch` say |
|---|---|
| Working | `on Mac, heard 3 min ago` |
| Waiting for an answer, the lease run out | `on Mac, waiting: <what for>, since 12:10 UTC; lease not confirmed: it said it waits, it is not lost` |
| Silent, the lease run out | an item of `next --epoch`: `CR-101's Driver on Mac: not heard for 25 min, lease not confirmed since 12:10 UTC: message it; refused or no answer at the next wake: help remote-driver` |
| Clocks more than 60 s apart | `clock: Mac is 7 min ahead of the Board; lease times are the Board's`, in `status` and to the Driver |

- "Waiting" comes from an open `wait` of the CR, or from a `msg steering blocked` the steering
  session has not read yet.
- The client adds its machine's UTC time to the observation. Every stamp in the record and every
  lease decision uses the Board's clock only.
- For a Driver elsewhere, each lease line also gives the time left:
  `live until 12:10:00 UTC, 9 min left`.
- A `ready` or `blocked` hand-back from elsewhere also appends a journal line that wakes the
  Foreman's watcher. In the trial the host's completion notice did not arrive and 23 minutes were
  lost. It uses a `msg@1` line, so the published types do not change.
- When the Board does not answer the Driver, the client's error of today stays (exit 4). The Driver's
  topic says what to do: commit, one more try, then tell the Foreman by the host's means.

### 4. What is left there at the end

The end-of-batch cleanup (`commands/tidy.py`) and `close` cannot reach another machine. In place of
the first CR's short line, they print one that is enough to act on:

`cleanup: CR-101 on Mac kept: <worktree> and <files folder>; remove them there: git -C <clone> worktree remove <worktree>, git -C <clone> branch -D <branch>, then delete <files folder>`

- When the last observation shows uncommitted or unpushed work, the line says so and gives no
  command: `… holds work not pushed (head abc1234, 3 files): look at it before removing anything`.
- It is printed to the session, never written in `STATUS.md`, the closed record or another
  published file, since it holds that machine's paths.
- chantier removes nothing there by itself.

### 5. Cards and documents

- `remote-driver` (the topic the first CR created): a silent Driver, a waiting one, the Board away,
  `--resend`, the cleanup line. `trouble-gate` on both hosts: `--stop` works elsewhere.
  `lost-silent` and `lease`: the lines of section 3. `cr-driver.md` does not grow.
- `AGENTS.md`, "no setup" bullet: the queue and the kept results in `chantier/elsewhere/`.
- `CONSTITUTION.md`: "Fifth exception" (a run sent again), "`lease`" (the renewal by a gate elsewhere),
  "`msg` and `inbox`" (the hand-back's line), "The end of a batch's last CR" (the kept line).
- `docs/gates.md` (gates per machine), `docs/server-api.md` if the op's arguments change,
  `scenario/README.md`.

## Out of scope

- Restarting, stopping or replacing a Driver by itself: the Foreman judges, as for any lost Driver.
- Waking a machine up, and removing anything on it.
- Knowing from the Board that a machine is off: only silence is seen. The host's own view is the
  Foreman's to read.
- Setting clocks, and keeping a push result to send again: running `push` again records it.
- The environments' tags and slots, and the cost: CRs of their own.

## Evidence

`tests/` hold the texts and refusals, in-process, with a fixed clock, in the file the first CR
created for Drivers elsewhere. The two paths run in the scenario.

- **C1**: with `long_gate.parallel` at 1 and at 2, gates elsewhere wait in arrival order. A gate on the
  main machine never waits for one elsewhere, nor the reverse. The main machine's queue tests pass
  unchanged.
- **C2**: `--stop` from the Driver records `stopped`. `--stop` and `--first` from the main machine
  name the other machine and stop nothing.
- **C3**: the lease stays live during a gate longer than 10 minutes and runs out when the command
  dies (the lease's test seams give the times).
- **C4**: a second `--resend` records nothing more; a taken-over lease refuses and keeps the result;
  nothing kept gives the plain line.
- **C5**: each row of section 3's table, and its opposite: a waiting Driver is never an item of
  `next`, and a silent one is never said to wait.
- **C6**: with the Driver's clock 7 minutes ahead, then behind, the lease lives and ends as with equal
  clocks, and both sides print the line. At 30 seconds apart nothing is printed.
- **C7**: a ready and a blocked hand-back from elsewhere wake the Foreman's watcher once. One from the
  main machine appends nothing new.
- **C8**: the cleanup line with everything pushed, then with unpushed work. No path of that machine is
  in `STATUS.md`, the closed record or `formerly.json`.
- **C9** (scenario, the second machine's unit): the Board is stopped during a gate and started again;
  `--resend` records the run and the CR goes on to its ready hand-back with no second gate.
- **C10** (scenario): two CRs on the second machine ask for the gate together; both are recorded, one
  after the other.
- **C11**: the cards read at the head under test say what the commands do, and the byte figures of the
  briefs are updated.
- **C12**: the PR's `check` and `eval-dry-run` jobs, `just scenario (ubuntu-latest)`, and the Windows
  run of `scenario` by the batch's shape. `just mod` is not owed.

A failure cannot be asked of a real machine at will, so no real run is owed here. The PR says that
these cases were proved with a second clone on one machine.

## Questions for the Chief of Staff

None.
