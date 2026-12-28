# CR-714 investigation (base ea03dd80, CR-711; read only, nothing run)
Smallest change: no `src/` change. New `test/walks/markdown-extensions.test.ts` (2 tests), one shared reading module,
2 fixtures, 1 step with a screenshot in `gfm.acceptance.ts`, one `appliedEdits()` reading in `bench.ts`, the marker
repairs and test rows, MDEXT-001 Main paths, 2 SwRS notes, the log. CI matrix, guideline and docs lists: done by the base.
Questions for the user: none.
Risks:
- R1 A sanitizer break is masked by the page and the CSP: C4 needs a markup assertion
- R2 The real-window request recorder needs a deliberate request that Chromium really sends
- R3 C9 has no picture unless the acceptance test saves one
- R4 CR-711 already did parts of sections 3, 5 and 6; two rows still need care
- R5 Stack head: `bench.ts` conflicts, `mystFeatures.test.ts` size, `visual-3` time

## Files and entry points

Bench walk, `test/walks/markdown-extensions.test.ts` (model: `test/walks/gfm.test.ts`; `openWalk`, `fixtures("gfm", ...)`, `until`)
- MDEXT-001 S1: `@tests_req StRS-MDOKFSTUDIO-MDEXT-001#S1`; requests from `walk.requests`; recorder proof as `test/walks/trust.test.ts` (`walk.page.goto` to a local server).
- MDEXT-002 S1: `@tests_req StRS-MDOKFSTUDIO-MDEXT-002#S1`; click the third `[role="radio"]`; compare `walk.documentText()` whole.
- `test/walks/bench.ts`: no reading of applied edits at this base. Add `appliedEdits: () => store.applied.filter((entry) => entry.id === document.id)` (`store` is at line 219; entries are `{id, edits, options?}`). Expect one entry, two edits, `options.ownUndoStep === true`. Do not name it `documentChanges`: two sibling branches use that name for a number.

Shared reading, new `test/shared/markdownExtensionsReading.ts` (model `test/shared/gfmReading.ts`, takes `Page | Frame`)
- Panels: `.admonition.note/.important/.warning`, `.admonition-title`, body text; accent = computed `borderInlineStartColor` of `.admonition.simple`. The three are distinct by rule (`src/core/directives/admonition.ts`: charts-blue, charts-purple, charts-yellow, with distinct fallbacks).
- Spans: computed `color`, `backgroundColor`, `backgroundImage`, `position`; print the colours (C6).
- Body lines in the fixture should not contain the words Note, Important or Warning, so "marker not repeated" can be asserted.

Fixtures, `test/integration/fixtures/acceptance/gfm/`: `bold-alerts-and-colours.md`, `radio-plan.md` (the text of `SOURCE` in `test/integration/radioChoice.test.ts`).

Acceptance, `test/integration/acceptance/gfm.acceptance.ts`: one function with `@accepts_req StRS-MDOKFSTUDIO-MDEXT-001#S1`, `withFixturePreview`, `step("mdext-001-s1-...")`; request recorder as `trust-security.acceptance.ts` lines 127-170 (`browser.contexts()[0].on("request")`); update the file's header comment.

