# CR-638 investigation: a thread on a whole code block, and hostBridgeInChromium

Smallest change: in `commentPlan.ts` take the `<pre>` (parent of `code[data-line]`) as a highlightable block, collect code blocks always, and highlight it like a picture; a second thread on a taken block, or a missing code rank, gets a badge. Fix the test's wait.
Cause confirmed (real render): `data-line` sits on `<code>`, whose parent `<pre>` is under `SKIP`, so `eligible` refuses it and the thread is orphaned.
hostBridgeInChromium: 20 failures in 30 runs alone (67%); the test waits for any key, the `viewPreferences` key written at start, before the theme write lands (about 84 ms later).
## Question 1: literalinclude alone (answer 9, case 3)
Not orphaned on the builtin render: it is `div.myst-unresolved[data-line]`, its text is highlighted. Keep it a text highlight (regression test) or force a badge? Sphinx engine not tested.
## Question 2: three claims of the spec that the real render does not bear out
"Set target never offered" is wrong for e20 today; a math block alone is highlighted as text, not badged; a `pre` already is a tab stop.
## Risk 1: the `pre` already has `tabindex=0` (copy button); `updateImages` and `paintFocus` would strip it
## Risk 2: a drag selection in the code ends in a click that toggles and closes the popover, so "Set target" is lost
## Risk 3: `taken` is per plan, so a partial replan (CR-633 memory) can take a block twice
## Risk 4: `widthVerdicts` `IMAGE_MARK` and the export strip of `role` and `aria-haspopup` cover `img` only

## Files and entry points

All paths in the worktree `markdown-okf-schema-studio.worktrees/batch-15-CR-638`.

Real render, checked in Chromium with `buildPage` and `previewComments`:

- A fenced code block renders as `pre[tabindex=0] > code.shiki[data-line][data-end-line]`. The `pre` has no `data-line`. Indented code is the same. The `code-block` directive with `:caption:` renders `figure > figcaption + pre > code[data-line]`.
- `src/page/modules/commentPlan.ts` (`planThreads`):
  - `eligible(element)` refuses an element whose parent is under `SKIP` (`pre, code, ...`). `code[data-line]` is refused, so `blockFor` never returns the block, `badge()` returns undefined and the thread becomes `{kind:"orphan"}`. `between` finds no text and no picture, so nothing else catches it.
  - `targeted` already returns `{kind:"badge", block: code.parentNode, after:true}` for a code target, bypassing `blockFor`. It works for a code passage, not for a whole block.
  - `markers.codes` (via `codesIn`) is collected only when some thread has a code target (`withCodes`). A whole-block thread without a target does not get it.
  - `taken` (pictures already highlighted) is per plan.
- `src/page/modules/commentPlacements.ts`:
  - `updateImages` (about lines 184-199) puts `MARK`, `data-okf-comment-resolved`, `tabindex`, `role`, `aria-haspopup` on the element, and removes all five when the thread goes.
  - `updateBadges` (`after: true` puts the badge on its own line below the block) and `updateOrphans` (the "Orphaned comments" box).
  - `createPlanMemory` (`commentPlanMemory.ts`, CR-633) replans only the threads a change touched, with a scope `window`, `block` or `everywhere` per thread.
- `src/page/modules/commentThreads.ts`:
  - `intercept` (capture) uses `holderOf = closest([MARK],[BADGE],[ORPHAN])` and toggles on any `click` inside a holder.
  - Enter or Space on a holder toggles.
  - `pressOutside` (pointerdown or mousedown) returns when the holder is the open thread's own.
  - `paintFocus` sets `tabindex=0`, `role=button`, `aria-haspopup`, and removes them when comments are hidden (`html[data-sphinx-preview-comments="off"]` or `[data-okf-show-comments="false"]`). `visibilityChanged` repaints all marks.
- `src/page/modules/codeRetarget.ts`:
  - `offer()` (about lines 193-201) needs `deps.openId() ?? kept`, a thread with `retarget`, and `thread.orphaned !== true`. That is the host flag only, false for e20 (the host posts `retarget: "codeBlock"`, see `src/session/features/documentComments.ts` lines ~90-115).
  - `kept` (line 143) is set only when the close reason starts with "pointerdown outside" or is "discarded" (`closed(...)`, lines ~445-446).
  - `paintGrips` is only for threads with a found code target.
