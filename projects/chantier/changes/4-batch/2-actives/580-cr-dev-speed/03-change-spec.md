# Study: where a CR's time goes from the go to ready, then levers

## Goal

The owner finds a CR's development too long. This is about the wall-clock time from the "go"
to a PR ready to merge, for example started at 10:00 and ready at 16:00 (cr-speed-Q1). The time
spent on the grill and the specification before the batch does not count. The owner's waits
are not counted as such either. This CR is a study, not a code change. It does three things:

1. It measures, precisely, how long each step of a CR takes.
2. It puts a figure on each lead the owner chose: lighter gates per CR, faster agents, and the
   split of the web UI and the board into a project of their own.
3. It proposes a program of CRs ranked by gain against cost. The owner validates the program.

No lever is built here (cr-speed-Q4). Every lever the program proposes must keep the
implementation exactly as precise as it is today. In the owner's words: "il ne faudrait pas
perdre en précision sur l'implémentation" (cr-speed-Q2).

## Decisions carried from the grill

- **D1, the pain (Q1).** The measured quantity is the wall-clock time from a CR's go to its PR
  ready to merge. The steps before the batch (grill, specification) are out. The wait for the
  owner's merge is measured as its own step but is not part of the go-to-ready time.
- **D2, the leads (Q2).** The study puts a figure on two leads:
  - **Lighter gates per CR.** Examples: no local Windows long gate at each CR, a `just check`
    aimed at what the CR touches, CI doing the rest.
  - **Faster agents.** Examples: a faster model for some roles, shorter briefs and cards to read.

  The owner did not choose fewer closing steps (B) or smaller CRs (C). The program proposes
  neither.
- **D3, precision (Q2).** No lever may cost precision in the implementation. The study ranks
  no lever that it cannot guard by the D6 measures.
- **D4, the split (Q3).** The split of the web UI and the board is one lead to measure, not a
  given. The study puts a figure on the web client's and the board's share of the gates' and
  CI's time for a CR. It proposes the split only if that share is large. Even then, it states
  the split's standing cost: the API between two repositories becomes a versioned contract to
  keep, with two versions, two releases and two CIs.
- **D5, the form (Q4).** The study comes first. It measures each step on batch-33 and on the
  archived batches, costs each lead, and proposes the ranked program. No lever is built before
  the owner validates the program.
- **D6, the proof (Q5).** The proof comes from the batch that follows the changes. Its median
  go-to-ready time must be at least 30 % below the median of batches 32 and 33. It must also show
  no rise in any of these three measures, which guard against a loss of precision:
  - inspection rounds per CR;
  - the Verifier's NOT VERIFIED verdicts;
  - red CI on the default branch after a merge.

  This study sets the baseline for all four figures.
- **D7, the baseline's precision (Q6).** The figures in `01-intent.md` are an order of
  magnitude on two CRs only (4 to 6 h). Here is how precise each one is:
  - **Precise:** PR open and merge times, CI durations (8 to 13 min), `just check`'s test time
    (2 to 2.6 min), and CR-523's local Windows long gate (16 min wall, 3,569 s summed over its
    units).
  - **Approximate:** every step before the PR.
  - **Unknown:** the go time, each step's start, and the Inspector's and Verifier's time.
  - **Not measured:** the web client's and the board's share of `just check`, CI and the long
    gate.

  The study's first task is therefore a precise measure of each step.
- **D8, batch-33's journal is kept for the study (Q7).** Before batch-33 closes, the Chief of
  Staff copies the timed fields of its `events.jsonl` into this CR's folder, without agent,
  session or transcript ids, since the planning surface is public. The Chief of Staff does it at
  the batch's close; a Griller touches no batch. Keeping every batch's journal from now on was
  not chosen here: it would be a separate CR.
- **D9, the two ends of the measured time (Q8).** The measured time starts at the CR's first
  `take` and ends at the later of its `ready` hand-back and green CI at its head. In a stack, a
  CR counts as ready at its own level, without waiting for the CRs below it: the study measures a
  CR's speed, not the stack's. Not chosen: the whole stack's readiness, or a start at the
  batch's opening.
- **D10, what the study delivers, and who files the program (Q9).** The study opens no PR and
  so owes no gates. It leaves its results and its ranked program in its own folder and is handed
  back from there. Once the owner validates the program, the Chief of Staff (or a Griller) files
  each kept entry in the inbox, and each entry gets its own grill. Not chosen: a report under the
  chantier repository's `docs/` shipped as a PR, or the study's Driver filing the entries.

## What the study does

### 1. The step timeline, per CR (the precise measure)

For each CR in scope, the study builds one row per step with its start, end and duration in
minutes. It keeps the gaps between two steps as rows of their own, labelled "wait", so that
idle time is not hidden inside a step. The steps are the ones Q4 names:

- investigation;
- each coder round;
- each inspector pass;
- the pre-push gates: `just check`, `just eval-dry-run`, `just mod` when owed, and the local
  long gate `just scenario` when owed;
