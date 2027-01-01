# Confirm the frontmatter acceptance test no longer races (fm-001-s2)

## Goal

Contributors get a full CI that does not turn red because of how fast a runner renders a document: the
acceptance path `fm-001-s2-changed-value` of the group `frontmatter-schema` passes or fails on the
behaviour it checks, never on timing.

## State found: the fix is already on `main`

The request was filed from a CR-753 heavy run. The same failure was then fixed by CR-756,
[PR 924](https://github.com/gsemet/markdown-okf-schema-studio/pull/924), merged on 2026-12-31 and shipped
in 1.19.0. Read at `main` = `e1b587186`.

- **Cause** (CR-753 folder, `work/debugger/diagnosis.md`): the properties table is patched 300 ms after the
  edit (`FRONTMATTER_DEBOUNCE_MS`, `src/session/features/frontmatter.ts`), while the next render waits twice
  the last render time. The test relied on `slowDocument` being slow to render; after a fast render, the
  render came first and the test failed with "the table changed after the document was rendered again".
- **Fix, commits `709867cfc` and `8f5a28fa3`**:
  - `holdRenders` and `startUnlessHeld` in `src/session/previewSession.ts`, a test hook the product never
    calls, exported to the window tests as `holdRendersForTests` (`src/host-vscode/testHooks.ts`).
  - `showsAChangedValueBeforeTheNextRender` in
    `test/integration/acceptance/frontmatter-schema.acceptance.ts` waits for an idle preview, holds the next
    renders, edits, reads the new value, then releases. A second render on open can no longer change the
    render it compares with.
  - The twin walk "FM-001 S2" in `test/walks/frontmatter.test.ts` holds the renders the same way.
- Both places the diagnosis names under "Test" are covered. The assertions kept their intent.

## What changes

Nothing in the repository: no source, test, requirement or documentation change is left to make for this
request. This CR opens no pull request. Its only work is to check the evidence below at the head of `main`
and to record the result in this CR's folder, in `work/verify.md`.

If a point of the evidence fails, the CR stops and reports it with the failing log line. It does not start a
new fix: the cause would be another one than the one diagnosed.

## Decisions applied (`02-answers.md`)

- No grill question was asked; the owner wants the remaining CRs finished.
- Destination: the running batch batch-16.
- Behaviour follows what the shipped product does: the product timing stays as it is.
- A point that needs a product decision is an open question, below, not decided here.

## Out of scope

- The product timing itself: the 300 ms wait of the table patch and the wait of the render queue
  (`src/core/render/buildQueue.ts`). The diagnosis calls the race harmless for the writer: the new value
  shows either way.
- Why the page was sometimes rendered twice on open: a hypothesis in the diagnosis, not proved.
- The name and the comment of `slowDocument` (`test/shared/frontmatterDocuments.ts`), which still describe the
  old reliance on a slow render.
- Every other flaky test, `acceptance (layout-width)` included.

## Evidence

- **C1**: at the head of `main` under test, `showsAChangedValueBeforeTheNextRender` and the walk "FM-001 S2"
  read `before` with the renders held and release them only after the new value was read. Shown by the two
  files read at that head, with the lines quoted.
- **C2**: at that head, the last `main` push run of `ci.yml` has the job `acceptance (frontmatter-schema)`
  green at its first attempt, and its log holds `STEP done: fm-001-s2-changed-value`.
- **C3**: every heavy run that contains `8f5a28fa3` and ran this job has that step green at its first attempt.
  Runs read while writing this specification, all green:

  | Run | Commit | Job |
  | --- | --- | --- |
  | 53014313399 (branch of CR-756) | `0ec8ab85f` | 164151596166 |
  | 53014319638 (branch of CR-756) | `0ec8ab85f` | 164151614106 |
  | 53020249982 (`main`) | `8f5a28fa3` | 164171524706 |
  | 53029106976 (`main`) | `e5a8b1106` | 164200993947 |
  | 53118156892 (`main`) | `e1b587186` | 164487150535 |

  The CR-756 branch head `0ec8ab85f` carries the same fix before its merge.
- **C4**: the walk passes on the bench at that head: after `just compile`, the compiled
  `test/walks/frontmatter.test.ts` runs with Chromium present and "FM-001 S2" passes, not skipped.

Known limit, to repeat in the result: each of these five green runs logged `render 1 before the edit`. The
double render on open that CI showed in the red runs was not seen again, so the fix covers that case by its
construction (C1), not by an observed run.

## Questions for the Site Manager

1. This request duplicates CR-756, already merged. Should it be closed as done by
   [PR 924](https://github.com/gsemet/markdown-okf-schema-studio/pull/924), without entering batch-16? C1 to C3
   were read while writing this and hold; only C4 was not run. The specification above is the alternative: a
   check with no pull request.
2. Is "the new value shows before the document is rendered again" meant as a product guarantee? The use case
   StRS-MDOKFSTUDIO-FM-001 and the behaviour SwRS-MDOKFSTUDIO-FM-011 promise a table refreshed in place about
   300 ms after the last change, not an order against the render. If the order is wanted, it is a separate
   product change.
