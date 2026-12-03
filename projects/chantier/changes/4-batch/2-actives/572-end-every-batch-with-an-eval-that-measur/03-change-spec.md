# End every batch with an eval that measures cost

Short name: `cost-eval`. First CR of the 2026-12-03 stack of batch-33 (cost-eval-Q6).

## Goal

The owner wants cost followed closely from now on: every chantier batch ends with an eval that
concentrates on what agents cost at their start, how much card, brief and help text they read, and
how efficiently the batch ran overall, and the batch of 2026-12-03 itself ends with an eval that
compares before and after its cost changes. The owner's direction: lower cost without losing
precision; a longer run is acceptable when it costs less. So the same page shows the cost and the
quality verdicts and the wall-clock time, and a saving that lost precision is seen (cost-eval-Q7).

Today a run's report holds only `cost` and the steering share; every figure of the cost study
(`intake/cost-study-2026-12-03.md`) was computed by hand with throw-away scripts. This CR makes the
eval kit print those figures, the same way for every run, beside named baseline runs, and makes the
closing cost eval a rule of this repository.

## What changes

### 1. The cost scorecard: `evals/kit/cost_scorecard.py` (new)

A read-only script of the eval kit that computes, from one sandbox run's transcripts and record, the
run's cost scorecard (cost-eval-Q1). It runs in the root project's environment, like `audit.py` and
`quiz.py` (`uv run --no-sync --project <this checkout> python evals/kit/cost_scorecard.py …`), and a
`just cost-scorecard *args` recipe runs it, next to `behaviour` in the `justfile`. Its block is
headed `## Cost scorecard`, a name apart from the audit's existing `## Scorecard` (the rails).

- **Input.** A sandbox workspace (the folder `setup.py` made, with its `<workspace>.run.json`) whose
  batch is still in `.agents/changes/4-batch/`, as the audit needs. It finds the agents with the
  audit's own loaders (`audit.load_agents` on `claude`, `audit.load_t3_agents` on `t3code`, the
  batch's recorded host), so the scorecard and the audit see the same agent tree, the same roles
  (`Agent.role`) and the same CRs (`Agent.what`). It prices each call with the CLI's own table and
  reader (`chantier.costs.transcripts`, `chantier.costs.t3code`), never a copy of the prices.
- **Figures**, each for the whole run and per role, and the dollars and calls also per CR (agents
  whose `what` is a CR id; the Foreman, the stack driver, the retro critic and any agent with no CR
  are one `batch` row):
  1. tokens at each role's first call (input + cache write + cache read of the agent's first priced
     call): the lowest, the median and the highest over the role's agents;
  2. effort per agent: the count of agents of each role by the `effort` value read at the top level
     of its assistant records (where the cost study found it on T3 Code); `unknown` for an agent
     whose records carry none (the Claude transcript form has none today);
  3. characters read of cards, of briefs and of help text, each apart, classified as
     `behaviour.py` classifies them (its `card_names`, the `brief` and `help:<topic>` keys);
  4. help requests: `help <topic>` calls (by topic; a call naming several topics is one request and
     counts each topic) and `--help`/`-h` calls;
  5. chantier commands, and all shell calls;
  6. CLI usage errors and chantier refusals, classified as `behaviour.py` does;
  7. model calls and dollars, by role and by CR, and the run's totals (calls, dollars, output
     tokens, cache-read tokens);
  8. workers started as threads: on `t3code`, the agents of a worker role (coder, inspector,
     verifier, investigator, debugger, conflict resolver, retro critic) that are a task of T3 Code's
     store rather than a native subagent transcript under their parent; on `claude`, `0` by
     construction (every worker is a subagent);
  9. quality verdicts (cost-eval-Q7): the audit's result (checks passed over checks seen, and its
     exit), the judge's result per CR (`judge.py`'s pass, fail or not run), the inspection rounds
     per CR (the CR's `round` events) and the inspector and verifier passes per CR (its agents of
     those roles), and the `NOT VERIFIED` verdicts of the batch (its `verdict` events with that
     result);
  10. wall-clock time: from the batch's first event to its last in `events.jsonl`, in minutes.
- **Per Driver** (each CR Driver, the stack driver, a release or QA driver), one line: its role,
  its CR, its transcript id (the session or task id, never a path), the record that holds its
  effort (`assistant record, top level`, or `none`), its first-call tokens, its model calls, its
  chantier commands, and its `note`, `phase` and `lease` calls, each counted apart.
- **The audit's result and the judge's** are known only when the audit runs the scorecard (section
  3); the script run alone prints them `unknown (run by the audit)`. Every other figure, the rounds,
  passes and `NOT VERIFIED` verdicts included, is computed alone.
- **A figure that cannot be computed reads `unknown`, never estimated and never `0`** (cost-eval-Q2):
  a transcript not found, a model with no price, a store that cannot be read. The line says why, in
  its own words.
