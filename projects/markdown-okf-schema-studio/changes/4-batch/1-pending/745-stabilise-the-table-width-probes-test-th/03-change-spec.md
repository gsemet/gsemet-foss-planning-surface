# Make the table width test and the stale preview test reliable

## Goal

Two tests are red although nothing they protect is known to be broken:

- a table width test fails now and then in `just check` on a slow machine, so a sound change looks broken;
- the acceptance test of the stale preview fails in the heavy CI run, because its sample no longer fails to render.

After this change, both tests pass for the right reason and still catch the defects they were written for. The preview itself does not change, unless the work shows that it is wrong.

The code was read on the top of the batch's stack, at `a3626473`.

## What is known

### The table width test

The test is "Auto adds the probes of all tables before it reads one, and serialises once an element that did not change", in `test/page/widthVerdictsInChromium.test.ts`. It came with CR-729 (`b7b40440`).

The request suspected the first assertion, on the order of the probes. The one failure log found shows another assertion, the later one. The log is `changes/4-batch/2-actives/741-gfm-001-shows-missing-coverage-because-o/work/before-push-check.log`, line 9870:

- expected: `PRE`, `TABLE`, `TABLE`;
- received: `PRE`, `PRE`, `TABLE`, `TABLE`, `TABLE`, `TABLE`.

**Cause of that failure, from reading the code.** The test adds 50 px to the page, waits ten frames, and expects exactly one layout pass. In the log, each element was read twice, which is what two passes give. The probe assertion that follows did not run, so the log says nothing about it.

**Where the second pass comes from: a lead, not proved.** When a page loads, its toolbar opens for 700 ms as a hint, then closes with a 200 ms animation (`src/page/modules/toolbarCollapse.ts`). The start of the hint, its end and the end of each animation all start a width pass, through the `installToolbarCollapse` callback in `src/page/runtime.ts`. The test does not wait for the hint to finish. On a slow machine, one of these passes can fall in the ten frames that the test counts.

The product promises one reading of each element **per pass**, not one pass (`SwRS-MDOKFSTUDIO-PREVIEW-022`, scenario S11). On this evidence, the product is right and the test is too strict.

### The stale preview test

The test is the path `preview-003-s1-stale`, function `keepsTheLastGoodPage` in `test/integration/acceptance/rendering-core.acceptance.ts`. It pastes `UNRENDERABLE`, from `test/shared/previewPageFacts.ts`, and waits for "Preview is stale".

In heavy run 52472310276, it timed out with "Preview ready": the sample rendered. This is an intended effect of CR-729, which cuts content nested too deep instead of failing. That cut stays.

Other tests that make a render throw still expect the stale page, so no product defect is known here.

## What changes

### 1. The table width test

In `test/page/widthVerdictsInChromium.test.ts`:

- First, establish which event starts the second pass: confirm or drop the toolbar hint.
- The test starts counting only once the page is at rest. If the hint is confirmed, it uses `hintOver` from `test/page/chromiumPage.ts`, as other Chromium tests do.
- The readings are counted per layout pass. At least one pass must run after the change of height, and every pass must read each of the three elements exactly once. An extra pass is accepted; a second reading in the same pass is not.
- The other checks stay: all probes are added before the first is read, and no table is measured when only the height changed.
- The title and the `@tests_req` marker stay.

A longer fixed wait, a retry or a skip is not a fix.

If the work shows two readings in one pass, or probes added again when nothing changed, the product is wrong. It is then fixed in `src/page/modules/widthMode.ts` or `widthVerdicts.ts`.

### 2. The stale preview test

In `test/shared/previewPageFacts.ts`:

- `UNRENDERABLE` becomes a sample that still fails to render, everywhere it is used: in the acceptance test, which renders in the worker, and in the walk "PREVIEW-003 S1" of `test/walks/preview.test.ts`.
- Its comment says what is true now. `UNRENDERABLE_REASON` holds the message that the preview really shows.
- The sample fails well within the 30 s that the test already allows. That limit is not raised.

