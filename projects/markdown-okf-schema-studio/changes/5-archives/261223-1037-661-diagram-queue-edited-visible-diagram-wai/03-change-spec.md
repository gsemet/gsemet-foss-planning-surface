# Diagram queue: edited visible diagram goes first, no retry loop

Change CR for batch-16. Source: the owner's words in `intake/request.md` (2026-12-19) and
`02-answers.md` (2026-12-21: launch the performance CRs; the intent is the owner's own words, no
grill). Read at `main` `66d7ea18`.

## Goal

- A writer who edits a diagram they can see gets it redrawn before the offscreen diagrams that were
  already waiting.
- A failure in the queue's preparation step never makes the queue retry without end.

Both were suspicions from the analysis of the closed PR #706. The owner asks to reproduce each with a
unit test, measure the first in a real window, and fix what is confirmed.

## What the code does today

File: `src/page/modules/diagramQueue.ts`, `createDiagramScheduler`. There is one queue per page module
(Mermaid, PlantUML, Vega) and one per kind in `diagramRuntime.ts` (draw.io, Excalidraw).

The spec-writer ran the real module once on Node 24 with a simulated window, writing nothing. Both
suspicions reproduce at queue level; no real window was measured.

| Case | Result on `66d7ea18` |
| --- | --- |
| Six offscreen diagrams drawing, then an edited one queued and reported visible | drawn last, after all six |
| The same, queued by a function (as Mermaid and Vega do after a content patch) | drawn last, and never observed while it waits |
| `beforeTurn` throws, or returns a rejected promise | called 20 000 times (the test's cap) before a single timer ran |
| The function given to `enqueue` throws | the same loop |
| `draw` throws | no loop: one call per diagram, the queue goes on |

Causes:

1. `drain()` works on `batches[0]` until it is empty, and `pickNextFrom` looks for a visible diagram
   in that batch only.
2. A batch given as a function is evaluated, and its diagrams observed, only when it becomes
   `batches[0]`. `mermaidPreview.ts` and `vegaPreview.ts` queue content patches this way, so looking
   across batches is not enough for them. `plantumlPreview.ts` and `diagramRuntime.ts` queue arrays.
3. When `beforeTurn` fails, the batch stays in `batches`, and the `finally` of `drain()` calls
   `scheduleDrain()`, which starts again in a microtask. Timers, painting and input get no turn, so in
   a page this would be a freeze.

## What changes

### 1. Diagrams near the viewport go first, across all waiting requests

File: `src/page/modules/diagramQueue.ts`.

- The next diagram is chosen among every waiting request, not only the oldest:
  1. a diagram known to be near the viewport (the existing `IntersectionObserver`, margin
     `600px 0px`); among several, one from the most recent request first, so the diagram just edited
     goes before the visible ones that already waited (question 1);
  2. otherwise the oldest request, in its own order, as today.
- A request given as a function is evaluated, and its diagrams observed, no later than the next choice
  after it was queued, so they can be reported visible while older requests wait.
- The drawing in progress is never interrupted, and two drawings of one queue never overlap.

These points must hold; each is a likely regression of this change:

- **Theme.** `beforeTurn` reads the theme. It runs before the first drawing of a request that arrived
  after its last run. Otherwise a visible diagram of a theme request, now drawn early, would be drawn
  in the old colours and leave the queue.
- **A diagram in two requests** (an edit, then a theme change): drawing it for one request does not
  stop its observation or forget its visibility while another request still holds it.
- **Detached diagrams** are skipped, and no longer observed.
- **`beforeTurn` may call `enqueue`**: PlantUML does it on a theme change.
- Unchanged: the wait for the first animation frame, the 12 ms slices, `flush` (export and print), the
  path without `requestAnimationFrame` (`parallelWithoutRaf`), and the public shape of
  `DiagramSchedulerOptions` and `DiagramScheduler`.

The browser reports visibility after a rendering step, so a few offscreen diagrams may still be drawn
between the patch and that report. The measure below shows how much this costs.

### 2. A failing `beforeTurn` does not loop

File: `src/page/modules/diagramQueue.ts`. The owner accepts "dropped or bounded"; this text follows
the recommendation of question 2.

- When `beforeTurn` throws or rejects, the requests waiting at that moment are dropped, their diagrams
  are no longer observed, and the error is reported once with `console.error`. The queue does not
  start again by itself.
- The queue stays usable: the next `enqueue` starts a new drain and calls `beforeTurn` again.
- A dropped diagram keeps the state it had (its earlier picture, or not drawn).
- No unhandled promise rejection is left by this path.

### 3. Requirement

File: `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-003.md`. The code keeps its
`@implements_req SwRS-MDOKFSTUDIO-DIAG-003` marker.

- S8 (Diagrams near the viewport are drawn first), new row: "The writer edits a diagram near the
  viewport while other diagrams wait" / "It is drawn before the waiting diagrams that are not near the
  viewport, once the drawing in progress ends".
- S4, first row: the outcome "in the order requested" no longer holds for a visible diagram. New
  outcome: "No drawing starts before the one in progress finishes; the requests are drawn in the order
  requested, except the diagrams near the viewport, which go first (S8)".
- S5, first row: "the cream pass starts only after the dark pass ends (passes run one at a time…)"
  becomes a statement about the drawing in progress, for the same reason.
- New scenario S9 (refusal), "A failed preparation does not repeat": GIVEN waiting diagrams; WHEN
  reading the theme or loading the engine before a drawing fails; THEN the waiting requests are
  dropped, the failure is reported once, the page stays responsive, and a later request is tried again.
- Verification notes: name the new tests; "Criteria" says "drawings never overlap" in place of
  "passes never overlap", and "after the running drawing ends" in place of "after the running pass ends".
- Checked neighbours, no text change: DIAG-009 (its S4 order is that of the PlantUML renderer's own
  queue, which this CR does not touch), DIAG-022 and DIAG-031 (redraw on a theme change, still true).
- Run `just requirements-update` (generated fields are never hand-edited) and add a dated entry to
  `requirements/tiers/log.md`.

### 4. Changelog

One line under `## Unreleased` in `CHANGELOG.md`, in the user's terms: an edited diagram on screen is
redrawn before the offscreen ones that wait. It quotes the before and after figures measured below,
with "one run" when they come from one run.

## Out of scope

- Interrupting a drawing in progress, or drawing several diagrams of one queue at once.
- An order between the queues of different diagram kinds.
- The speed of the engines, the 12 ms slice and the 600 px margin.
- A new message on a diagram whose preparation failed.
- The other findings of the performance campaigns, and the campaign's length (their own CRs).

## Evidence

1. Unit tests in `test/page/modules/diagramQueue.test.ts`, with the file's simulated window. The first
   five fail on `66d7ea18`; the output of that run is recorded.
   - An edited visible diagram queued as an array behind an offscreen request is drawn next
     (`DIAG-003#S8`).
   - The same, queued as a function: it is observed before the older request ends, then drawn next
     (`#S8`).
   - Two visible diagrams in two requests: the most recent request goes first (`#S8`).
   - `beforeTurn` throws: a bounded number of calls, one report, timers still run, and a later
     `enqueue` draws (`#S9`). The test caps the calls itself, so that it fails on the old code instead
     of hanging.
   - `beforeTurn` rejects: the same (`#S9`).
   - A visible diagram of a request queued after a theme change is drawn only after `beforeTurn` ran
     again (`#S8`).
   - A diagram in two requests stays observed until the last one is drawn (`#S8`).
2. Existing tests pass with their assertions unchanged, in particular the two of
   `diagramQueue.test.ts`, and in `mermaidPreviewEntry.test.ts` "Mermaid draw passes run one at a
   time, in the order they were requested" and "a Mermaid theme change during a drawing is drawn after
   that drawing ends".
3. A measure in a real VS Code window, before (`main`) and after (the head), on the same idle machine:
   the time between an edit of a visible diagram and its new picture.
   - Document: the `diagrams` variant of `test/probe/perfComplexDocument.ts` (2 MB, 24 diagrams of
     each of 4 kinds).
   - Kinds: Mermaid (queued as a function) and PlantUML with the built-in engine (queued as an array).
   - The edit is made soon after the document opens, while offscreen diagrams of the same kind have no
     `data-render-state`. Their number is recorded at the edit; a sample with none waiting does not
     count.
   - Reported in the pull request: each sample, the median and the sample count, with "one run" when
     it is one. There is no pass threshold: the owner gave none. A figure that does not improve is
     reported as such, and goes to the Chief of Staff before the pull request is announced ready.
4. `just requirements-lint`, `just check` and `just preflight` pass. On Windows, preflight runs the
   static and security stages only, and CI runs the others. The visual jobs run on this pull request,
   because it changes `src/page/`.

## Questions for the Chief of Staff

1. **Which diagrams go first?** "Visible and just-edited diagrams go first" can be read two ways.
   Recommendation, used above: visible diagrams first, the most recent request first among them; an
   edited diagram that is offscreen keeps its turn. The other reading also moves offscreen edited
   diagrams ahead, which delays the visible ones only if they are placed before them.
2. **A failing `beforeTurn`: drop or retry?** Recommendation, used above: drop the waiting requests
   and report once. It is the simplest, but after a passing failure those diagrams stay as they are
   until the next edit or theme change that queues them. The alternative is one more try, after a
   timer, before dropping.
3. **The function given to `enqueue` can cause the same loop** when it throws. The owner named only
   `beforeTurn`. Recommendation: treat it the same way here (drop that request, report once, one more
   unit test), since part 1 rewrites that code. Not included until confirmed.
4. **Where does the real-window measure live?** No journey of `just perf-campaign` covers it.
   Recommendation: a new journey in `test/integration/perfComplex.ts`, run only when named with
   `--journey`, so the campaign gets no longer. It touches the same files as
   `perf-campaign-45-minutes-stable-kpis`, also bound for batch-16, so the two need an order. The
   alternative is a throwaway probe, with only its figures kept in the pull request.