- verification and the description pass;
- CI on the PR's head;
- the hand-back;
- the wait for the owner's merge.

The two ends of the measured time (D9):

- **Go:** the CR's first `take` event in the batch's `events.jsonl`, the moment the Foreman
  (or the Chief of Staff in direct mode) takes the CR. In a stack, a CR that waits for the CR
  below it to be taken still starts at its own `take`. The time between the batch's `open` and
  each `take` is reported separately and is not part of the measured time.
- **Ready to merge:** the later of two moments: the CR's `handback` event with result `ready`,
  and the end of CI green at the head that hand-back names. In a stack, a CR is ready at its own
  level, without waiting for the CRs below it. A hand-back marked `blocked` ends a step, not the
  CR. The time until the next take-back counts as a wait.

Sources, in order of precision (all read-only):

1. **The running batch's `events.jsonl`, batch-33.** It is the only full record of a CR's
   steps. It has these kinds, each with a timestamp `t`: `take`, `agent`, `phase` (with the
   phases `investigator`, `inspector` and so on), `round`, `gate` (result, command, and a run
   id that holds the start time), `handback`, `ask`, `msg`. The planning folder keeps this
   file only while the batch runs: `5-archives/batches/batch-<n>.json` does not keep it.
   The study reads the copy of its timed fields that the Chief of Staff saves in this CR's
   folder before batch-33 closes, without agent, session or transcript ids (D8). Batch-33's
   own CRs and their record are not touched.
2. **Each archived CR's `STATUS.json`, field `steps`.** It holds one dated entry per round and
   per Driver note, for example "r2 inspector approved at <sha>" or "before first push at
   <sha>: just check: pass". This is the precise source for batches 32 and earlier. It
   brackets the steps that the Driver notes.
3. **Each archived CR's `work/gates/*.log`.** The logs carry the gates' own durations, for
   example "2958 passed, 19 skipped in 119.44s" for `just check` and "(took 235 s)" for each
   `eval-dry-run` case. The run ids and the file names carry the head's sha.
4. **The forge, read with the user's own `gh`.** It gives each PR's opened and merged times,
   and the start, end and result of each CI job per head (`gh pr view --json`,
   `gh run list`, `gh run view --json jobs`).
5. **The `work/` files' write times.** They are used only where none of the sources above
   covers a step, and each such figure is marked "approximate".

Scope of the timeline:

- every CR of batch-32 and batch-33 that reached a PR (this is the D6 baseline);
- the archived CRs of earlier batches whose `STATUS.json` `steps` hold dated rounds and
  pre-push notes, as far back as those notes go. The study states the oldest batch it used and
  why it stopped there.

Each figure says which source it comes from: events, steps, gate log, forge, or file time.

### 2. The D6 baseline

From the timeline, the study gives:

- the median and the spread (min, max) of the go-to-ready time for batches 32 and 33,
  together and each one alone;
- the share of that time taken by each step and by the waits;
- the three precision guards, each per CR and in total: inspection rounds per CR (`rounds` in
  `5-archives/batches/batch-<n>.json` and the `round` events), the Verifier's NOT VERIFIED
  verdicts (the `verifier` and `verify.md` files of each CR's `work/`, and the `verdict`
  events), and red CI on `main` after each merge (`gh run list --branch main`).

### 3. Lead A: lighter gates per CR

The study puts a figure on each candidate below. For each one it gives the minutes saved per
CR (median), and the failures the dropped or narrowed gate caught that nothing later would
have caught. That second figure is the precision cost under D3.

- **The local Windows long gate** (`chantier gate <cr> scenario`, `just scenario`, owed by the
  rules in `AGENTS.md` and waived for CR-525). The study gives:
  - its wall time per run, and the budget each unit goes over (`UNITS` in
    `scenario/run_scenario.py`);
  - how often a run was red, and whether CI's ubuntu `scenario` job caught the same failure.
- **A `just check` aimed at what the CR touches.** The study gives:
  - the time of each part of `just check` (`lint`, `test`, `release-notes` in `justfile`;
    within `lint`: `ruff`, `mypy`, `uv lock --check`, `biome`);
  - each test file's time, from one `pytest --durations=0` run on `main`'s head, kept as a gate
    log in the CR's `work/gates/`;
  - for the archived CRs, whether a test selection based on the changed paths would have run
    the test that went red.
- **The pre-push gates against CI.** For each gate the Driver runs before the first push, the
  study measures the overlap with the CI jobs in `.github/workflows/ci.yml` (`check` on three
  OSes, `scenario`, `eval-dry-run`). It counts how often the local run was the first to catch a
  failure, and how much wall time it adds before the PR exists.

### 4. Lead D: faster agents

- **Time per role.** The study gives each role's wall time per CR from the `agent` and `phase`
  events, and each role's tokens and cost from `chantier cost` (the `commands/cost/` breakdown).
  It does this for the Investigator, Coder, Inspector, Verifier, CR Driver and Stack Driver.
