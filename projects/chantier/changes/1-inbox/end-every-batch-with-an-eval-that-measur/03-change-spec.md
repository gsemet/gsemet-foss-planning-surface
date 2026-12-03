# End every batch with an eval that measures cost

Short name: `cost-eval`. First CR of the 2026-12-03 stack batch.

## Goal

The owner wants cost followed closely from now on: every chantier batch ends with an eval that
concentrates on what agents cost at their start, how much card, brief and help text they read, and
how efficiently the batch ran overall, and the batch of 2026-12-03 itself ends with an eval that
compares before and after its cost changes. Today a run's report holds only `cost` and the
steering share; every figure of the cost study (`intake/cost-study-2026-12-03.md`) was computed by
hand with throw-away scripts. This CR makes the eval kit print those figures, the same way for every
run, beside a named baseline run, and makes the closing cost eval a rule of this repository.

## What changes

### 1. The cost scorecard: `evals/kit/cost_scorecard.py` (new)

A read-only script of the eval kit that computes, from one sandbox run's transcripts, the run's cost
scorecard (cost-eval-Q1). It runs in the root project's environment, like `audit.py` and
`quiz.py` (`uv run --no-sync --project <this checkout> python evals/kit/cost_scorecard.py …`), and a
`just cost-scorecard *args` recipe runs it, next to `behaviour` in the `justfile`.

- **Input.** A sandbox workspace (the folder `setup.py` made, with its `<workspace>.run.json`) whose
  batch is still in `.agents/changes/4-batch/`, as the audit needs. It finds the agents with the
  audit's own loaders (`audit.load_agents` on `claude`, `audit.load_t3_agents` on `t3code`, the
  batch's recorded host), so the scorecard and the audit see the same agent tree, the same roles
  (`Agent.role`) and the same CRs (`Agent.what`). It prices each call with the CLI's own table and
  reader (`chantier.costs.transcripts`), never a copy of the prices.
- **Figures**, each for the whole run and per role, and the dollars and calls also per CR (agents
  whose `what` is a CR id; the Foreman, the stack driver, the retro critic and any agent with no CR
  are one `batch` row):
  1. tokens at each role's first call (input + cache write + cache read of the agent's first priced
     call): the lowest, the median and the highest over the role's agents;
  2. effort per agent: the count of agents of each role by the `effort` value its assistant records
     carry, `unknown` for records with none;
  3. characters read of cards, of briefs and of help text, each apart, classified as
     `behaviour.py` classifies them (its `card_names`, the `brief` and `help:<topic>` keys);
  4. help requests: `help <topic>` calls (by topic) and `--help`/`-h` calls;
  5. chantier commands, and all shell calls;
  6. CLI usage errors and chantier refusals, classified as `behaviour.py` does;
  7. model calls and dollars, by role and by CR, and the run's totals (calls, dollars, output
     tokens, cache-read tokens);
  8. workers started as threads: on `t3code`, the agents of a worker role (coder, inspector,
     verifier, investigator, debugger, conflict resolver, retro critic) that are a task of T3 Code's
     store rather than a native subagent transcript under their parent; on `claude`, `0` by
     construction (every worker is a subagent).
- **A figure that cannot be computed reads `unknown`, never estimated and never `0`** (cost-eval-Q2):
  a transcript not found, a model with no price, a store that cannot be read. The line says why, in
  its own words.
- **Output.** A Markdown block headed `## Cost scorecard` on stdout, and, with `--save`, the figures
  as JSON in `evals/results/cost-<campaign>-<date>-run<n>.json` (the name taken from the
  `.run.json`), with the run's campaign, run number, date, host, chantier version and commit, and
  the batch's mode. Counts and figures only: no prompt, no transcript text, no path. The same
  privacy guard as `behaviour.py` refuses (exit 2, nothing written) a result that holds the home
  folder's path or the login name (cost-eval-Q2: no home path or user name in anything committed).
- **Comparison.** `--against <cost-….json> …` adds, for each baseline file, a column with its
  figure and the difference, `unknown` when either side is unknown. The header names each baseline
  by campaign, run, host and commit, and a baseline of another host than the run's is marked
  `other host: a point, not a line-by-line comparison`, as the evals README says of reports.

### 2. The targets: `evals/kit/cost-targets.json` (new)

The scorecard also checks the targets that the other CRs of this batch name in their `Done when`
(cost-eval-Q5). One JSON entry per target: an id, the CR's short name, the figure it reads (one of
the figures above, with its role where it has one), the comparison and the value, or the baseline
it compares with. The file this CR ships holds:

| Id | CR | Target |
| --- | --- | --- |
| `help-requests` | `help-cut` | help requests (topics and `--help`) under 60 for the run |
| `usage-errors` | `help-cut` | CLI usage errors under 10 for the run |
| `instruction-chars` | `help-cut` | help and card characters read below run 7's |
| `first-call-tokens` | `help-cut` | no role's highest first-call tokens above the baseline's for that role |
| `driver-commands` | `bookkeeping` | chantier commands per CR Driver under 25 (the highest Driver) |
| `driver-calls` | `bookkeeping` | model calls per CR Driver about 40 (see the questions) |
| `worker-threads` | `native-workers` | workers started as threads: 0 |
| `driver-effort` | `effort` | every CR Driver's records carry effort `medium` |
| `driver-first-call` | `light-start` | a CR Driver's first call under 25,000 tokens |

`audit-function` and `scratch-script` name no figure and get no entry. The scorecard prints one line
per target, `met`, `missed` or `unknown` (a figure unknown, or a baseline not given), with the
figure and the target. **A missed target is reported and does not fail the run**: the script exits
0 whatever the targets say; it exits 2 only on a usage error, a workspace it cannot read, or the
privacy guard. A later CR that names a new cost target adds its entry to this file.