- **Output.** The Markdown block on stdout, and, with `--save`, the figures as JSON in
  `evals/results/cost-<campaign>-<date>-run<n>.json` (the name taken from the `.run.json`), with
  the run's campaign, run number, date, host, chantier version and commit, the batch's mode, the
  audit's result (or `unknown`), and an optional `--note "<one line>"` kept as the file's `note`
  (for instance a stale CLI build, or a run that does not count). A baseline may come from a run that
  does not count: its audit result is in the file and its header says so. Counts and figures only:
  no prompt, no transcript text, no path. The privacy guard of `behaviour.py` (its `leak_checker`)
  refuses a result that holds the home folder's path or the login name: exit 1, nothing written
  (cost-eval-Q2: no home path or user name in anything committed).
- **Comparison.** `--against <cost-….json> …` adds, for each baseline file, a column with its
  figure and the difference, `unknown` when either side is unknown. The header names each baseline
  by campaign, run, host, commit, audit result and note, and a baseline of another host than the
  run's is marked `other host: a point, not a line-by-line comparison`, as the evals README says of
  reports.
- **Exit codes.** 0 whatever the targets say; 1 when the privacy guard refuses; 2 on a usage error
  or a workspace it cannot read.

### 2. The targets: `evals/kit/cost-targets.json` (new)

The scorecard also checks the targets that the other CRs of this batch name in their `Done when`
(cost-eval-Q5). One JSON entry per target: an id, the CR's short name, the figure it reads (one of
the figures above, with its role where it has one), the comparison and the value, or the baseline
it compares with, and, where the CR allows it, an `or` text naming another way to meet it. The file
this CR ships holds:

| Id | CR | Target |
| --- | --- | --- |
| `help-requests` | `help-cut` | help requests (topics and `--help`) under 60 for the run |
| `usage-errors` | `help-cut` | CLI usage errors under 10 for the run |
| `instruction-chars` | `help-cut` | help and card characters read below run 7's (cost-eval-Q10) |
| `first-call-tokens` | `help-cut` | no role's highest first-call tokens above run 8's for that role |
| `audit-judge` | `help-cut` | audit checks failed and judge fails no more than run 8's |
| `driver-commands` | `bookkeeping` | chantier commands per CR Driver under 25 (the highest Driver) |
| `driver-calls` | `bookkeeping` | model calls per CR Driver at most 45 (the highest Driver; cost-eval-Q8) |
| `worker-threads` | `native-workers` | workers started as threads: 0 |
| `driver-effort` | `effort` | every CR Driver's records carry effort `medium` |
| `driver-first-call` | `light-start` | a CR Driver's first call under 25,000 tokens, `or`: the limit written down with its proof in `light-start`'s folder |