- **Model per role.** The study names each role's current model on each host, from
  `config/chantier.defaults.yml`. It says which roles' time is dominated by model output and
  could move to a faster model. For each such move it states the precision guard that would
  catch a loss: inspection rounds, NOT VERIFIED verdicts, red CI after a merge.
- **Brief and card size.** The study gives the size in bytes of each role's start brief (the
  files `chantier brief` writes under `<git folder>/chantier/briefs/<project>/<batch>/`), and
  the time from an agent's start to its first action. From these it estimates the gain of a
  shorter brief per role.

### 5. Lead: the web UI and board split (D4)

- **The share of the gates.** The study gives the share of `just check`'s test time spent in the
  web client's, the board's, the server's, the hub's, the writer's and the `live` client's
  tests. These are the test files under `skills/chantier/scripts/cli/tests/` that exercise
  `clients/web/`, `clients/tui/`, `board/`, `hub/` and `writer/`. Today 66 of the 202 files
  there match `web|board|serve|hub|writer|tui|live` by name. The study counts by what each file
  imports, not by its name. It also gives the share of `biome` in `lint`, and the share of the
  scenario units that start the surface server.
- **How many CRs touch those areas.** The study gives the share of archived CRs whose merged
  diff touched those paths. A CR that touches neither would gain from the split. The same CR
  would also gain from lead A's targeted `just check`.
- **The comparison.** The study compares the split's gain with what lead A's targeted check gives
  on the same CRs. It states the split's standing cost as D4 lists it. It recommends the split
  only if its share is large and lead A does not already give the same gain.

### 6. Sinks outside the chosen leads

A step or wait that the timeline shows to be large is reported with its figure, even when no
chosen lead addresses it, for example a blocked hand-back's wait for an answer. Such a sink
goes into the program only as a question to the owner, never as a ranked CR. This follows D2:
B and C were not chosen.

### 7. The ranked program

The study ends with a list of proposed CRs. Each entry gives:

- a short name and a title of at most 72 characters;
- its lead;
- the expected gain, in minutes off the median go-to-ready time;
- its cost (size of the change, the rules it touches in `AGENTS.md` or the cards, and the
  standing cost);
- its precision guard (D3, D6).

The list is ordered by gain against cost. Together, the chosen entries must reach the D6 target
of at least 30 % off the median. When they cannot, the study says so and gives the figure they
reach. The owner validates the program. No entry is built, filed or grilled by this CR: once
the owner validates the program, the Chief of Staff (or a Griller) files each kept entry in the
inbox, where each gets its own grill (D10).

## Where the work goes

Everything goes in this CR's folder (`concepts.md`, "A CR's folder holds its work"). The study
opens no PR and owes no gates; it is handed back from this folder (D10).

- `experiments/01-measure.py`: the script that builds the timeline from the sources in section 1,
  read-only. It runs again on a later batch for the D6 proof. It is not a CLI command: `AGENTS.md`
  allows a new CLI tool only on a measured cost, and this study is what measures it.
- `experiments/01-timeline.md`: the step tables of section 1 and the baseline of section 2.
- `experiments/02-gates.md`: lead A and the split's share of the gates (sections 3 and 5).
- `experiments/03-agents.md`: lead D (section 4).
- `experiments/04-program.md`: the sinks of section 6 and the ranked program of section 7.
- the raw logs (`pytest --durations`, CI job timings) in `work/gates/` or `*.log`.

The planning surface repository is public. Nothing written here may hold a session id, a
transcript id, an agent id (the `agent` events hold them), a user name, a home folder path, or
the content of a prompt. Rows name CRs, PR numbers, roles, times and shas only.
`01-measure.py` drops those fields when it reads the events.

## Out of scope

- Building any lever: the gates, the models, the cards, or the split (D5).
- Fewer closing steps, and smaller CRs (D2, not chosen).
- The grill and specification time before the batch (D1).
- Any change to batch-33's CRs or to their record. The copy of batch-33's timed events (D8)
  is the Chief of Staff's, at the batch's close.
- Keeping every batch's journal after its close (D8: a separate CR).
- Any change to the chantier repository's code, cards, CI, `docs/` or `AGENTS.md`, and any PR
  (D10).
- Filing the program's entries by the study's Driver (D10).

## Evidence

- `experiments/01-timeline.md` gives, for every CR of batches 32 and 33 that reached a PR:
  - one row per step and per wait, with a source column;
  - the median go-to-ready time for each batch and for both together;
  - the three precision guards.

  A reader can re-run the timeline with `experiments/01-measure.py` (its README lines say the
  command and what it reads) and get the same figures.
- Each lead (A, D, split) has a figure in minutes per CR and a stated precision cost, each one
  traced to a log in `work/gates/`, to a forge read, or to an event.
- The split's share of `just check`'s test time comes from a `pytest --durations=0` log run at a
  named `main` sha, kept in `work/gates/`.
- `experiments/04-program.md` ranks the proposed CRs as in section 7 and states whether they
  reach the 30 % target.
- A search of the CR's folder, the copy of batch-33's events included, for session-id,
  transcript-id and agent-id patterns, and for the home folder path, finds nothing.
