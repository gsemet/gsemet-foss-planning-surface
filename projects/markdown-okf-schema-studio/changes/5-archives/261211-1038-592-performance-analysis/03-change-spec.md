# Performance analysis on very complex documents

kind: study

## Goal

The owner, 2026-12-10: "Je veux faire une analyse de performance de l'application." Grilled: where
is Markdown OKF-Schema Studio slow, or heavy in CPU and memory, when reading, annotating and editing
very complex documents ("Lecture annotetion édition sur des documents très compliqués"), and which
changes are worth filing for it?

Today only two paths have a measured maximum, `comment-selection` and `comment-create`
(SwRS-MDOKFSTUDIO-REVIEW-231, `test/shared/perfKpi.ts`), on the 464-line issue 547 document
(`test/probe/perf547Document.ts`). Nothing else is measured in a way the owner can rank, and earlier
performance work answered one symptom at a time.

This CR is a study. It opens no pull request and changes no code of the repository. Its result is
`04-study-report.md` in this CR's folder, and the scripts it wrote, under this CR's `experiments/`.
The sibling CR `performance-report-and-tools` brings both into the repository by an ordinary pull
request.

## Decisions (from `02-answers.md`)

1. Motive (perf-Q1, "A et C"): a measured baseline of the main journeys, with no precise symptom,
   and memory and CPU consumption over a long session.
2. Deliverable (perf-Q2): a report with figures, then one proposed CR per retained problem. Nothing
   is fixed in this CR.
3. Journeys (perf-Q3): reading, annotation and editing on very complex documents.
4. Documents (perf-Q4, replaced by perf-Q6): generated only, no real document; a generator that
   follows the shape of complex documents.
5. Complexity (perf-Q5): all four factors: many diagrams, nested blocks (admonitions, grids, tabs,
   tables, include), sheer length, many saved comments.
6. Memory and CPU (perf-Q7, "A et B avec mémoire et cpu"): a full work session (several previews,
   edits, comments, then rest) and CPU while typing; both memory and CPU are measured.
7. Machine (perf-Q8): the owner's Windows PC, in real VS Code windows; Linux CI is a reference for
   what it already measures.
8. What counts as a problem (perf-Q9): a gesture (typing, selection, click) over 100 ms; committing
   an edit or creating a comment over 500 ms; an opening over 2 s; memory that grows and does not
   come back; CPU used at rest. The KPIs already set in CI keep their own maximum.
9. Tools (perf-Q10) and report location (perf-Q11): for the study itself, replaced by decision 17;
   they are the content of `performance-report-and-tools` (generator and manual replay command in
   the repository, report under `docs/`, no new blocking CI threshold).
10. Backlog items (perf-Q12): `edit-mode-restyle-after-a-live-update` (P2),
    `toolbar-float-has-rule-slows-huge-pages` (P3) and the performance findings PERF-01 to PERF-17
    of `deep-analysis-review` (P4) stay as they are. The report puts figures on them, re-checks the
    October findings against the measured code, and proposes for each to keep, close or raise it.
    No duplicate CR.
11. Who runs it (perf-Q13): a study (`kind: study`), run by the study Driver, not by a worker, in
    the running batch, batch-14.
12. The commit measured (owner message, 2026-12-10): "rebase toi sur le code qui a evoluer en main
    et capture bien le sha1 pour ton rapport." The report names the exact commit measured, the same
    for every figure. `main` was at `2a9a2de780ea74d7d439bf1f78394e45b49f9dd3` at the grill.
13. Method (method grill, not changed by the owner): generated documents; latency in a real VS Code
    window with real mouse and keyboard (the `perf-547` harness), from the gesture to the result on
    screen, median and p95 over 3 launches; CPU and memory of the extension host, the webview (JS
    heap, element count) and child processes such as PlantUML; a scripted work session in cycles
    (open, edit, comment, close), memory read after each cycle for its slope, then 2 minutes of rest
    for the CPU; machine, versions, commit and load written in the report. The session's length is
    set by decision 24.
14. Documents matrix (perf-Q14, replaced by decision 24): four sizes with the same mix plus
    one-factor variants (diagrams only, nesting only, comments only). Decision 24 keeps the mix and
    the three variants, and changes the sizes and when the variants run.
15. Cause (perf-Q15): for each figure over its threshold, a CPU profile that names the function or
    style responsible.
16. When (perf-Q17): on an idle machine. The scripts are written first; the campaign runs once the
    other CRs of the batch are finished. It opens real windows: the PC stays unlocked and unused
    meanwhile.
17. Report and tools of the study (perf-Q16, perf-Q18, perf-Q19): no pull request; the report
    (`04-study-report.md`) and the scripts (`experiments/`) stay in this CR's folder, complete
    enough for `performance-report-and-tools` to bring them into the repository. The owner,
    verbatim: "pardon. etude + CR a coté pour garder les tools".
18. Spec critic: none; the study reviewer reviews the report.
19. No user name, home path or personal data in the report or the scripts: they are meant to be
    published later.