- `src/core/preview/styles/reviewCommentStyles.ts`: `mark[...]` rules and `img[data-okf-comment-thread]` outline rules (lines 23-35: outline, resolved, focus-visible). An outline moves no edge, which is the right model for a `pre`. `commentStyles.ts` lines 242-253 hide the `img[...]` and `mark[...]` highlights when comments are off. `codeBlockStyles.ts` has `OPEN_MARK` for marks inside code.
- `src/core/export/exportContent.ts` (lines ~181-190): `REMOVED_ATTRIBUTES` has `tabindex` and `REMOVED_ATTRIBUTE_PREFIXES` has `data-okf-comment`, for every element. `role` and `aria-haspopup` are removed for `img` only. A `pre` would keep them. Existing pattern for the test: `test/core/export/htmlExport.test.ts` lines ~305-325 (image comment).
- `src/page/modules/widthVerdicts.ts` (lines ~40-60): `IMAGE_MARK` ignores the comment attributes for `IMG` only, when computing a block's content signature.
- `src/page/modules/codeCopy.ts`: the copy button is a body-level floating button (not inside `pre`, so the holder click does not reach it). It makes every copyable `pre` `tabindex=0` when it has none. Enter or Space on a focused `pre` is not used there today.
- `src/page/modules/codeSelection.ts`: `codesIn` and `isCodeContent` (a `code` whose parent is `pre`).
- CFM spec and its capture:
  - `test/core/render/cfm-spec-examples/0.1.json` line 23: example 20 has `"display": "orphaned"`.
  - `docs/cfm/0.1/index.md` ("What a thread can be attached to") and example 20.
  - `test/site/cfmSource.ts` lines 145-156: `orphaned: thread.display === "orphaned"`.
  - `test/core/render/cfmSpecExamples.test.ts` lines 38-39: `display?: "orphaned"`.
  - `test/site/cfmCapture.ts` `checkDisplayed` (lines ~185-225): the `thread.orphaned` branch, `markOf`, and the click that opens the popover.
  - CFM 0.1 was never published (`git tag --contains 3cc4a4c8` returns nothing), so it can be edited in place.
- Tests that exist:
  - `test/page/modules/commentDocumentThreads.test.ts` line 86, "markers around only a code block put the badge on it". Its fake DOM puts `data-line` on a bare `pre`, so it hides the cause. New unit tests must use `pre > code[data-line]`.
  - `test/page/modules/codeRetarget.test.ts` line 439, "Set target is offered for a whole-block thread on code" (fake DOM).
  - Real-render Chromium tests: `test/page/commentHighlightBlocksInChromium.test.ts`, harness `test/page/chromiumPage.ts` (`buildPage`, `launch`, `openPage`, `drawn`) and `postedDocumentThreads`. Run with `node --import ./scripts/register-myst-patches.mjs` (as `scripts/node-test.mjs` does).
- Requirements and docs to update:
  - `requirements/tiers/swrs/review/SwRS-MDOKFSTUDIO-REVIEW-047.md` S3 (lines 96-100) says "markers surround only a code block ... shows the comment badge, not orphaned", which is also what the spec wants. REVIEW-060 S3 (line 65) covers a missing code rank. REVIEW-010, 027 and 059 are in the brief; I did not re-read them in this pass.
  - `docs/user/review-comments.md` lines 23-29 ("a small badge marks the block instead"), `CHANGELOG.md` (`## Unreleased` already has entries), a dated entry in `requirements/tiers/log.md`, and the writing skill only if a sentence states the orphaning (I found none in `references/examples.md` line 200 or `SKILL.md` line 147).
- Files shared with other CRs (rebase): CR-633, CR-629, CR-635, listed in the spec.
- `hostBridgeInChromium`: `test/host-web/hostBridgeInChromium.test.ts`, test "a preference the reader sets is still set after the application's page reloads". Storage: `src/host-web/webPreferences.ts` (prefix `markdownOkfSchemaStudio.`) over `localStorage`. The theme goes by the page message `previewThemeModeChanged`, then `session/workspaceChoices.setPreviewThemeMode`, then `writePreviewThemeMode`, which is asynchronous.

