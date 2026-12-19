# Redo the performance campaign after CR-648 and CR-649, before 1.18.0

kind: study
pr: yes

## Goal

The owner, 2026-12-19/20: "On est le 20 tu crées un nouveau rapport. Refais après les CR une vraie
campagne de perf avant la release."

The 2026-12-19 campaign (`docs/performance/2026-12-19-performance-analysis.md`, PR #751) measured
commit `77a1f1ea0d14bc0e7ecadc218ce6d40e2a46de63`, before the two performance fixes of batch-15:

- CR-648: a comment action (Reply, Resolve, Reopen, Delete) no longer scrolls the preview, and the
  probe's `thread` journey is fixed, so it can be measured;
- CR-649: no page reload after a comment Save on a large threaded document, a cheaper page plan and a
  cheaper compose box, and a `threadChangeFallbacks` count in the `comment` journey's report.

The owner wants the figures of the release itself, measured after these fixes, in a new report. The
question stays the one of the 2026-12-11 and 2026-12-19 studies: where Studio is slow or heavy on very
complex documents, by how much, and, for each figure, whether it got better, worse or stayed, now
against both earlier reports. It also says whether the effects CR-648 and CR-649 announced show.

This CR is a study, run by the study Driver. It measures, writes a report and delivers that report
by a docs-only pull request. It fixes nothing.

## Decisions (from `02-answers.md` and the intake)

1. Place (owner): after CR-649, just before the release CR-640 in the stack of batch-15.
2. Machine (CoS): nothing else runs during the campaign; the Foreman holds the other slots.
3. Delivery (CoS): one docs-only pull request that adds the new report. No source change.
4. Method and thresholds (CoS): unchanged from 2026-12-19 and 2026-12-11. "Same" = a median within
   10 % of the earlier median; beyond it, better or worse.
5. Profiles (CoS, as for CR-646): no `--profile` in the first pass; a profile only for a scenario
   worse than before (see "CPU profiles").
6. Regressions (CoS): a regression is reported, not fixed here. A figure over a CI maximum is said in
   the report; the CoS decides with the owner.
7. `thread` journey (CoS): included, since CR-648 fixes its probe.
8. Commit measured (intake): the head of the branch directly below this CR in the stack, which
   carries CR-648 and CR-649.
9. Figures (intake): measured, never estimated; one run, so they are not verified by a second run; a
   figure that cannot be measured is said so.
10. Load (intake): the load before each launch under 20 %, and the load used recorded.
11. Report file (intake): `docs/performance/2026-12-20-performance-analysis.md`, named with the date
    of the run.
12. Release notes (intake): the 1.18.0 release notes quote only this report's medians; that is a later
    step of CR-640, not of this CR.

## What the study does

### Where it runs, and the commit

- The study Driver's worktree at the head of the branch directly below this CR in the stack (CR-649's
  branch, which contains CR-648), after `just dev`
  (`.agents/guidelines/local-worktree.guidelines.md`). The head's full SHA is written at the top of
  the report, and every figure comes from it (decision 8). The report says that the measured commit
  contains CR-648 and CR-649 (their commits, found in `git log` of that head). If the stack moves
  during the campaign, the worktree does not; the pull request is then rebased onto the new branch
  below, and the measured SHA stays the one written.
- The worktree is not changed for the measure: `just perf-campaign` and `just perf-kpi` run as they
  are at that commit, with the probe and report changes CR-648 and CR-649 brought
  (`test/integration/perfComplex.ts`, `test/integration/perfCampaign.ts`,
  `test/integration/perfCampaignReport.ts`). No scenario, argument or measure is added (decisions 3,
  4).

### Exclusive machine (decisions 2, 10)

- The campaign starts only once the Foreman confirms that no other CR of batch-15 is working, and
  the slots stay held until the figures are taken. The report cites that confirmation with the times
  of the hold and of its release (the 2026-12-19 report could not cite it). The screen stays unlocked
  (`_require-unlocked-screen` of both recipes refuses otherwise).
- Before each launch the runner waits, 30 minutes at most, until the load is under 20 % (the default
  `--max-wait-minutes 30` of `test/integration/perfCampaign.ts`). The report lists the load before
  each launch, in launch order, and the load at its end where the tool gives it, and names each launch
  that began at or above 20 %. The load just before and during `just perf-kpi` is recorded too (the
  2026-12-19 report lacks the second).

### The campaign (decision 4)

