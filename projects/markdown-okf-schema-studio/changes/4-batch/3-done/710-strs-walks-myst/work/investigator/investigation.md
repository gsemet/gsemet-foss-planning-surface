# CR-710 investigation (base 5f1d5c26)
Smallest change: tests, fixtures, markers, two bench helpers, the CI matrix and docs (see Files); plus two small fixes if Q1 and R1 hold.
Q1 (user): "`:emphasize-lines:` with `:lineno-start:`": follow Sphinx (recommended) or keep displayed numbers?
R1: "Grid card order": title above header, against MYST-024 and MyST-008 S1. Fix under the owner's standing rule.
R2: "Hidden status region": MYST-002 warnings are not visible on a successful render.
R3: "Bench gaps": no conf.py change forwarding, no document change count.
R4: "Acceptance job limits": still 5 and 3 minutes for 14 more paths.
R5: "Full test file": mystFeatures.test.ts is at 1,497 lines of 1,500.

## Q1. `:emphasize-lines:` with `:lineno-start:`
- `src/core/render/highlight.ts:300-304` compares the listed numbers with the **displayed** number (`firstLine + lineIndex`).
- Read-only render probe (`work/scratch/probe.ts`): start 10 with `2` emphasizes nothing; `11` emphasizes the second line.
- Sphinx 9.1.1 (`.venv/Lib/site-packages/sphinx/directives/code.py:127-140`) counts from the start of the block: `2` is the second line, `11` is out of range.
- SwRS MYST-002 contradicts itself: S1 says `11` gives the second line, S2 says `2` does. S2 is false for the product.
- The path "the right one is emphasized" passes today only by writing `11`.
- If Sphinx: `emphasizedLines.has(lineIndex + 1)`. Change the expectations in `mystFeatures.test.ts:191`, `codeBlockComfort.requirements.test.ts:66`, `highlight.test.ts:95`; fixture `test/visual/fixtures/67-code-block-comfort.md:51`; SwRS MYST-002 S1; the writing skill (maintenance guideline) and `docs/user/settings.md:59`; a release note, since existing documents change.
- If kept: correct SwRS MYST-002 S2, and the walk writes `11`.

## Files and entry points
- New: `test/walks/myst.test.ts` (16), `test/integration/acceptance/myst.acceptance.ts` (14, trusted), `test/integration/fixtures/acceptance/myst/`. No `conf.py` in that folder may govern the other walks' documents, or enable what they use (else `myst-extension` warnings).
- Completed: `test/integration/mystDiagnostics.test.ts` and `fixtures/mystconf/doc.md` (second `:::`; one warning per extension, so `length === 1` holds; keep the test hook call outside the marked function).
- Marker only: `test/integration/mystBlocksWindow.ts` (MYST-008 S2 is already accepted there).
- Markers: 32 unmarked SwRS scenarios (my count matches the specification's), section 5 repairs.
- CI and docs: `.github/workflows/ci.yml:761` matrix becomes `[rendering-core, myst, trust-security]`; StRS MYST-001 "Main paths"; `requirements/guidelines/project.guidelines.md`; `docs/how-we-test.md:273`; SwRS notes; `just requirements-update` and `tiers/log.md`.
- `scripts/visual-scope-paths.txt:38` already covers the new fixtures. `test:walks` needs no registration of the new file.
- `test/walks/vscodeWindow.ts` is not on the base; only `bench.ts`, `delivery.test.ts`, `trust.test.ts`.

## Risks

### R1. Grid card order
- `src/core/render/mystGridToctree.ts` (about line 435): standalone order is header, title, body, footer; grid order is title, header, body, footer (deliberate comment, from 97c9512a).
- SwRS MYST-024 normative says "header above its title", "in a grid or alone"; StRS MYST-008 diagram and the specification's walk say the same. My memory says sphinx-design also puts the header first; not checked (not installed).
- No test pins the grid order: `cardsTabs.test.ts:60` and `mystBlocksWindow.ts:188` read standalone cards.
- Fix: one order for both, the comment, one test. Captures of fixtures 46 and 73 change (no committed reference pictures); run the card editing tests, since parts move.

### R2. Hidden status region
- On success `previewStyles.ts:61-70` hides the region visually; directive warnings reach neither Problems nor the banner (`diagnostics.ts` keeps `myst-extension` only).
- MYST-002 S1 and S2 "lists a warning" hold for the region's text, not for what a sighted reader sees. Requirements (PREVIEW-007, MYST-029) name the region, so no change proposed; the walk reads the region's text.
- Also seen: the unknown-directive placeholder shows a flag option `:members:` as `:members: true`. No path is broken; keep flags out of that fixture.

### R3. Bench gaps (`test/walks/bench.ts`)
- The watcher never fires: a `conf.py` change needs a helper that writes the memory file and calls `manager.events.onConfFileEvent` (as `src/host-vscode/activation.ts` does).
- Count document changes from `store.onDidChange` (MYST-005 S2, C8).
- Problems and opened documents are already recorded; page width is `page.setViewportSize`.
- A link click only records the target (`showDocument` returns `other`); only the VS Code walk can show the document opening.

### R4. Acceptance job limits
`ci.yml:756` and `:785` allow 5 and 3 minutes. Use 30 and 20 (the test's maximum) on the first heavy run, then set them from the measure. `visual-3` must stay under 540 s.

### R5. Full test file
Change `mystFeatures.test.ts` in place; put new tests elsewhere.

## Questions for the user
Only Q1. R1 has a clear written rule; tell the user in the report.

## Evidence plan
- Kind: tests, markers and docs; with R1 and Q1, two rendering fixes (which amends C14 for those files only).
- Before and after: the path counts of C1 (13 fewer without "Tested by", 15 without "Accepted by"); the 16 walks by `test:walks`; the breaks of C4; a heavy run for `acceptance (myst)` and `integration` (C9); `visual-3` times (C13).
- Fixes: screenshots before (detached base worktree) and after, as "Screenshots in the PR" of `.agents/guidelines/pull-request.guidelines.md` says, into `work/verifier/evidence/`: one grid card with header and title; one code block with a start line and an emphasized line. Each also gets a unit test that fails on the base.
- Cannot be shown locally: the new acceptance file under Xvfb and the CI times.
- Not run by me: any test, gate or requirements command (`just dev` was running). Only the render probe and reading.