Markers and tests (current lines; the spec's table holds except these shifts)
- `checkboxMarkers.test.ts:37` (spec :34), `mystPaletteRendering.test.ts:421-422` (spec :423), `html-policy.test.ts:461` and `:328`, `mystFeatures.test.ts:960-961`.
- `radioSelect.test.ts` is `test/core/edits/radioSelect.test.ts`.
- `radioChoice.test.ts` (integration): the block above `run()` (line 188) already names 3 IDs; MDEXT-006 S1 and S2 go above `choices`, as the spec says.
- `checkboxToggle.test.ts`: MDEXT-003 S1 goes inside `run()`, just before `checkboxAtLine(frame, 8).click()` (a code line ends a marker block; no baseline change).

Requirements: `StRS-...-MDEXT-001.md` (Main paths is empty; set `approved_at`, then `requirements-update` writes `verified`, never by hand); SwRS MDEXT-003 note (add `test/integration/checkboxToggle.test.ts`); SwRS MDEXT-004 note (real title: "span style keeps only named, hex, rgb and hsl colour and background-color as data attributes"); `requirements/tiers/log.md`.

CI: no edit. `test/walks/` and `test/integration/fixtures/acceptance/` are in `scripts/visual-scope-paths.txt`, so the PR runs `visual-3` (timeout 12 min). `acceptance` already lists `gfm` (timeout 5 min). The heavy run needs `gh workflow run ci.yml --ref <branch> -f heavy=true`.

## Risks

### R1 A sanitizer break is masked by the page and the CSP: C4 needs a markup assertion
An unsafe declaration kept by `html-sanitizer.ts` (span branch, lines 428-450) has no computed effect. The page revalidates `data-okf-*` with `isSafeOkfColor`, and the preview CSP (`src/core/security/csp.ts`, `style-src` without `unsafe-inline`; `img-src` host and `data:`) blocks a raw `style` attribute and a remote `url()`. The bench serves that same CSP. So assertions (3) "no background image, normal position" and (4) "no request" would still pass. By reading, not run.
Fix, no question needed: also assert that the second span has no `data-okf-background` and that its `style` names only `color`; make the C4 break one that maps `background` into `data-okf-background` (the loop at line 376 walks a snapshot, so the new attribute stays). A break that only leaves the raw `style` attribute is probably erased by the page's `setProperty`: do not pick it.

### R2 The real-window request recorder needs a deliberate request that Chromium really sends
`trust-security.acceptance.ts` does not prove its recorder, so it gives nothing to copy for that. A load the CSP blocks, from the preview frame, is not expected to emit a `request` event. Candidate: `page.evaluate` of a `fetch` to `https://example.invalid/probe` on the workbench page, then wait until the recorder holds it. Unverified against the workbench CSP; the coder checks it locally or in the heavy run. The assertion on the document runs before the probe.

### R3 C9 has no picture unless the acceptance test saves one
The gfm acceptance takes no screenshot. Save an element shot of the preview content (not the window: no user name or home folder) to `out/reports/acceptance/gfm/`, as `lifecycle-sync.acceptance.ts` does (lines 23, 384-385). The `gfm` shard uploads `out/reports/` as `e2e-acceptance-gfm-attempt-N`.

### R4 CR-711 already did parts of sections 3, 5 and 6; two rows still need care
- Done: matrix `gfm`; `gfm` in `project.guidelines.md` Benches and `docs/how-we-test.md`; MDEXT-002 S2 astral row (`checkboxMarkers.test.ts`, first test, column 3); S5 unchecked plus checked box (`checkboxRendering.test.ts`). These need markers only.
- S2 row "a CRLF task list, same line and column as LF": the CRLF test in `checkboxRendering.test.ts` holds a table, no task list. Add a list line to it (strengthens).
- S3 row "directive arguments": an admonition title argument renders a checkbox by design (normative text, and the test "markers inside directives and their titles"). Write the literal case with a non-title argument (for example `code-block` or `image`); `convertCheckboxPlaceholders` restores those.

### R5 Stack head: `bench.ts` conflicts, `mystFeatures.test.ts` size, `visual-3` time
- `bench.ts` is changed by the open branches of CR-704, 705, 706, 707, 708 and 710: keep the addition to the interface line and one property.
- `mystFeatures.test.ts` is 1495 lines here (1496 after the marker edit), 1500 on CR-708's branch: markers only, and recheck `check:limits` after a restack.
- C16 measured on this base does not count the walks of those branches. Whoever restacks rechecks `visual-3` against 540 s.

## Questions for the user

None. The approved-StRS text was agreed (walks-markdown-extensions-Q1); the PR still asks the owner's review of it.

## Evidence plan

Kind of change: tests, requirement markers and requirement text. No product behaviour changes, so there is no before and after picture.
- Before: no `@tests_req StRS-MDOKFSTUDIO-MDEXT-*` anywhere; MDEXT-001 has no walk; MDEXT-002 S2-S5 and MDEXT-004 S3 have no marker (grep at the base).
- After, local: `just compile`, the page bundle, then `STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks` (both walks run, none skipped); `just check`; `just requirements-lint` and the main paths check (4 more citations).
- Breaks (C4), one at a time, rebuilt, restored, not committed; record the failed assertion: `mystGithubAlerts.ts` (bold regex) -> panels; `html-sanitizer.ts` (R1) -> span markup; `page/modules/spanColors.ts` -> computed colour; `page/features/checkboxes.ts` -> selection shown or request sent; `session/features/sourceEdits.ts` (drop `ownUndoStep`) -> applied edit.
- C5/C17: `git diff --name-only <base>` holds no `src/` path; grep the new walk for `postMessage` and controller calls.
- CI: PR run with `visual-3` time before (base head) and after; heavy run green for `acceptance (gfm)` and `integration` 1-3, link and times; `gfm/r01`-`r04` in the integration artifact.
- Picture (after only): the R3 element screenshot from the heavy run.
- Cannot be shown: the sanitizer's refusal as a visible difference (R1); a VS Code undo keystroke on the bench (the undo step is shown by the edit's option there, and by `radioChoice.test.ts` in the real window).