20. Opening threshold (perf-Q20): the 2 s judge the time to the first readable content shown. The
    time to the preview complete, with every diagram drawn, is also measured and reported, with no
    threshold of its own.
21. Live update (perf-Q21): a keystroke in the source editor to the change shown in the preview is a
    gesture: 100 ms.
22. PlantUML (perf-Q22): the built-in engine only, the default (`markdownOkfSchemaStudio.plantuml.useJar`
    off; Java is not installed on the machine). The report says so.
23. Duration (perf-Q23): the campaign is reduced to about one hour.
24. The reduction (perf-Q24): two mixed sizes, about 500 KB and 2 MB (replaces the four sizes of
    decision 14); the one-factor variants at 2 MB only, run only for the figures over their
    threshold; the work session lasts 10 minutes (replaces the 20 minutes of the method grill).

## What the study does

### Where it runs, and the commit

- The study Driver's detached worktree at the head of `main` when it creates it, after `just dev`
  (`.agents/guidelines/local-worktree.guidelines.md`). That head is the commit measured: its full
  SHA is written at the top of the report and every figure comes from it (decision 12). If `main`
  moves during the campaign, the worktree does not.
- Changes the study needs inside the worktree (a scenario, a launch argument, a measure) are made
  there, run there, copied into `experiments/` (see "Scripts kept"), and removed from the worktree
  at the end, as the study Driver's card asks.
- Before the campaign, `just perf-kpi` runs once in the worktree: it proves the real-window harness
  works on the machine and gives the two CI KPIs on this machine at this commit (decision 8, "the
  KPIs already set in CI keep their own maximum": compared, not re-judged).

### The documents (decisions 4, 5, 24)

A seeded generator, written after the shape of `test/probe/perf547Document.ts` (lorem ipsum words,
mulberry32, the same bytes on every call), produces:

- two mixed documents of about 500 KB and 2 MB, each with the same mix: Mermaid, PlantUML, Vega and
  draw.io diagrams (the kinds of `src/core/render/diagramKinds.ts`); nested admonitions, grids, tabs
  and tables, and `include` of other generated files; long running text; a comments sidecar with
  many saved threads, some in table cells;
- three one-factor variants at about 2 MB: diagrams only, nesting only, comments only. They are
  generated by the same generator, and measured only as "The journeys" says.

The report gives, for each document, its bytes, lines and the count of each factor, and the element
count of its rendered preview. The images and included files are generated too. Nothing comes from
a real document.

### The journeys (decisions 3, 13, 20, 21)

Each timed in the real window, with real mouse and keyboard through the CDP connection of
`test/integration/realInput/harness.ts`, from the gesture to the frame that shows its result, over
3 launches, median and p95 reported with the sample count:

- reading: opening the side preview, timed twice from the same command: to the first readable
  content shown (judged against 2 s, decision 20) and to the preview complete with every diagram
  drawn (reported, no threshold); scrolling the preview;
- annotation: text selection to the Comment button shown (as `selectionRelease` of
  `test/probe/perf547Measure.ts`), comment creation from Save to the highlight drawn (as
  `commentCreate`);
- editing: a keystroke in the preview's edit mode to the character shown; a keystroke in the source
  editor to the live update shown in the preview (a gesture, 100 ms, decision 21); a block commit
  to the block re-rendered.

Every journey runs on both mixed sizes. A one-factor variant at 2 MB runs only the journeys whose
figure on a mixed document is over its threshold, to say which factor costs it; with none over, the
variants are generated but not measured, and the report says so (decision 24).

PlantUML diagrams are drawn by the built-in engine, the default
(`markdownOkfSchemaStudio.plantuml.useJar` off, `resolvePlantUmlEngine` of
`src/core/configuration/plantUmlConfiguration.ts` returning `builtin`): it draws in the webview and
starts no process. The JAR pipeline is not measured; the report says so (decision 22).

### CPU and memory (decisions 6, 13, 24)

- During the journeys: CPU of the extension host, the webview's renderer and any child process,
  read from the process tree of the VS Code under test; on Windows the process list of
  `test/shared/hangDump.ts` (`Get-CimInstance Win32_Process`) gives the tree. With the built-in
  PlantUML engine no JVM is expected; the report lists the child processes it did see.
- The work session: a scripted session of 10 minutes in cycles (open several previews, edit,
  comment, close). After each cycle: extension host memory, the webview's JS heap and element count
  (through CDP), the child processes' memory. The report gives the slope over the cycles and whether
  memory comes back after the closes. Then 2 minutes of rest with every preview closed and one
  open: CPU used at rest.

### Thresholds and causes (decisions 8, 15, 20, 21)

- Each figure is set against decision 8's thresholds, with decisions 20 and 21 for the opening and
  the live update; a CI KPI against its maximum in `test/shared/perfKpi.ts`. The report says which
  threshold applies to which journey.
- For each figure over its threshold: a CPU profile of the process that spent the time (the webview
  through CDP `Profiler`, or a Chromium trace like the restyle phase of `perf547Measure.ts`; the
  extension host through its inspector), which names the function, or the style recalculation and
  its selector, responsible. The profile files stay out of the CR's folder when large (their place
  and how to produce them again are named); their excerpts are quoted in the report.