Results of my dumps of today's code (marks, badges, orphans), real render, builtin engine:

| Case | Today |
| --- | --- |
| e20, a fenced block alone | 0 marks, 0 badges, 1 orphan |
| indented code alone | 1 orphan |
| two threads on the same block | both orphaned |
| code target block=2 with 1 code block (REVIEW-060 S3) | orphaned |
| code target, no code block between the markers | badge on the `P` |
| code inside a note | badge on the `ASIDE` |
| code inside a list item | badge on the `LI` |
| caption text plus code | caption text marked, code not |
| `code-block` with `:caption:` | caption text marked, code not |
| `$$` math block alone | 1 mark (text), 0 badge |
| mermaid alone | 1 badge on `FIGURE.myst-diagram-figure` |
| `literalinclude` alone | 1 mark on its text (`div.myst-unresolved`), not orphaned |

## Risks

The change does not alter a size or a value that other code measures from: the highlight is an outline and takes no space. I searched the one derived value, the content signature of a block, and found it.

1. **The `pre` is already a tab stop.** `codeCopy.ts` sets `tabindex=0` on every copyable `pre`. `updateImages` removes `tabindex`, `role` and `aria-haspopup` when a thread goes, and `paintFocus` does the same when comments are hidden. On a `pre` this would strip the copy tab stop. The removal must restore the previous `tabindex` (or keep `0` on a `pre`), and `role` and `aria-haspopup` must go. The spec's "loses its focus stop" cannot be true for a `pre`.
2. **Enter or Space on a focused highlighted `pre`** toggles the thread (holder rule). This is wanted, but check that the copy button, a body-level button, does not share the key.
3. **Click and drag.** `pressOutside` returns for the open thread's own holder, so a mousedown inside the open thread's `pre` leaves the popover open. The drag selection ends in a `click` that `intercept` toggles, with the close reason "toggled", so `kept` becomes undefined and "Set target" is lost. A drag that leaves a non-collapsed selection inside the holder needs a guard on the toggle, and a test of the sequence open the popover, drag in the code, popover closes, "Set target" offered.
4. **Partial replan.** `taken` is per plan, so a replan of only the later of two threads on the same `pre` (CR-633 memory: scope `block`) does not know the first one took the block. It would highlight twice, or take it from the first. The "start marker first in the file" rule needs the taken blocks to be read from the first thread, or the scope of such threads to be `everywhere`. Test a change of the second thread alone, and removal of the first.
5. **Content signature.** `widthVerdicts` `IMAGE_MARK` covers `IMG` only. A highlighted `pre` changes its signature (new attributes), which would re-measure a width that did not change. Extend it to `pre` (derived value: the signature; searched by the name `IMAGE_MARK`).
6. **Export.** `role` and `aria-haspopup` are removed for `img` only; on a `pre` they would stay in the exported HTML. Extend the rule to `pre` and add a test next to the image one. No badge is exported (chrome).
7. **Hidden comments.** `commentStyles.ts` lines 242-253 hide `img[...]` and `mark[...]` highlights; a `pre[...]` rule is needed, or the outline shows with comments off.
8. **Code in a caption figure.** Highlighting the `pre` only, while the caption text is also marked, shows two highlights for one thread. The spec lists a case "caption"; the decision of what the whole-block highlight covers when the caption text is between the markers needs checking against the spec.
9. **The unit fake DOM hides the bug** (`data-line` on `pre`). A new unit test with the fake DOM alone would pass before the fix. Prove the fix on the real render.
10. **Files shared with CR-633, CR-629 and CR-635**: `commentPlan.ts`, `commentPlacements.ts`, `commentThreads.ts`. Rebase and re-run the real-render tests after each.
11. **Side finding, out of scope**: stored keys are double-prefixed (`markdownOkfSchemaStudio.markdownOkfSchemaStudio.viewPreferences`), because the key passed to the store already carries the prefix. Not touched by this CR.

## Questions only the user can answer