### 3. The audit prints it

`evals/kit/audit.py`, in `main()`, on a sandbox run (`--sandbox`) of a host with transcripts,
prints the `## Cost scorecard` block after the cost lines that `real_cost` prints, with the targets,
by calling the scorecard's function in process (no second loader). It takes the baselines from a new
`--against <file> …` option passed through. The scorecard adds no PASS/FAIL check and changes no
exit code of the audit.

### 4. The baselines, committed

`evals/results/cost-real-foreman-2026-12-03-run8.json`, made with `--save` from run 8's workspace
(head 58942c0, `t3code`, stack): the baseline (cost-eval-Q2). Run 7's
(`cost-real-foreman-2026-12-03-run7.json`, `t3code`) and run 4's
(`cost-real-foreman-2026-11-22-run4.json`, `claude`) are committed the same way as further points,
each figure their transcripts can give and `unknown` for the rest. No figure is copied by hand
from the study; the PR quotes where the script's counts differ from the study's and why.

### 5. The rule: every chantier batch ends with the cost eval

`AGENTS.md` of this repository (not the plugin's cards, so no other project gets it, cost-eval-Q3)
gains one bullet: each chantier batch ends, before its release, with the cost eval: a
`real-foreman` run in `stack` mode, on the host the batch ran on, on the frozen 5 CRs of
`evals/kit/sandbox-crs/` (cost-eval-Q4: no new campaign, so runs stay comparable); the Chief of
Staff names it in the batch's plan and starts it on the owner's go; the run's report holds the cost
scorecard against the baseline the plan names (for the batch of 2026-12-03, run 8) and the targets
of the batch's CRs.

`evals/README.md`:

- in "The report", a `## Cost scorecard` section after `## Numbers`: the audit's block pasted, the
  baseline named, the targets' lines, a missed target listed under `## Findings`;
- in "The kit", rows for `kit/cost_scorecard.py` and `kit/cost-targets.json`;
- in "Campaigns", one sentence after the table: the closing cost eval of every batch, as
  `AGENTS.md` says, and where its JSON files go.

`evals/real-foreman/RUNBOOK.md`: the `final` step names `--against
evals/results/cost-real-foreman-2026-12-03-run8.json` (or the baseline of the batch's plan) on the
audit's line, and `--save` once the run counts.

### 6. The dry run

`evals/kit/dry_run.py` gains a `cost-scorecard` case (the README: a new campaign behaviour gets its
case in the same PR): on the staged run of the existing `clean` and `t3code-clean` cases, it checks
the block's figures against the staged transcripts (calls, chantier commands, help requests, a
worker started as a thread on `t3code` and none on `claude`, an effort read and one `unknown`), a
`--against` column with one `unknown` difference, one target `met` and one `missed` with exit 0,
and the privacy guard refusing a result that holds the home path. No model, no network.

## Decisions of `02-answers.md`

- cost-eval-Q1: the kit prints the scorecard from a run's transcripts; the report holds it beside
  the baseline's figures (sections 1, 3, 5).
- cost-eval-Q2: baseline run 8 at 58942c0; runs 4 and 7 as further points where their transcripts
  give the figure; `unknown`, never estimated; no home path or user name committed (sections 1, 4).
- cost-eval-Q3: a rule of this repository, in `AGENTS.md`; each batch ends with the eval before its
  release; the Chief of Staff plans it; it starts on the owner's go (section 5).
- cost-eval-Q4: `real-foreman`, stack, on the batch's host, the frozen 5 CRs; no new campaign
  (section 5).
- cost-eval-Q5: the targets of the batch's other CRs are checked; a missed one is reported and
  does not fail the run (section 2).
- cost-eval-Q6: this CR is first in the stack, so the measure exists before the changes it measures.

## Out of scope

- Any change that lowers cost (the other seven CRs of the batch).
- A Claude Desktop run, or any run of a host other than the batch's (the owner: « Pas de run
  desktop »).
- The CLI's `cost` command, its prices and `close`'s pricing: the scorecard only reads them.
- The behaviour measure's own figures and files (`just behaviour`): the scorecard reuses its
  classifiers and changes nothing it prints.
- Running the closing eval of this batch: that is the batch's last step, on the owner's go, not this
  CR's work.
- The rule for other projects that use the plugin.

## Evidence

- `just eval-dry-run` at the pushed head, the `cost-scorecard` case included, quoted in the PR body
  (the kit's rule).
- `just check` at the pushed head.
- The three baseline JSON files, made by the script at the pushed head from the kept workspaces of
  runs 4, 7 and 8, and the scorecard of run 8 printed against run 7's, pasted in the PR body; for
  run 8, the script's model calls, chantier commands, help requests, usage errors and workers
  started as threads set beside the study's (1,064; 859; 297; 68; 4), any difference named with its
  cause.
- A grep of the three committed JSON files for the home folder's path and the login name finds
  nothing.
- An independent review of the whole campaign path before the merge (the kit's rule).

## Questions for the Chief of Staff

1. `bookkeeping`'s target says model calls per Driver "about 40". The scorecard needs a threshold
   to say met or missed: is it 40 at most, 45 at most, or shown with no verdict?
2. After this batch, which run is the baseline of a later batch's closing eval: always run 8, or
   the previous batch's closing eval (the rule as written lets the batch plan name it)?
3. `instruction-chars` compares with run 7, whose CLI build was stale (it measures "new cards, old
   CLI"). Keep run 7 as the request says, or compare with run 8?
