# CR-661 matrix probe (specification "Evidence" item 3), round 2

A measure, not a pass/fail threshold. Base `b25bc32e246e87be9db095bb6e24e6c27063eb17` (`main`), head
`9f11fa78188fec619ece0b01de09d4e47193e78f` (committed, not pushed). The probe is throwaway and committed
nowhere; its files are in `work/scratch/matrix-r2/` (`diagramEditProbe.ts`, `launch.sh`, `matrix.sh`,
`summarize.py`, raw `out/*.json`).

## What was measured

- Time from an edit of a diagram on screen to its new picture, in a real VS Code window (1.151.1, trusted
  launch of the project's real-window runner, `run-tests.js --campaign-only`), on this machine: Windows 11,
  AMD Ryzen 7 7800X3D (8 cores), 3440x1440 window.
- Document: `perfComplexDocument("2m", "diagrams")` (1 992 470 bytes, 15 985 lines, 24 diagrams of each of
  4 kinds). PlantUML with the built-in engine (`plantuml.useJar` false, as the run reports).
- One launch = one sample. A fresh window and a fresh fixture each time. Per launch:
  1. open the document in the editor and its side preview;
  2. when the first diagram of the kind exists in the page, reveal its source in the editor (the preview follows)
     and wait until the page reports that diagram has its first picture (`data-render-state`) and is on screen;
  3. at that moment, edit one label of its source (a unique token, via a workspace edit in the extension host);
  4. the time is from just before that edit (host `Date.now()`) to the frame after the page shows the token
     in that diagram's SVG (Mermaid) or image (PlantUML) (a MutationObserver, then a frame and a task, like
     the project's `perfComplexMeasure` probe).
- Offscreen diagrams of the same kind waiting = those with no `data-render-state`. Counted in the page at the
  first picture, at the moment the content patch reaches the page (the count that matters: the edit's own
  effect), and at the end. A sample with none waiting at the patch does not count: all 20 samples had 15 to 24.
- 5 launches per cell, interleaved (base Mermaid, head Mermaid, base PlantUML, head PlantUML, then again),
  each after the machine had three reads in a row under 25 % processor load.
- The extension host is busy with the 2 MB document for the first seconds, so the edit sometimes reaches the
  page late; that is in "edit after first picture" below and does not enter the time (it starts at the edit).
- The probe did not use `just perf-campaign`'s journeys; it replaced the scenario's body by an environment
  switch in a throwaway copy of `perfComplex.ts` (2 lines) in two detached worktrees, one per commit, built with
  `npm run compile` and `npm run bundle`. The bundles were checked: the head's `mermaidPreview.js` and
  `plantumlPreview.js` hold the head's `console.error` text of the queue's preparation, the base's do not. The
  detached worktrees are removed.

## Result (ms from the edit to the new picture)

| cell | samples (sorted) | median | count |
|---|---|---|---|
| Mermaid, base | 2852, 2890, 2919, 3137, 20324 | 2919 | 5 |
| Mermaid, head | 1507, 1611, 1635, 1640, 1677 | 1635 | 5 |
| PlantUML (built-in), base | 4051, 4252, 4254, 4306, 4350 | 4254 | 5 |
| PlantUML (built-in), head | 1522, 1565, 2133, 2136, 2243 | 2133 | 5 |

Medians: Mermaid 2919 -> 1635 ms (-1284 ms), PlantUML 4254 -> 2133 ms (-2121 ms). Both improve. Five launches
per cell, one machine, one day: not a statistical claim.

## Each sample

Columns: time; diagrams of the kind waiting at the first picture / at the patch / at the new picture; offscreen
diagrams drawn between the patch and the new picture (waiting at the patch minus at the end); the patch reached
the page this long after the edit; the edit came this long after the first picture.

Mermaid, base:

| sample | ms | waiting first / patch / end | drawn before | patch seen after | edit after first picture |
|---|---|---|---|---|---|
| s1 | 2919 | 23 / 17 / 0 | 17 | 1114 ms | 9162 ms |
| s2 | 3137 | 23 / 19 / 0 | 19 | 1110 ms | 2 ms |
| s3 | 2852 | 23 / 15 / 0 | 15 | 1237 ms | 11018 ms |
| s4 | 20324 | 23 / 24 / 0 | 24 | 1087 ms | 2 ms |
| s5 | 2890 | 23 / 15 / 0 | 15 | 1222 ms | 8980 ms |

Mermaid, head:

| sample | ms | waiting first / patch / end | drawn before | patch seen after | edit after first picture |
|---|---|---|---|---|---|
| s1 | 1611 | 23 / 17 / 14 | 3 | 1140 ms | 10240 ms |
| s2 | 1635 | 23 / 15 / 12 | 3 | 1217 ms | 10318 ms |
| s3 | 1640 | 23 / 15 / 12 | 3 | 1217 ms | 8041 ms |
| s4 | 1507 | 23 / 17 / 14 | 3 | 1135 ms | 8705 ms |
| s5 | 1677 | 23 / 15 / 12 | 3 | 1202 ms | 10456 ms |

PlantUML (built-in), base:

| sample | ms | waiting first / patch / end | drawn before | patch seen after | edit after first picture |
|---|---|---|---|---|---|
| s1 | 4306 | 22 / 17 / 0 | 17 | 1797 ms | 0 ms |
| s2 | 4350 | 23 / 17 / 0 | 17 | 1847 ms | 1 ms |
| s3 | 4252 | 23 / 19 / 0 | 19 | 1692 ms | 0 ms |
| s4 | 4051 | 22 / 16 / 0 | 16 | 1740 ms | 0 ms |
| s5 | 4254 | 23 / 19 / 0 | 19 | 1732 ms | 1 ms |

PlantUML (built-in), head:

| sample | ms | waiting first / patch / end | drawn before | patch seen after | edit after first picture |
|---|---|---|---|---|---|
| s1 | 2136 | 23 / 18 / 16 | 2 | 1754 ms | 1 ms |
| s2 | 2243 | 23 / 17 / 15 | 2 | 1853 ms | 0 ms |
| s3 | 1522 | 22 / 16 / 14 | 2 | 1196 ms | 0 ms |
| s4 | 1565 | 23 / 18 / 16 | 2 | 1261 ms | 0 ms |
| s5 | 2133 | 23 / 18 / 16 | 2 | 1738 ms | 0 ms |

## Reading

- On base, the edited diagram was drawn after every waiting diagram of its kind (drawn before = waiting at the
  patch, 15 to 24). On head, 3 (Mermaid) and 2 (PlantUML) offscreen diagrams were drawn between the patch and the
  new picture in every sample, the rest (12 to 16) still waiting at the end: the edited diagram went next,
  after the drawing in progress and the few the browser's visibility report lets through, as the specification
  says ("a few offscreen diagrams may still be drawn between the patch and that report").
- A large part of each figure is not the queue: the patch reached the page 1.1 to 1.2 s (Mermaid) and 1.2 to
  1.9 s (PlantUML) after the edit. What the change removes is the wait behind the offscreen diagrams after that.
- Mermaid base s4 (20 324 ms, all 24 diagrams waiting at the patch, edit right at the first picture) is far from
  the other four of its cell (2852 to 3137). Cause not found; kept as measured, not dropped. The median is not
  moved by it. The head's Mermaid edits all came 8 to 10 s after the first picture, base s1, s3, s5 at 9 to 11 s,
  s2 and s4 at 2 ms: the cells are not at the same phase of the open in every sample.
- No PlantUML or Mermaid figure got worse.

## Machine conditions

- Processor load read just before each launch (after the three-reads quiet wait, a fresh read): 2 to 34 %
  (Mermaid base 34, 5, 6, 4, 16; Mermaid head 30, 8, 2, 5, 5; PlantUML base 10, 15, 10, 5, 6; PlantUML head 10,
  9, 8, 5, 8). After a launch, 18 to 60 %: the window's own work.
- Other load on the machine: its usual background applications (the T3 Code app, a RGB-lighting service,
  Dropbox, a browser) and, possibly, other agents' runs in other worktrees (CR-662 and CR-663 are active in this
  batch); I could not tell whether one ran, and stopped no process. The quiet wait kept every launch from starting
  under 25 % load.
- Trial launches (5 on head, 1 on base) before the matrix, used to fix the probe, are not in the figures.