1. **literalinclude alone (answer 9, case 3).** The spec table says "orphaned today" and wants a badge. On the builtin render it is not orphaned: it renders as `div.myst-unresolved.myst-directive[data-line]` and its text `{literalinclude} inc.py` is highlighted as a mark, with or without options. Should it stay a text highlight (a regression test only), or be forced to a badge? Under the Sphinx engine it may differ (`sphinx/preview_source_mapping.py` maps `literal_block`); I did not test that engine. My suggestion: keep the text highlight on the builtin render, and ask for a Sphinx check only if the owner has a case that orphans.
2. **Spec corrections to confirm** (the specifier should change the text, not the code):
   - "Set target is never offered": on today's code, with the orphan entry opened and then a drag selection in the code, the popover closes (mousedown outside) and "Set target" is offered (`setTarget: true`). `offer` reads the host flag `orphaned`, false for e20. What must be fixed is the open-popover and drag case after the change (risk 3).
   - A `$$` math block alone is highlighted as text today, not badged, which differs from REVIEW-047 S3's wording. Keep text, or badge?
   - "Loses its focus stop" does not apply to a `pre` (risk 1).

## Evidence plan

**Kind of change.** A visible UI change in the preview (a highlight on a code block), a spec and example change (CFM example 20), and a test-only fix (hostBridgeInChromium).

**Before and after, by technique.**

1. *Whole-block highlight, real render, Chromium* (`test/page/commentHighlightBlocksInChromium.test.ts`, harness `chromiumPage.ts`). Before: each case fails on the base (the dump table above is the "before"). After: e20 (a mark on the `pre`, no orphan), resolved variant, note, caption, second thread on the same block (badge), code rank gone (badge), literalinclude (decision of Q1), diagram (badge, unchanged), drag selection then "Set target", comments hidden (no outline, tab stop kept), box position and size unchanged (the outline moves nothing). I have the scripts that produce the "before" dumps in `work/scratch/investigator/` (`dump-code-thread.cjs`, `setTarget-today.cjs`); the Coder should turn them into tests, not use them as evidence.
2. *CFM display*: `test/core/render/cfmSpecExamples.test.ts` and the capture test (`cfmCapture.ts`, `just site-assemble` or the `cfmSpec` browser test) with example 20 changed from orphaned to displayed.
3. *Export*: a unit test next to `htmlExport.test.ts` ~305-325 (no `role`, `aria-haspopup`, `tabindex`, `data-okf-comment*` on an exported `pre`).
4. *Unit*: `commentPlan`, `commentPlacements` (tab stop restored), `widthVerdicts`, with `pre > code[data-line]` in the fake DOM.
5. *hostBridgeInChromium* (checked). Before: `STUDIO_REQUIRE_CHROMIUM=1`, the test alone with `node --test --test-name-pattern=... out/test/host-web/hostBridgeInChromium.test.js`, 30 runs: 10 passed, 20 failed (67%), always `AssertionError: the reader's choice came back — 'cream' !== 'current'`. Trace (`trace-theme.cjs`): `viewPreferences` written at about 543-595 ms, `previewThemeMode` about 84 ms later; the test's wait, `Object.keys(localStorage).some(key => key.startsWith("markdownOkfSchemaStudio."))`, is met by the first key, so `page.reload()` can run before the theme write. After (script variant waiting for `localStorage.getItem("markdownOkfSchemaStudio.previewThemeMode") === '"current"'`): 30 of 30 passed, against 5 of 30 for the original wait through the same script; 10 of 10 with 16 busy node loops. The Coder must repeat the 30 runs on the edited test, and run it inside `just check`. I did not run it under the load of `just check` itself, and I did not edit the test (read-only).
6. *Screenshots in the PR*, from the real VS Code preview (project rule: `.agents/guidelines/pull-request.guidelines.md`, "Screenshots in the PR"; I did not read that section in this pass, so the Coder reads it first): example 20 before (orphan box) and after (outline, popover open), a block thread, a line thread (example 21), light theme at least. No image may show the username or the home folder (crop, or use a neutral path).

**What cannot be shown.**

- The Sphinx-engine render of `literalinclude` (not tested).
- Screenshots from a real VS Code window need the owner's window or CI; the Chromium tests stand in for them.
- The hostBridge flake under the exact load of `just check` (only busy-loop load was tried).
- Whether `just check` or `just preflight` pass: I ran neither.
