# Redo the performance campaign of 2026-12-11 before release 1.18.0

kind: study
pr: yes

## Goal

The owner, 2026-12-18: "avant la release j'aimerais que tu refasses la même étude de perf que
docs/performance/2026-12-11-performance-analysis.md. Insère ça juste avant la release, il n'y a plus
rien d'autre qui tourne sur mon PC."

The question is the one of the 2026-12-11 study (CR 592), asked again on the code that release
1.18.0 will ship: where Studio is slow or heavy on very complex documents, by how much, and, for
each figure of the 2026-12-11 report, whether it got better, worse or stayed. The 2026-12-11 study
measured commit `c0d08b2fbf665b5f54eb7c2d3c3d2ddf57bacdfa` (extension 1.16.0); since then the
performance fixes of batches 14 and 15 landed (CR-601, 613, 614, 617, 619, 632, 633 among them) and
batch-15's other changes (okf-schema requirements site, edits, comment threads, GFM, Copilot canvas).

This CR is a study, run by the study Driver. It measures, writes a report, and delivers that report
by a docs-only pull request. It fixes nothing.

## Decisions (from `02-answers.md` and the intake)

1. Place (owner): just before the release CR-640 in the stack of batch-15, between CR-645 and
   CR-640.
2. Machine (owner): nothing else runs on the owner's PC. The batch pauses its other work during the
   campaign (CoS): the Foreman holds the slots, so no other CR's Driver, worker, build or CI-local
   run uses the machine while the campaign runs.
3. Delivery (CoS): one docs-only pull request that adds the new report, in the stack before CR-640.
   No source change.
4. Method and thresholds (CoS): unchanged from the 2026-12-11 study, so the figures compare.
5. Regressions (CoS): a regression is reported, not fixed here. A figure over a CI maximum is said
   in the report, and the CoS decides with the owner.
6. Figures (intake): measured, never estimated; a figure that cannot be measured is said so.
7. Commit measured (intake): the head of the stack just below this CR, today `main` with CR-642
   merged plus CR-645's branch.
8. Report file (intake): `docs/performance/2026-12-19-performance-analysis.md`, dated with the day
   of the run.

## What the study does

### Where it runs, and the commit

- The study Driver's worktree at the head of the branch directly below this CR in the stack (today
  CR-645's branch on `main` that contains CR-642), after `just dev`
  (`.agents/guidelines/local-worktree.guidelines.md`). That head's full SHA is written at the top of
  the report, and every figure comes from it (decision 7). If the stack moves during the campaign,
  the worktree does not; the report's pull request is then rebased on the new branch below, and the
  measured SHA stays the one written.
- The worktree is not changed for the measure: `just perf-campaign` and `just perf-kpi` run as they
  are at that commit. No scenario, argument or measure is added to the code (decisions 3, 4).

### Exclusive machine (decision 2)

- The campaign starts only once the Foreman confirms that no other CR of batch-15 is working and
  holds the slots until the report's figures are taken. The screen stays unlocked
  (`_require-unlocked-screen` of both recipes refuses otherwise).
- Before each launch the runner waits, 30 minutes at most, until the load is under 20 % (the default
  `--max-wait-minutes 30` of `test/integration/perfCampaign.ts`). The report lists the load before
  each launch, in launch order, as the 2026-12-11 report does, and names a launch that ended under
  high load. A launch discarded for load is said with its load.

### The campaign (decision 4)

Same machine as 2026-12-11 (AMD Ryzen 7 7800X3D, 31 GB, Windows 11 Home build 26200), real VS Code
windows, real mouse and keyboard through CDP, PlantUML built-in engine
(`markdownOkfSchemaStudio.plantuml.useJar` off; the JAR engine and Java not measured).

1. `just perf-kpi` once in the worktree: the two CI KPIs (`comment selection`, `comment creation`)
   on this machine, compared with their CI maximums in `test/shared/perfKpi.ts`, not re-judged, and
   with the 2026-12-11 figures (9.8 ms and 482 ms). The load during the run is written, as in the
   first study.
2. `just perf-campaign` with no argument (see "Performance campaign" in CONTRIBUTING.md): three
   launches of each mixed document (500 kB, 2 MB) with every journey, the 2 MB one-factor variants
   (`diagrams`, `nesting`, `comments`) for the journeys over their threshold on a mixed document,
   then the 10-minute work session on the 500 kB document and 2 minutes of rest. The `references`
   document is not run (it is not part of the default, nor of the first study). Medians and
   nearest-rank p95 of the 3 launches pooled, by `test/integration/perfCampaignReport.ts`. The
   generated documents are `test/probe/perfComplexDocument.ts`'s, whose bytes the unit test pins:
   the report gives their SHA-256 prefixes, which match those of 2026-12-11.
3. The thresholds are those of `test/integration/perfCampaignReport.ts` (opening 2 s to the first
   readable content; gestures 100 ms; comment Save and block commit 500 ms; the CI KPIs their own
   maximum), the same as on 2026-12-11.

The campaign tool now also gives rows the 2026-12-11 report has no figure for: `edit-mode leave
(last toggle, after three commits)`, the four `thread` rows (Reply, Resolve, Reopen, Delete), the
full page reloads per journey and the patch receipts of `type` and `live`. They are reported with
their figures, marked "no 2026-12-11 figure", and are not compared.

### The comparison