### The machine and the duration (decisions 7, 16, 23)

- The campaign starts only once the other CRs of batch-14 are finished, on the owner's Windows PC,
  unlocked and unused; one VS Code test window at a time.
- The campaign is planned to last about one hour (decision 23): two sizes, seven timed journeys,
  3 launches, the 10-minute session and its 2 minutes of rest, the variants and profiles only where
  a figure is over. The report gives its actual duration.
- The report writes the machine (CPU model, cores, memory, Windows build), the VS Code and Node.js
  versions, the PlantUML engine used (built-in), the extension's version and the commit, and the
  load seen before each launch. No user name, host name or home path (decision 19): paths are
  written relative to the worktree.
- Linux CI is a reference only for what it already measures (the two KPIs of the `perf` job).

### The backlog items (decision 10)

For `edit-mode-restyle-after-a-live-update`, `toolbar-float-has-rule-slows-huge-pages` and each of
PERF-01 to PERF-17 (`2-backlog/P4/deep-analysis-review/experiments/04-`, `05-` and
`06-performance-*.md`): whether the code at the measured commit still has the cause (a short
excerpt), the figure of this campaign that covers it when one does, and the proposal: keep, close
(delivered since, archives 051, 135, 420, 423, 516, 517, 518, 519, 558 among them) or raise. No new
CR for an item already there.

### The report: `04-study-report.md`

In this CR's folder: the question; the commit; the machine; the method (documents, journeys,
measures, the PlantUML engine, what was tried and dropped); the measures (one table per journey and
size: median, p95, samples, threshold, over or not; the opening's two times; the session's memory
per cycle and its slope; CPU at rest); the variants measured and why; the causes with their
profiles' excerpts; the backlog items' re-check; the campaign's duration; the conclusion; and the
findings, one bullet each, each a proposed change request (what, why, its evidence, its figures),
for the Chief of Staff to file in the inbox. No problem is fixed here.

### Scripts kept: `experiments/`

Under this CR's `experiments/`, numbered files (`01-...`), complete enough for
`performance-report-and-tools` to bring them into the repository (decision 17):

- the generator of complex documents (one file, with its parameters: size, factors, seed);
- the replay of the campaign: the scenarios and measures added to the harness, and the command that
  runs them all on a checkout, each file under the repository path it is meant for (written in its
  header comment);
- a `README.md`-style numbered note: how to put the files into a checkout at the measured commit,
  the command that replays the campaign, what it needs (an unlocked screen, about one hour, the
  default built-in PlantUML engine) and what it writes.

No user name, home path, secret or personal data in them.

## Out of scope

- Any performance fix, in `src/` or elsewhere (decision 2).
- A pull request, a commit or a push: `performance-report-and-tools` does that (decision 17).
- A new CI job, KPI or blocking threshold (decision 9); the maximums of `test/shared/perfKpi.ts`.
- Real user documents (decision 4).
- The PlantUML JAR pipeline, and installing Java (decision 22).
- The sizes of about 100 KB and 1 MB, the variants at other sizes, and a 20-minute session
  (decision 24).
- New CRs that duplicate `edit-mode-restyle-after-a-live-update`,
  `toolbar-float-has-rule-slows-huge-pages` or `deep-analysis-review` (decision 10).
- Measures on Linux or macOS machines beyond what CI already measures (decision 7).

## Evidence

The study reviewer checks, in `04-study-report.md` and `experiments/`:

- the commit is one full SHA, an ancestor of or equal to `main`'s head at the review, the same for
  every figure;
- the two mixed documents (about 500 KB and 2 MB) and the three 2 MB variants exist, with their
  measured sizes and factor counts;
- every journey of "The journeys" has median, p95 and sample count over 3 launches on both mixed
  sizes, against its threshold; the opening has both times, the first content judged against 2 s;
  the source-editor live update is judged against 100 ms;
- the variants were measured for exactly the journeys over their threshold on a mixed document, or
  the report says none was;
- the report names the built-in PlantUML engine and lists the child processes seen;
- the work session gives memory per cycle over 10 minutes, a slope, and CPU over the 2 minutes of
  rest;
- the report gives the campaign's duration;
- every figure over its threshold has a profile excerpt naming a function or a style;
- every backlog item of decision 10 has a figure or a code excerpt and a keep, close or raise;
- every finding is a proposed CR with its evidence;
- `experiments/` holds the generator and the replay, each naming its repository path, and the note
  runs the generator to the same bytes on a second call;
- no user name, host name or home path in the report or the scripts (a search for the home folder
  and the account name returns nothing).

## Questions for the Chief of Staff

None. The four questions of the first draft were answered by perf-Q20 to perf-Q24.