Same machine as 2026-12-11 and 2026-12-19 (AMD Ryzen 7 7800X3D, 31 GB, Windows 11 Home build 26200),
real VS Code windows, real mouse and keyboard through CDP, PlantUML built-in engine
(`markdownOkfSchemaStudio.plantuml.useJar` off; the JAR engine and Java not measured). The report
names the VS Code, Electron, Node.js and extension versions, as the 2026-12-19 report does.

1. `just perf-kpi` once in the worktree: the two CI KPIs (`comment selection`, `comment creation`)
   on this machine, with their CI maximums from `test/shared/perfKpi.ts` at the measured commit, and
   the 2026-12-19 and 2026-12-11 figures (selection 9.5 and 9.8 ms; creation 108.4 and 482 ms).
2. `just perf-campaign` with no argument (see "Performance campaign" in CONTRIBUTING.md): three
   launches of each mixed document (500 kB, 2 MB) with every journey, `thread` included (decision 7),
   the 2 MB one-factor variants (`diagrams`, `nesting`, `comments`) for the journeys over their
   threshold on a mixed document, then the 10-minute work session on the 500 kB document and 2 minutes
   of rest (the memory over time). The `references` document is not run. Medians and nearest-rank p95
   of the 3 launches pooled, by `test/integration/perfCampaignReport.ts`. The documents are those of
   `test/probe/perfComplexDocument.ts`, whose bytes the unit test pins: the report gives their sizes,
   counts and SHA-256 prefixes, which match the 2026-12-19 ones.
3. Thresholds: those of `test/integration/perfCampaignReport.ts` (opening 2 s to the first readable
   content; gestures 100 ms; comment Save and block commit 500 ms; the CI KPIs their own maximum), as
   on 2026-12-19.