`audit-function` and `scratch-script` name no figure and get no entry. The scorecard prints one line
per target, `met`, `missed` or `unknown` (a figure unknown, or a baseline not given), with the
figure and the target; a missed target that has an `or` adds `or: <its text>` on the same line, and
the report's `## Findings` says whether that other way holds. `instruction-chars` names run 7's
stale CLI build beside the figure (from the baseline file's `note`, cost-eval-Q10). **A missed
target is reported and does not fail the run.** A later CR that names a new cost target adds its
entry to this file.

### 3. The audit prints it

`evals/kit/audit.py`, in `main()`, on a sandbox run (`--sandbox`) of a host with transcripts,
prints the `## Cost scorecard` block after the cost lines that `real_cost` prints, with the targets,
by calling the scorecard's function in process (no second loader) and passing it the audit's own
result (checks passed and seen, its exit) and the judge's results. It gains `--against <file> …`,
`--save-cost` and `--note "<one line>"`, passed through. The scorecard adds no PASS/FAIL check and
changes no exit code of the audit. A closing eval's `--save-cost` is due whatever its verdict: the
file records it.

### 4. The baselines, committed

`evals/results/cost-real-foreman-2026-12-03-run8.json`, made by the audit with `--save-cost` from
run 8's kept workspace (head 58942c0, `t3code`, stack): the fixed reference (cost-eval-Q2, Q9), its
note saying the run does not count, its audit result in the file. Run 7's
(`cost-real-foreman-2026-12-03-run7.json`, `t3code`, note: CLI build stale) and run 4's
(`cost-real-foreman-2026-11-22-run4.json`, `claude`) are committed the same way as further points,
each figure their transcripts can give and `unknown` for the rest. No figure is copied by hand
from the study; the PR quotes where the script's counts differ from the study's and why.

### 5. The rule: every chantier batch ends with the cost eval

`AGENTS.md` of this repository (not the plugin's cards, so no other project gets it, cost-eval-Q3)
gains one bullet: each chantier batch ends, before its release, with the cost eval: a
`real-foreman` run in `stack` mode, on the host the batch ran on, on the frozen 5 CRs of
`evals/kit/sandbox-crs/` (cost-eval-Q4: no new campaign, so runs stay comparable); the Chief of
Staff names it in the batch's plan and starts it on the owner's go; the run's report holds the cost
scorecard against run 8 (the fixed reference) and, once there is one, against the previous batch's
closing eval (cost-eval-Q9), with the targets of the batch's CRs; its JSON is saved whatever its
verdict.

`evals/README.md`:

- in "The report", a `## Cost scorecard` section after `## Numbers`: the audit's block pasted, the
  baselines named, the targets' lines, a missed target listed under `## Findings`;
- in "The kit", rows for `kit/cost_scorecard.py` and `kit/cost-targets.json`;
- in "Campaigns", one sentence after the table: the closing cost eval of every batch, as
  `AGENTS.md` says, and where its JSON files go.

`evals/real-foreman/RUNBOOK.md`: the `final` step names, on the audit's line, `--against
evals/results/cost-real-foreman-2026-12-03-run8.json` and the previous batch's closing file when
there is one, and `--save-cost` whatever the run's verdict.

### 6. The dry run

`evals/kit/dry_run.py` gains a `cost-scorecard` case (the README: a new campaign behaviour gets its
case in the same PR): on the staged run of the existing `clean` and `t3code-clean` cases, it checks
the block's figures against the staged transcripts (calls, chantier commands, help requests with a
multi-topic call, a worker started as a thread on `t3code` and none on `claude`, the `note`,
`phase` and `lease` counts of a Driver, its transcript id and no path), the effort read at the top
level of a T3 Code assistant record and `unknown` for a Claude record without it, a `--against`
column with one `unknown` difference, one target `met`, one `missed` and one `missed` with its
`or` text, exit 0, and the privacy guard refusing a result that holds the home path with exit 1
and nothing written. No model, no network.

## Decisions of `02-answers.md`

- cost-eval-Q1: the kit prints the scorecard from a run's transcripts; the report holds it beside
  the baselines' figures (sections 1, 3, 5).
- cost-eval-Q2: baseline run 8 at 58942c0; runs 4 and 7 as further points where their transcripts
  give the figure; `unknown`, never estimated; no home path or user name committed (sections 1, 4).
- cost-eval-Q3: a rule of this repository, in `AGENTS.md`; each batch ends with the eval before its
  release; the Chief of Staff plans it; it starts on the owner's go (section 5).
- cost-eval-Q4: `real-foreman`, stack, on the batch's host, the frozen 5 CRs; no new campaign
  (section 5).
- cost-eval-Q5: the targets of the batch's other CRs are checked; a missed one is reported and
  does not fail the run (section 2).
- cost-eval-Q6: this CR is first in the stack, so the measure exists before the changes it measures.
- cost-eval-Q7: quality verdicts and wall-clock time beside the cost (section 1, figures 9 and 10;
  the `audit-judge` target).
- cost-eval-Q8: `driver-calls` is at most 45 (section 2).
- cost-eval-Q9: every closing eval against run 8 and, once there is one, the previous batch's
  closing eval (sections 4, 5).
- cost-eval-Q10: `instruction-chars` against run 7, its stale CLI build said beside it (sections 2,
  4).
- Spec-critic fixes of `02-answers.md`, all applied: quality verdicts and wall-clock time, the
  `audit-judge` target; Q8 to Q10 applied and the questions removed; the privacy guard exits 1, exit
  2 kept for usage errors and an unreadable workspace; `note`, `phase` and `lease` counted per
  Driver; each Driver's transcript id and effort record; the `light-start` target's `or`; a
  baseline from a run that does not count, its audit result in the file, the save due whatever the
  verdict; the effort field named at the top level of the assistant record, the dry run staging
  both forms.
- Destination: running batch batch-33, as a stack that ends with the cost eval.

## Out of scope

- Any change that lowers cost (the other seven CRs of the batch).
- A Claude Desktop run, or any run of a host other than the batch's (the owner: « Pas de run
  desktop »).
- The CLI's `cost` command, its prices and `close`'s pricing: the scorecard only reads them.
- The behaviour measure's own figures and files (`just behaviour`): the scorecard reuses its
  classifiers and privacy guard and changes nothing it prints.
- The audit's checks and rails: no check added, none changed.
- Running the closing eval of this batch: that is the batch's last step, on the owner's go, not this
  CR's work.
- The rule for other projects that use the plugin.

## Evidence

- `just eval-dry-run` at the pushed head, the `cost-scorecard` case included, quoted in the PR body
  (the kit's rule).
- `just check` at the pushed head.
- The three baseline JSON files, made by the audit with `--save-cost` at the pushed head from the
  kept workspaces of runs 4, 7 and 8, and the scorecard of run 8 printed against run 7's, pasted in
  the PR body; for run 8, the script's model calls, chantier commands, help requests, usage errors
  and workers started as threads set beside the study's (1,064; 859; 297; 68; 4), any difference
  named with its cause.
- A grep of the three committed JSON files for the home folder's path and the login name finds
  nothing.
- An independent review of the whole campaign path before the merge (the kit's rule).