For each figure the 2026-12-11 report gives (Documents, Measures, one-factor variants, CI KPIs,
memory after opening, child processes, CPU while typing, the work session's table, CPU at rest):

- the 2026-12-11 figure and the new one side by side (median / p95 and samples for the timings),
  the difference, and a word: better, worse or same;
- over or under its threshold, then and now;
- a figure the campaign cannot measure at this commit is written "not measured" with why
  (decision 6).

The 2026-12-11 findings 1 to 8 get a line each: still true, partly or no longer, with the figure
that says it. Finding 8 (edit-mode toggle of 14 to 32 s) is read from the new `edit-mode toggle` and
`edit-mode leave` rows; CR 636 (`fix-edit-mode-toggle-14-to-32-s`) is measured only if it is merged
below this CR at the measured commit, and the report says whether it is.

CPU profiles: none by default (see the questions). The "Where the time goes" and "Backlog re-check"
sections of the 2026-12-11 report are not redone.

### Regressions (decision 5)

A figure worse than on 2026-12-11, and above all one over a CI maximum (the two KPIs of
`just perf-kpi`) or newly over a study threshold, is stated in the report's conclusion, with its
figures. The study changes no code for it; the study Driver reports it to the CoS in its hand-back.

### The report

`04-study-report.md` in this CR's folder, and its copy delivered by the pull request as
`docs/performance/2026-12-19-performance-analysis.md` (the date of the run; if the run is on
another day, that day's date). It follows the 2026-12-11 report's shape: title, measured commit,
machine, VS Code and Node.js versions, extension version, PlantUML engine, load; Question;
Conclusion (what got better, worse, stayed, and any regression); Method (with "Load and duration"
and the CI KPIs); Documents; Measures and variants with the comparison; Resources and the work
session; Findings of 2026-12-11 re-checked; Limits. It links the 2026-12-11 report.

It holds no user name, host name or home path: paths are relative to the repository.

## Delivered by the PR

- `docs/performance/2026-12-19-performance-analysis.md`: the report of this campaign, with the
  comparison to `docs/performance/2026-12-11-performance-analysis.md`.

Nothing else: no change under `src/`, `test/`, `requirements/`, `scripts/`, the `justfile`,
`package.json`, CONTRIBUTING.md or the CHANGELOG by hand. The commit is a `docs:` commit
(`.agents/guidelines/git-commit-message.guidelines.md`). The pull request sits in the stack between
CR-645 and CR-640 (`.agents/guidelines/stacked-prs.guidelines.md`), rebased only.

## Out of scope

- Any performance fix, a fix of a regression found, or a change to the campaign tools (decisions 3,
  5).
- The release notes and the CHANGELOG of 1.18.0: CR-640 writes them. This report is what lets them
  name a speed or memory figure of batch-15 (the owner's rule: a perf gain is a highlight with
  figures); this CR does not edit CR-640's specification or files.
- The `references` document, the PlantUML JAR engine, Linux or macOS measures beyond the CI KPIs.
- New sizes, new variants, a longer session, a new threshold or CI job.
- Filing new CRs: the report proposes, the CoS files.

## Evidence

The study reviewer checks, in `04-study-report.md` and in the pull request:

- the measured commit is one full SHA, the head of the branch below this CR when the worktree was
  made, contains CR-642 and CR-645, and is the same for every figure;
- the report names the machine, VS Code, Node.js, extension version and PlantUML engine, and the
  machine is the 2026-12-11 one;
- the load before each launch is listed in launch order, each under 20 % or said otherwise, with
  the campaign's start, end and duration;
- the Foreman's confirmation that no other CR worked during the campaign is cited (time of the hold
  and of its release);
- the generated documents' sizes, counts and SHA-256 prefixes are given and match the 2026-12-11
  ones;
- every row of the 2026-12-11 Measures, variants, CI KPIs, Resources and session tables has its new
  figure (or "not measured" with why), the old one, and better / worse / same; rows new since
  2026-12-11 are marked as such;
- the two CI KPIs come from one `just perf-kpi` run, with their CI maximums from
  `test/shared/perfKpi.ts` at the measured commit;
- each 2026-12-11 finding has a line and a figure;
- every regression and every figure over a CI maximum is in the conclusion;
- each figure in the report is found in the campaign's own output under `out/reports/perf-campaign/`
  of the worktree (the study Driver keeps that output's summary in the CR's folder, without
  personal paths); no figure is computed or estimated beyond the median, p95 and differences;
- the pull request's diff adds only `docs/performance/2026-12-19-performance-analysis.md`, whose text
  equals `04-study-report.md`'s at the pushed head (read from the branch, not from a copy);
- a search of the report for the home folder and the account name returns nothing;
- `just preflight` passes on the pull request's head (on Windows, the static and security stages),
  and its CI is green.

## Questions for the Chief of Staff

1. CPU profiles: the 2026-12-11 study took them (`--profile`), but the intake's list of the method
   does not name them. Should the campaign run `just perf-campaign --profile` (one more launch per
   document with figures over threshold, longer machine hold), or without profiles as this
   specification says?
2. "Same" in the comparison: what difference counts as no change (for example within 10 % of the
   2026-12-11 median, or within the p95 spread)? The specification leaves the rule to this answer;
   the report states the rule it applied.
3. CR 636 (`fix-edit-mode-toggle-14-to-32-s`, in `3-ready`): is it in the stack below this CR at the
   time of the campaign? If yes, the measured commit includes it and the report says so; the
   intake names only CR-642 and CR-645.
4. `kind: study` and `pr: yes`: `01-intent.md` calls this a study CR with a docs-only PR, and
   `02-answers.md` the PR; confirm the study Driver runs it rather than a CR Driver.
