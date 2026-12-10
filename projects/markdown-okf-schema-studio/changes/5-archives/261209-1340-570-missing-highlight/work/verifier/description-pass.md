# Description pass of PR 649

Head: 458cdc39e263870ea7ceb044d6ff1200037b8716

Read from the forge: `gh pr view 649 -R gsemet/markdown-okf-schema-studio --json body,headRefOid,title,isDraft`: headRefOid 458cdc39e263870ea7ceb044d6ff1200037b8716 (same as the judged head), draft, title `test: keep every comment range highlighted in any block of the preview`. Checked against `.github/PULL_REQUEST_TEMPLATE.md`, `.agents/guidelines/pull-request.guidelines.md`, `verify.md` (its section 1 to 5, VERIFIED at 458cdc39) and `help verifier-description`.

## Template and guideline

- Sections in template order: Summary, Deliverables (right after Summary, a table), Changes, Impacts, Blast radius (grade 1 with a reason), Test plan; then Known gaps and Autonomous decisions (the guideline asks for the latter); Claude Code line last. Renders: line breaks, table and fenced inline code are well formed.
- No CR number, batch, round number of the planning, planning path or `.agents/changes/` path in the body text. Internal references section absent, none needed.
- Impacts holds evidence: two images, Cream then Dark, plus the line "No behaviour change in `src/`" and "captures of the unchanged code".

## Claims against proof

- Diff at 458cdc39 (`git diff --stat origin/main...HEAD`): `requirements/tiers/log.md`, `SwRS-MDOKFSTUDIO-REVIEW-227.md`, `test/core/render/commentMarkers.test.ts`, `test/page/commentHighlightBlocksInChromium.test.ts`; no `src/` file. Matches "tests and a requirement only", "no source file changed", Blast radius 1.
- "9 tests" in the new file: `grep -n "^test("` gives 9 (lines 97, 104, 111, 118, 129, 140, 151, 166, 217). Each asserts exact highlighted words, `badges === 0`, `orphans === 0`, a painted background, and the popover opened on pressing (`assertHighlighted`, lines 70-92); LF and CRLF at line 208; colour on dark, white, cream at line 217. True.
- "9 of the 36 tests fail" when the phrasing-parent set is emptied: verify.md section 2 (`tests 36 / pass 27 / fail 9`, log `verifier/mutation-empty-set.log`). Corrected from the earlier "7"; true now.
- Known gap on the heading entry alone: verify.md section 2 second probe (1 of 36 fails, the render test; Chromium heading tests pass). True.
- Local gates "53 tests, 0 skipped": verify.md section 1 at 458cdc39. `just check` at 458cdc39: the facts note "before first push at 458cdc39: just check: pass"; the justfile `check` target lists `requirements-lint`, `unit`, `contracts`, `security`, so "unit, contracts, security, requirements lint included" is true.
- CI line: `gh pr checks 649` now: static, static-windows, security, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope, report, checks pass; integration, acceptance, perf, stress, gallery, release jobs skipping (main only). Matches the box.
- Review box: facts notes `r1 inspector approved at 970f3d09` and `r1 approved at 970f3d09, committed as 458cdc39`; verdict VERIFIED recorded at 458cdc3. Box checked with a note at its SHA.
- Images: both user-attachments URLs resolve (GET, 200). sha256 of the downloaded files equals the evidence files I opened at the full pass: cream `c96315b6...a62`, dark `d724226f...c9c`; no username or home folder in them (verify.md section 3).
- Known gap "a theme whose find-match colour is transparent hides every highlight, no fallback": `src/core/preview/styles/reviewCommentStyles.ts` line 10, `background: var(--studio-editor-findMatchHighlightBackground, rgba(234, 92, 0, 0.33))`; the fallback applies only when the variable is undefined. Code reading, stated as a gap, not as a tested fact. The "Comments toolbar button off hides every highlight" gap is worded as a possibility (the button is `aria-pressed` "Hide comments" in `previewToolbar.ts`).
- Autonomous decisions: the one decision (reduce to tests and requirement) is the one in verify.md's frame. No invented or dropped decision. No `issue:` ticket on the CR in the facts.
- Scope note (not the description): `requirements/tiers/log.md` carries a heading `CR-570: ...`; the project's log format is not ruled by the description guideline, left to the Driver.

## Wording (faults outside the verdict)

Wording: Test plan: "the 3 touched test files: 53 tests, 0 skipped." -> "the 2 changed test files and the neighbouring `commentInContainerInChromium` test: 53 tests, 0 skipped."
Wording: Test plan: "Review: inspector approved round 1 (committed as 458cdc39); verifier VERIFIED at 458cdc39" -> "Review: approved at 970f3d09, committed as 458cdc39; verification passed at 458cdc39"
Wording: Changes: "SwRS-MDOKFSTUDIO-REVIEW-227, scenario S1: the block-type table and verification notes." -> "SwRS-MDOKFSTUDIO-REVIEW-227, first scenario: the block-type table and verification notes."
Wording: Test plan: "New or changed tests (they fail on the previous code): proved only that they can fail:" -> "New or changed tests (nothing fails on the previous code, since no case reproduces the report; they can fail):"

VERIFIED