In `rendering-core.acceptance.ts`, the wait after the undo looks for `*a`, a piece of the current sample. It follows the new sample, or it would pass without checking anything.

The scenario keeps everything it proves:

1. a good page is shown, then a pasted text fails to render;
2. the preview says "Preview is stale", with the reason;
3. the last good page stays visible;
4. after an undo and a normal sentence, the preview shows a good page again.

If a render fails and the preview does not show the stale page, that is a product defect. It is fixed in this change, with its test, its requirement (`SwRS-MDOKFSTUDIO-PREVIEW-008`) and a `CHANGELOG.md` line.

### 3. Handling of the sample

The Driver of CR-732 left notes on such samples in the local folder `Projets/cr-732-local-notes/`, outside any repository. No input from these notes is copied into this folder or into the pull request. For the same reason, this specification describes no new sample.

### 4. Delivery

One pull request, stacked on top of the batch's stack, so no lower pull request is restacked. Without a product defect, it changes tests only: no file of `src/`, no requirement text and no changelog line.

## Out of scope

- Undoing or changing the depth cut of CR-729.
- Fixing the documents that still stall or crash the renderer: they have their own item, `two-crafted-documents-still-stall-or-cra`.
- The other tests of these files, and any other red job of the heavy run.

## Evidence

- **C1**: the event that starts the second pass is named, with a trace of the passes and what started each. If it cannot be established, the report says what was tried.
- **C2**: the old test fails on demand when an extra pass is made to fall in the counted frames, with the doubled list of the log. The new test passes in the same conditions. The code that forces the pass is temporary and not committed.
- **C3**: the new test still catches both defects. It fails when, as a temporary change, `widthMode.ts` reads each probe just after adding it. It fails too when `remember` in `widthVerdicts.ts` reads again the content that `keep` has just read.
- **C4**: on Windows, with `STUDIO_REQUIRE_CHROMIUM=1` so that nothing is skipped, the whole test file passes 20 times in a row, and 10 more times while the machine is kept busy. The report gives both counts.
- **C5**: the acceptance path `preview-003-s1-stale` fails with the old sample and passes with the new one, on the same base. The report gives the time between the paste and "Preview is stale".
- **C6**: the walk "PREVIEW-003 S1" passes with the new sample.
- **C7**: the diff of the acceptance test and the walk shows that the four points of the scenario are all still checked, and that the wait after the undo depends on the new sample.
- **C8**: a heavy CI run on the head of the pull request (`gh workflow run ci.yml --ref <branch> -f heavy=true`) has `acceptance (rendering-core)` green. Any other red job is named, with the reason it does not come from this change.
- **C9**: `just check` passes once on the rebased head, and the CI of the pull request is green at the same commit.
- **C10**: the list of changed files holds tests only, or the report names the product defect found and the test that fails without its fix.
- **C11**: the diff, the commit messages, the pull request and this folder hold no input from the local notes.

## Questions for the Chief of Staff

1. **A real sample, or a simulated failure?** The answers ask for a sample, so this specification keeps one. The item `two-crafted-documents-still-stall-or-cra`, answered the same day, makes that hard in two ways:
   - its answer forbids publishing a working reproduction of a case that stays open, and a sample that fails to render, in a public pull request, can be one;
   - it fixes both of its cases in this same batch. A sample built on one of them would then render, and the heavy run would be red again.

   The alternative is to simulate the failure with the existing hook `setRenderOverrideForTests`, as `test/integration/lifecycle.test.ts` does. It publishes nothing and no renderer fix can break it. But the acceptance test would no longer show a real text failing, and the hook has not been tried there. I recommend it, if you accept that loss.
2. **If a real sample is kept, which change lands first?** The sample has to fail on the renderer that includes the fix of that item. Should this change wait for it?
3. **Should CI run the table width test?** The verification of CR-741 notes that CI skips it. It is not in the `test:breakout` list of `package.json`, which runs with Chromium. Adding it there would let CI prove the fix, at the cost of a longer `visual` job. Without it, C4 is the only proof.