Rows the campaign tool gives now and neither earlier report has a figure for (for example the
`threadChangeFallbacks` count of CR-649, or a paint / probe-read flag on "first readable content" if
CR-648's optional part 4B landed) are reported with their figures and marked "new".

### The comparison (decision 4)

For each figure of the 2026-12-19 report (Documents, Measures of 500 kB and 2 MB, one-factor variants,
CI KPIs, memory after opening, child processes, CPU while it runs, the work session's table, CPU at
rest), the new report gives:

- the new figure (median / p95 and samples for the timings), the 2026-12-19 figure and the 2026-12-11
  figure, and two words: better / same / worse against 2026-12-19, and against 2026-12-11 (rule of
  decision 4); a row 2026-12-11 had no figure for says "no 2026-12-11 figure";
- over or under its threshold, now and on 2026-12-19;
- "not measured" with why, for a figure the campaign cannot give at this commit (decision 9).

### The effects of CR-648 and CR-649

A section of the report says, each with its figures, whether these show:

- no full page assignment on the `comment` journey (2026-12-19: 2 or 3 per launch on the 2 MB mix and
  the `comments` variant), and `threadChangeFallbacks` = 0 in every launch;
- "Save to highlight" with threads: 2 MB mix and `comments` variant (2950 and 2670 ms on 2026-12-19),
  500 kB (369 ms, p95 854 ms);
- "Comment button to compose box": 2 MB (487 ms, p95 618 ms on 2026-12-19), 500 kB (113 ms);
- the `thread` journey (Reply, Resolve, Reopen, Delete, and the first move): measured now, on each
  document, or "not measured" with why (failed in all six launches on 2026-12-19);
- the edit-mode toggle and leave (2 MB 345 and 299 ms, 500 kB 91 ms on 2026-12-19);
- the CI KPIs of `just perf-kpi`.

The 2026-12-19 findings A, B and C, and the 2026-12-11 findings that report re-checked, each get a
line: still true, partly or no longer, with the figure that says it.

### CPU profiles (decision 5)

None in the first pass. For a scenario whose median is worse than on 2026-12-19 beyond the rule of
decision 4, one launch of `just perf-campaign --document <document> --journey <journey> --launches 1
--profile` for that scenario only, after the main campaign and inside the machine hold; its figures
stay out of the tables, and the report gives its top self times as the 2026-12-19 report does. With
no such scenario, the report says that no profile was taken.

### Regressions (decision 6)

A figure worse than on 2026-12-19 or 2026-12-11, and above all one over a CI maximum (the two KPIs of
`just perf-kpi`) or newly over a study threshold, is stated in the report's conclusion with its
figures. The study changes no code for it; the study Driver reports it to the CoS in its hand-back.

### The report

`04-study-report.md` in this CR's folder, and its copy delivered by the pull request as
`docs/performance/2026-12-20-performance-analysis.md` (decision 11: if the run is on another day,
that day's date names the file, and the PR says so). It follows the 2026-12-19 report's shape: title,
measured commit, machine, versions, PlantUML engine; Question (with the rule for "same"); Conclusion
(better, same, worse, regressions, effects of CR-648 and CR-649); Method with "Load and duration" and
the CI KPIs; Documents; Measures and variants with the comparison; Resources and the work session;
CPU profile if any; Findings re-checked; Findings (each a proposed change) if any; Limits, which says
that the figures come from one run. It links both earlier reports.

It holds no user name, host name or home path: paths are relative to the repository. The study
Driver keeps the summary of the campaign output (`summary.md`, `report.json` of
`out/reports/perf-campaign/`) and the KPI output in the CR's `work/` folder, without personal paths.

## Delivered by the PR

- `docs/performance/2026-12-20-performance-analysis.md`: the report of this campaign, with the
  comparison to `docs/performance/2026-12-19-performance-analysis.md` and
  `docs/performance/2026-12-11-performance-analysis.md`.

Nothing else: no change under `src/`, `test/`, `requirements/`, `scripts/`, the `justfile`,
`package.json`, CONTRIBUTING.md, the CHANGELOG or `docs/releases-notes/`. The commit is a `docs:`
commit (`.agents/guidelines/git-commit-message.guidelines.md`). The pull request sits in the stack
between CR-649 and CR-640 (`.agents/guidelines/stacked-prs.guidelines.md`), updated by rebase only.

## Out of scope

- Any performance fix, a fix of a regression found, or a change to the campaign tools (decisions 3,
  6).
- The release notes and the CHANGELOG of 1.18.0: CR-640 writes them and quotes this report's medians
  (decision 12); this CR edits none of CR-640's files or specification.
- The `references` document, the PlantUML JAR engine, Linux or macOS measures beyond the CI KPIs.
- New sizes, variants, journeys, thresholds or CI jobs; a second run to verify the figures.
- Filing new CRs: the report proposes, the CoS files.

## Evidence

The study reviewer checks, in `04-study-report.md` and in the pull request:

- the measured commit is one full SHA, the head of the branch below this CR when the worktree was
  made, contains the commits of CR-648 and CR-649, and is the same for every figure;
- the report names the machine (the one of 2026-12-11 and 2026-12-19), VS Code, Electron, Node.js,
  extension version and PlantUML engine;
- the Foreman's confirmation of the machine hold is cited with its times; the campaign's start, end
  and duration are given;
- the load before each launch is listed in launch order, each launch at or above 20 % named; the load
  before and during `just perf-kpi` is given;
- the generated documents' sizes, counts and SHA-256 prefixes are given and match the 2026-12-19 ones;
- every row of the 2026-12-19 Measures, variants, CI KPIs, Resources and session tables has its new
  figure (or "not measured" with why), its 2026-12-19 and 2026-12-11 figures, and a word against each
  by the 10 % rule; new rows are marked "new";
- the effects section answers each item of "The effects of CR-648 and CR-649" with a figure: full page
  assignments and `threadChangeFallbacks` per launch of the `comment` journey, Save with threads, the
  compose box, each `thread` row, edit-mode toggle and leave, the CI KPIs;
- the two CI KPIs come from one `just perf-kpi` run, with their CI maximums read from
  `test/shared/perfKpi.ts` at the measured commit;
- a profile exists for each scenario worse than 2026-12-19 beyond the rule, and none otherwise, or the
  report says why not;
- every regression and every figure over a CI maximum is in the conclusion;
- each figure in the report is found in the campaign's own output under `out/reports/perf-campaign/`
  of the worktree or in the `just perf-kpi` output, whose summaries are kept in the CR's `work/`
  folder; no figure is computed or estimated beyond the median, p95, differences and percentages;
- the pull request's diff adds only `docs/performance/2026-12-20-performance-analysis.md` (or the
  file of the run's date), whose text equals `04-study-report.md`'s at the pushed head, read from the
  branch, not from a copy;
- a search of the report for the home folder and the account name returns nothing;
- `just preflight` passes on the pull request's head (on Windows, the static and security stages),
  and its CI is green.

## Questions for the Chief of Staff

1. `kind: study` and `pr: yes`: `01-intent.md` calls this a study CR run by the study Driver with a
   docs-only PR, and `02-answers.md` names the PR but not the study kind. Confirm the study kind
   (as answered for CR-646), so these lines stay.
2. Profile trigger: "worse than before" is read here as worse than 2026-12-19 beyond the 10 % rule.
   Should a scenario worse than 2026-12-11 only (but not than 2026-12-19) also get a profile?
3. Load: the runner launches anyway after its 30-minute wait, and four launches began above 20 % on
   2026-12-19. Is a launch that begins at or above 20 % kept and named in the report, as this
   specification says, or redone?
